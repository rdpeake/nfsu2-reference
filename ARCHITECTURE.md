# Architecture

How `SPEED2.EXE` boots, what runs in one frame, how it moves between modes, and
where a mod can put work so the game runs it at a known point. Every address is
a VA in the pinned build. Symbols are from `nfsu2.h`.

- [Boot](#boot)
- [One frame](#one-frame)
- [The gameflow scheduler](#the-gameflow-scheduler)
- [The game-state cycle](#the-game-state-cycle)
- [Queues and callback slots](#queues-and-callback-slots)
- [Hooking without a frame hook](#hooking-without-a-frame-hook)
- [Free roam](#free-roam)
- [What survives a race](#what-survives-a-race)

---

## Boot

```mermaid
flowchart TD
  E["PE entry 0x0075BCC7<br/>MSVC CRT start-up"] --> CI["CRT init 0x0075D45B<br/>820 static C++ initialisers<br/>table 0x007E8000..0x007E8CD4"]
  CI --> M["main NFSU2_FN_MAIN<br/>called from 0x0075BE2B"]
  CI -.->|"one of them, slot 0x007E8438"| CAR["constructs NFSU2_CAREER<br/>(0x0077D370)"]
  M --> ONE["0x005B7B20(1, #quot;speed2.exe#quot;)<br/>true: exit(0)"]
  ONE --> SP["NFSU2_FN_SETUP_POOLS"]
  SP --> A{"which arm?"}
  A -- "0x00580880 true<br/>(needs a replay flag no<br/>retail code sets)" --> R["0x004FEF60<br/>arm LoadingRegion"]
  A -- "[0x00864FAC] != 0" --> S["0x0053FEB0 (#quot;SkipFE#quot;)"]
  A -- default --> F["0x00580E5C: NFSU2_GF_PENDING = 0x0057FF10<br/>NFSU2_GF_NAME = #quot;LoadingFrontEnd#quot;"]
  R --> GL
  S --> GL
  F --> GL["NFSU2_FN_GAME_LOOP<br/>returns only on quit"]
```

`NFSU2_FN_SETUP_POOLS` runs these in order, among others: the Online pool
(`NFSU2_FN_CREATE_ONLINE_POOL`, call at `0x0057ED62`), the two per-frame scratch
buffers (`NFSU2_FN_FRAME_SCRATCH_INIT`, `0x0057ED6C`), the audio pool and
manager (`NFSU2_FN_AUDIO_SETUP`, `0x0057ED85`), the frontend (`0x0057ED8A`),
`GLOBAL\GLOBALA.BUN` (`0x0057FB00`, at `0x0057ED8F`) and the global bundle
(`NFSU2_FN_LOAD_GLOBALB`, at `0x0057ED99`, its only call site). Main Pool is not
created by a call of its own: the first pool allocation creates it
(`NFSU2_FN_POOL_ALLOC_TAGGED`, `0x004403E2..0x00440410`). See
[MEMORY.md](MEMORY.md).

Values read once during this phase (pool sizes, the GLOBALB path) must be
changed before `main` runs.

**How to verify.** Break at `NFSU2_FN_MAIN` (`0x00580E00`): the call stack is
the CRT entry, return address `0x0075BE30`. Break at `NFSU2_FN_LOAD_GLOBALB`:
it hits exactly once per process. Static: `objdump -d -M intel
--start-address=0x00580E00 --stop-address=0x00580E81 SPEED2.EXE` shows the
three arms and the default store at `0x00580E5C`.

---

## One frame

`NFSU2_FN_GAME_LOOP` (`0x005811C0`, one caller, `main`) runs this sequence per
iteration. Addresses are call sites inside it.

```mermaid
flowchart TD
  T["0x005811E4 timestamp, 0x005811FD input-recording flush"] --> D1
  D1["0x00581202 gameflow drain #1<br/>then call NFSU2_GF_POST_DRAIN_HOOK if set"] --> RQ
  RQ["if NFSU2_RACECOORD != 0:<br/>0x00581256 NFSU2_FN_RC_DRAIN<br/>0x00581264 NFSU2_FN_RC_POST_SYNC(3, 0)"] --> D2
  D2["0x00581269 gameflow drain #2<br/>then NFSU2_GF_POST_DRAIN_HOOK again"] --> PRE
  PRE["0x005812ED frame limiter (busy-wait)"] --> SIM{"simulate the world?"}
  SIM -- "yes" --> W["0x00581407 World update 0x00609CE0"]
  SIM -- "no" --> IN["input only, dt = 0"]
  W --> UI
  IN --> UI
  UI["0x00581489 NFSU2_FN_FE_TICK<br/>(UI message pump runs inside)"] --> AU
  AU["0x005814A8 NFSU2_FN_AUDIO_TICK (if audio)"] --> ST
  ST["0x005814BC track streamer update 0x005E79A0"] --> OS1
  OS1["0x005814C7 NFSU2_FN_SERVICE_ONESHOT<br/>(fires the one-shot slot first)"] --> RN
  RN["0x005814D6 render 0x005D2850<br/>BeginScene, EndScene, NFSU2_SITE_PER_FRAME, Present"] --> CL
  CL["0x005814E5 / 0x005814EA clocks"] --> OS
  OS["0x0058155D OS message pump 0x005CEC80"] --> Q{"quit flag 0x00864F4C?"}
  Q -- no --> T
```

**When the world is simulated.** Offline, if the RaceCoordinator exists and its
state is 6 (`RCSTATE_PAUSE`, names at `NFSU2_RC_STATE_NAMES`), the world is not
updated (`0x00581322`). Otherwise it is updated only while
`NFSU2_GAMEFLOW_STATE` is 6 (`0x00581349`), and not when
`NFSU2_FN_WORLD_SIM_BLOCKED` says hold or the RaceCoordinator state is 1,
LOADING (`0x00581379`). The pause test is skipped while a network session is
live (`0x00581317`), so pause does not freeze an online world. The streamer,
the UI and the renderer run every frame either way.

**The render call has three callers.** `0x005D2850` is called from the loop
(`0x005814D6`), from `NFSU2_FN_LOAD_GLOBALB` at boot (`0x0057FC49`) and from the
track-unload step `NFSU2_FN_GF_UNLOAD_TRACK` (call at `0x0058166A`). A hook at
`NFSU2_SITE_PER_FRAME` therefore also fires outside the loop.

**The OS pump can block.** `0x005CEC80` ends in `0x005BF1C0`. Offline, when
`0x00870988` is 0 it calls `GetMessageA`, which waits for a message, instead of
`PeekMessageA`. Only `NFSU2_FN_MAIN_WNDPROC` writes that flag; it is most
likely the window-active flag (inferred, not decoded). While the call waits,
the loop and any per-frame hook stop.

**How to verify.** Static: disassemble `0x005811C0..0x00581575`; every call
above is at the listed address. In game: a breakpoint at `0x00581407` hits only
in free roam or a race and stops hitting when the pause menu opens; breakpoints
at `0x00581489` and `0x005814BC` keep hitting in the pause menu.

---

## The gameflow scheduler

No gameflow step calls the next one. A step writes the next step's address to
`NFSU2_GF_PENDING` (`0x00865484`) and a label to `NFSU2_GF_NAME`
(`0x0086548C`). The game loop calls it on a later drain. This is why every
`NFSU2_GFSTEP_*` function has zero callers.

```mermaid
sequenceDiagram
  participant S as a step or a menu handler
  participant G as gameflow block NFSU2_GF_BLOCK
  participant L as NFSU2_FN_GAME_LOOP
  S->>G: +0x0C = label, +0x04 = next step
  Note over S,G: NFSU2_FN_GF_SET_PENDING or an arm wrapper
  L->>G: drain: read +0x04
  L->>G: clear +0x04, +0x08, +0x0C
  L->>S: call step(arg), cdecl
  alt step stored a DIFFERENT step
    L->>S: call it now, same drain
  else step stored ITSELF
    Note over L: loop breaks, drain 2 runs it again this frame
  else slot empty
    Note over L: done
  end
```

The rules, all from `0x00581202..0x0058129C` and the stores to the slot:

- **Two drains per frame.** Drain #1 at `0x00581202`, drain #2 at `0x00581269`.
  A step that re-arms itself runs at most twice per frame, not once per frame.
- **When an armed step runs.** Armed before `0x00581269` in this frame (in drain
  #1, the post-drain hook, or a RaceCoordinator handler): drain #2 of the same
  frame. Armed later (UI handlers, the world update, render): drain #1 of the
  next frame.
- **Last writer wins.** Each arm overwrites the slot; nothing chains. Arming
  while a game step is pending deletes the game's step.
- **Loaders wipe the slot.** The four loader entries clear it unconditionally:
  `NFSU2_FN_REGION_LOADER` (store at `0x0057DC85`), `NFSU2_FN_TRACK_LOADER`
  (at `0x0057F2FC`), `0x0057FDA0` (at `0x0057FDAF`) and
  `NFSU2_GFSTEP_LOAD_FE_P1` (at `0x0057FFFA`). A step armed during a load is lost.
- **The argument is unused.** `NFSU2_GF_ARG` is pushed on every call and only
  ever written with 0.
- **Arm functions:** `NFSU2_FN_GF_SET_PENDING` (any step),
  `NFSU2_FN_GF_ARM_UNLOAD_FE`, `NFSU2_FN_GF_ARM_LOAD_REGION`,
  `NFSU2_FN_GF_ARM_UNLOAD_TRK`, `NFSU2_FN_GF_ARM_SWITCH_TRK`. `main` and some
  steps store to the slot directly.
- **Forcing `NFSU2_GFSTEP_LOAD_REGION` by hand hangs.** It is a two-instruction
  thunk that passes `NFSU2_GAMEFLOW_LOADDESC`, which is not set up. Arm through
  `NFSU2_FN_GF_ARM_LOAD_REGION` instead.

The block at `NFSU2_GF_BLOCK` also holds `NFSU2_O_GF_LOADER_VALID` (+0x18) and
`NFSU2_O_GF_LOADER_NAME` (+0x1C): the active loader writes its own name there
(`"RegionLoader::LoadHandler"`, `"TrackLoader::LoadHandler"`). The name is stale
unless +0x18 is 1. `NFSU2_O_GF_STATE` (+0x24) is `NFSU2_GAMEFLOW_STATE`.

**How to verify.** Set a hardware write breakpoint on `0x00865484` and start a
career race: the writers are the arm functions above and the two drain clears
at `0x00581218` and `0x0058127A`. At rest the slot reads 0. Static:
`objdump -d -M intel SPEED2.EXE | grep "ds:0x865484"` lists every load and
store; the four loader clears store 0 or a zeroed register.

---

## The game-state cycle

`NFSU2_GAMEFLOW_STATE` (`0x008654A4`) holds one of ten values; the names are
the game's own (`NFSU2_GAMEFLOW_STATE_NAMES`). Each state has one writer.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> LOADING_FRONTEND_1: boot
  LOADING_FRONTEND_1 --> IN_FRONTEND_3: 0x0057FDA0 then wait step
  IN_FRONTEND_3 --> UNLOADING_FRONTEND_2: NFSU2_GFSTEP_UNLOAD_FE
  UNLOADING_FRONTEND_2 --> LOADING_REGION_4: same drain
  LOADING_REGION_4 --> LOADING_TRACK_5: NFSU2_FN_GF_ENTER_TRACK
  LOADING_TRACK_5 --> RACING_6: NFSU2_GFSTEP_BEGIN_RACING
  RACING_6 --> UNLOADING_TRACK_7: SwitchTrack or UnloadTrack
  UNLOADING_TRACK_7 --> LOADING_TRACK_5: same track name
  UNLOADING_TRACK_7 --> UNLOADING_REGION_8: different name, or leaving the world
  UNLOADING_REGION_8 --> LOADING_REGION_4: different track name
  UNLOADING_REGION_8 --> LOADING_FRONTEND_1: to the frontend
```

| state | writer |
|---|---|
| 1 | `NFSU2_GFSTEP_LOAD_FE_P1` |
| 2 | `NFSU2_GFSTEP_UNLOAD_FE`, store at `0x00581A2E` |
| 3 | `NFSU2_GFSTEP_ENTER_FE` |
| 4 | `NFSU2_FN_GF_ENTER_REGION`, store at `0x0057F22F` |
| 5 | `NFSU2_FN_GF_ENTER_TRACK`, and `NFSU2_FN_TRACK_LOADER` |
| 6 | `NFSU2_GFSTEP_BEGIN_RACING` |
| 7 | `NFSU2_FN_GF_UNLOAD_TRACK`, store at `0x005815E7` |
| 8 | `NFSU2_FN_GF_UNLOAD_REGION`, store at `0x00580EF8` |

**A track switch always passes through state 7.** `NFSU2_GFSTEP_SWITCH_TRACK`
calls `NFSU2_FN_GF_UNLOAD_TRACK` unconditionally at `NFSU2_SITE_SWITCH_UNLOAD`
(`0x005818EE`), before the name compare at `NFSU2_SITE_SWITCH_NAMECMP`
(`0x0058194A`). Same name: 6 → 7 → 5, the region is kept. Different name:
6 → 7 → 8 → 4 → 5.

**States 2 and 8 are never visible between frames.** `NFSU2_GFSTEP_UNLOAD_FE`
writes 2 and arms LoadingRegion (`0x00581C31`) in the same call, and the drain
runs it at once. `NFSU2_GFSTEP_UNLOAD_TRACK` calls the state-7 and state-8
writers back to back (`0x005817E3`, `0x005817ED`). Sampling the state once per
frame sees 3 → 4 and 7 → 1. To observe 2 or 8, break on the writer.

**Entering the world asks "am I in the frontend?".** The world-load entry
`NFSU2_FN_WORLD_LOAD_SPAWN` compares the state with 3 at `0x0054071D`: in state
3 it arms `NFSU2_FN_GF_ARM_UNLOAD_FE` first, otherwise
`NFSU2_FN_GF_ARM_LOAD_REGION` directly. Eighteen sites in the image make the
same `cmp ds:0x8654a4,3` test.

**How to verify.** Read `0x008654A4`: 3 at the main menu, 6 in free roam. Put a
hardware write breakpoint on it and enter a city race from free roam: the
writes come from `0x005815E7` (7) then `0x00581586` or the TrackLoader (5) then
`NFSU2_GFSTEP_BEGIN_RACING` (6), with no write of 8.

---

## Queues and callback slots

Five places hold work that the game runs later. All run on the game thread.

```mermaid
flowchart LR
  subgraph frame["one frame, in order"]
    direction TB
    a["drain #1 + post-drain hook"] --> b["RC queue drain"] --> c["drain #2 + post-drain hook"] --> d["world"] --> e["FE tick: UI pump"] --> f["streamer"] --> g["one-shot slot"] --> h["render"]
  end
  P1["NFSU2_GF_PENDING"] --> a
  P1 --> c
  P2["NFSU2_GF_POST_DRAIN_HOOK"] --> a
  P2 --> c
  P3["NFSU2_FN_RC_POST_DEFERRED"] --> b
  P4["NFSU2_FN_SEND_MSG_QUEUED<br/>NFSU2_FN_QUEUE_UI_MESSAGE"] --> e
  P5["NFSU2_FN_ARM_ONESHOT"] --> g
```

**Gameflow slot** (`NFSU2_GF_PENDING`). See the scheduler above.

**Post-drain hook** (`NFSU2_GF_POST_DRAIN_HOOK`, `0x00865490`). A `void (void)`
pointer called after each drain (`0x00581245`, `0x005812A7`), so twice per
frame. Only those two instructions reference it: the game never writes it and
never clears it. It runs in every state, in the
frontend and between loader phases. Not tested in game.

**RaceCoordinator queue.** `NFSU2_RACECOORD` points at a 0x50-byte object,
built in state 4 by `NFSU2_FN_GF_ENTER_REGION` and destroyed and nulled in state
8 (`0x00580F8E`). Messages are `{id, arg}` nodes in a list at `RC+0x0C`.
- `NFSU2_FN_RC_POST_SYNC` (thiscall `(id, arg)`): queues, then drains at once
  unless a drain is already running (`RC+0x14`).
- `NFSU2_FN_RC_POST_DEFERRED`: queues only; the loop drains at `0x00581256`.
- `NFSU2_FN_RC_DRAIN` dispatches each message through the table at
  `0x0080214C`, indexed by the coordinator's **current state**, not by message
  id. Message 1 sets the state to `arg`; message 2 sets it to 0. The loop posts
  message 3 every frame (`0x00581264`).
- **The pool has `NFSU2_RC_POOL_NODES` (8) nodes and does not grow**
  (`NFSU2_RC_NODE_POOL`). On an empty pool both posts write through a NULL node
  (`0x00601052`, `0x005F4224`): a ninth undrained message crashes.

**UI message queue.** `NFSU2_FN_SEND_MSG_QUEUED (msg, fngName, payload)` and
`NFSU2_FN_QUEUE_UI_MESSAGE` append a 0x20-byte UIMessage (`NFSU2_O_UIMSG_*`) to
the list at `NFSU2_O_UIHOST_MSG_QUEUE` on the object at `[NFSU2_UI_DATA]+0x08`.
`NFSU2_FN_UI_PUMP` drains it until empty. It is called from `0x00558C00`,
reached from `NFSU2_FN_FE_TICK` through `0x005662C0`, and from the pad and
mouse handlers. A message queued before the FE tick is delivered in the same
frame. The queue breaks re-entrancy; it does not delay a frame. Routing is
`NFSU2_O_UIMSG_TARGET` (+0x10).

**One-shot callback.** `NFSU2_FN_ARM_ONESHOT (fn, arg)` stores to
`NFSU2_ONESHOT_FN` / `NFSU2_ONESHOT_ARG`. The next call of
`NFSU2_FN_SERVICE_ONESHOT` clears both, then calls `fn(arg)` (cdecl). That is
normally the loop at `0x005814C7`, but the service has 36 call sites and loaders
spin on it, so it also fires inside loads. One slot, last writer wins. The game
arms it at `0x005DB063` (during track loading) and `0x0063B457`. Not tested in
game.

**How to verify.** Breakpoint on `NFSU2_FN_UI_PUMP` while a menu is open: the
stack shows `0x00558C00` → `0x005662C0` → `NFSU2_FN_FE_TICK` → return address
`0x0058148E`. Breakpoint on `NFSU2_FN_RC_DRAIN`: hits at least once per frame
in free roam (the loop's drain, then the synchronous post of message 3), never
in the main menu (`[0x008900D8]` is 0 there). Breakpoint on
`NFSU2_FN_ARM_ONESHOT` during a track load: the caller is `0x005DB010`.

---

## Hooking without a frame hook

A common pattern is to patch an instruction that runs every frame and do work
from there. The game already has slots that call a mod's function on the game
thread. They need a pointer write, not a code patch.

| what a frame hook is usually for | slot to use instead | runs |
|---|---|---|
| write game memory on the game thread | `NFSU2_GF_POST_DRAIN_HOOK` | twice per frame, before world update, UI and render |
| do something once, soon | `NFSU2_FN_ARM_ONESHOT` | next service call, usually this frame after the streamer |
| call a frontend function or send a screen a message | `NFSU2_FN_SEND_MSG_QUEUED` | inside the FE tick, same frame |
| change the race or pause state | `NFSU2_FN_RC_POST_DEFERRED` | the RC drain, start of next frame |
| run a gameflow transition | `NFSU2_FN_GF_SET_PENDING` | next drain |
| poll input every frame | `NFSU2_GF_POST_DRAIN_HOOK` | twice per frame; the game's own input pump runs later in the frame |
| freeze or single-step the world (debug) | write 1 to `NFSU2_WORLD_FREEZE` or `NFSU2_WORLD_STEP` | the next world-update decision |
| draw an overlay | none: hook the D3D9 device | `NFSU2_SITE_PER_FRAME` sits between EndScene and Present |

Rules for each:

- **Post-drain hook.** Install once; it stays. It runs twice per frame, so make
  it idempotent or count frames with the timestamp at `0x005811E4`. Chain if it
  is already non-zero. Untested in game.
- **One-shot.** Do not arm it during a track load: the game uses it there, and
  last writer wins.
- **Gameflow slot.** Arm only while `[NFSU2_GF_PENDING] == 0`, never in states
  1, 4 or 5 (the loaders wipe it), and accept that the game can overwrite it.
- **RaceCoordinator.** Only while `[NFSU2_RACECOORD] != 0` (states 4 to 7).
  Never more than a few messages per frame: 8 undrained messages is the limit,
  and the next one crashes. Do not post from inside a handler in a loop.
- **UI queue.** A message to a screen that unloads before the pump runs is
  deleted, not delivered.
- **Freeze and step.** Inferred from code: `NFSU2_FN_WORLD_SIM_BLOCKED` returns
  0 when `NFSU2_WORLD_STEP` is set, else 1 when `NFSU2_WORLD_FREEZE` is set, and
  the loop clears STEP after a simulated frame (`0x0058144C`). No retail code
  writes either. Untested in game.

**How to verify.** Write a pointer to a function that increments a counter into
`0x00865490` and read the counter after one second: expect about twice the
frame rate. Do the same in the main menu and during a loading screen: it still
counts. For the slot alternatives, the breakpoints in
[Queues and callback slots](#queues-and-callback-slots) apply.

---

## Free roam

Free roam is a track id that is a multiple of 1000. `NFSU2_FN_TRACK_LOADER`
tests it with a real division at `NFSU2_SITE_FREEROAM_TEST` (`0x0057F3F8`):
`mov ecx,1000; idiv ecx`, remainder zero selects the free-roam route files. The
id is the first dword of `NFSU2_RACE_PARAMETERS` (`0x0089E7A0`). The city's
free roam is 4000, and events on the same map share the track name `L4RA`
(`NFSU2_TRACK_INFO` + 0x40).

**How to verify.** Break at `0x0057F3FD` (the `idiv`) on a load into free roam:
`EAX` = 4000 and `EDX` = 0 after the step. On a load into a city race `EAX` is
4001 or higher and `EDX` is non-zero.

---

## What survives a race

```mermaid
flowchart TD
  S["NFSU2_GFSTEP_SWITCH_TRACK"] --> U7["state 7: NFSU2_FN_GF_UNLOAD_TRACK<br/>track layer freed"]
  U7 --> N{"same track name?<br/>NFSU2_SITE_SWITCH_NAMECMP"}
  N -- yes --> L5["state 5: TrackLoader<br/>region kept"]
  N -- no --> U8["state 8: NFSU2_FN_GF_UNLOAD_REGION<br/>region freed, RaceCoordinator deleted"]
  U8 --> L4["state 4: region loaded again"] --> L5
  L5 --> R6["state 6"]
```

| what | same-name switch (6 → 7 → 5) | different name, or back to the frontend |
|---|---|---|
| `NFSU2_CAREER` (static) | kept | kept |
| GLOBALB tables (`NFSU2_CAREER_RACES` and the rest) | kept, loaded once at boot | kept |
| streaming arena and resident tiles | kept | freed (state 8) |
| region bundle `TRACKS\<name>.BUN`: barrier descriptors, collision registry | kept | freed |
| track layer: `InGame*.bun`, routes and paths, trackmap, sky | freed and reloaded | freed and reloaded |
| barrier logic and the AI/GPS graph | rebuilt by the TrackLoader | rebuilt |
| `NFSU2_RACECOORD` object | kept; its session is rebuilt (`NFSU2_FN_RC_ON_TRACK_LOADED`) | deleted at `0x00580F8E`, rebuilt in state 4 |

Anything a mod writes into world, collision, barrier or routing data must be
re-applied after the next track load. A safe point is the transition to state
6 (`NFSU2_GFSTEP_BEGIN_RACING`).

**How to verify.** Read `NFSU2_RACECOORD` in free roam, enter a city race, and
read it again: the pointer is unchanged. Quit to the main menu: it reads 0.
Resume the career: it holds a new object. Break on
`NFSU2_FN_GF_UNLOAD_REGION`: it does not hit on a free-roam to city-race switch;
`NFSU2_FN_GF_UNLOAD_TRACK` does.
