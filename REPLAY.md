# Replay and the joylog

`SPEED2.EXE` has two unrelated systems with "replay" in their names. Do not
confuse them.

| | the **joylog** (sections 1 to 5) | the **snapshot replay** (section 6) |
|---|---|---|
| records | the simulation's *inputs* | game *state* |
| file | `CaptureJoylog.jlg` / `ReplayJoylog.jlg` | `REPLAY\REPLAY0.BIN` |
| purpose | reproduce a session exactly, with a per-frame check | the post-race instant replay |
| retail status | complete, and switched off by one dword nothing writes | present, and starved by one byte nothing writes |

All addresses are for the pinned build (imagebase `0x400000`, no ASLR). This is
static analysis. The only run-time observations come from one memory capture of
a mod-free race, and the text says where it uses them.

## 1. The switch and the files

`0x0057D6E0` runs once, before the frame loop, from the joylog init
`0x00580D90`:

1. If the master gate is 0, it returns.
2. If `ReplayJoylog.jlg` exists and has a non-zero size, it allocates a
   replay buffer and sets *replaying*.
3. Otherwise it creates `CaptureJoylog.jlg`, truncating any old one, and sets
   *capturing*.

Both names are bare, so they resolve against the current directory.

| address | meaning |
|---|---|
| `0x008650C8` | **Master gate.** Exactly one instruction references it, the read at `0x0057D6EE`. It is BSS, so it starts at 0. Nothing in the game writes it. |
| `0x008650CC` | **Flush request.** Write 1 and `NFSU2_FN_GAME_LOOP` calls `0x0057D860` at `0x005811FD` on the next frame. That appends the pending bytes and clears the flag. |
| `0x008650D0` / `0x008650D4` | replaying / capturing (0 or 1) |
| `0x008650D8` / `0x008650DC` | `JoylogBuffer*` for replay / capture. **NULL** until the joylog is enabled, and the replay pointer goes back to NULL when a replay ends. |

The mod-free capture reads 0 in all of these.

### How to verify

Search the instruction stream for the gate's address. The only hit should be
the `mov eax,ds:` load at `0x0057D6EE`.

## 2. Buffer, record format and channels

**The buffer.** `JoylogBuffer` is 0x4128 bytes. Its constructor is
`0x00572FD0`, and the `new` literals are at `0x0057D750` and `0x0057D7A8`.

| offset | field |
|---|---|
| +0x000 | `pos`, the absolute byte offset in the log |
| +0x004 | `pending`, bytes not yet flushed (capture) |
| +0x008 | `window_end`, absolute (replay) |
| +0x00C | `window_base`, the offset of `data[0]` |
| +0x010 | `size`: the file size on replay; on capture it grows |
| +0x014 / +0x01C | last channel / last *value* written. Both are write-only and exist only for the repeat counter at +0x020. |
| +0x024 | the file name, `char[0x104]` |
| +0x128 | the 16 KB data window |

The window streams. On replay, `0x0057E210` refills it whenever fewer than
0x100 bytes remain. On capture, `0x0057D5B0` (the writer) appends `pending`
bytes to the file under the same condition. **A log is bounded only by disk.**
There is no destructor flush. Up to 16 KB can still be in memory at exit
unless the flush request is set.

**The record.** `0x00573020` writes a record and `0x0057E2A0` reads one; each
is the exact inverse of the other.

```text
record  = u8 header, u8 payload[nbytes]       ; no file header, no magic
header  = (nbytes << 4) | channel             ; channel = 4 bits, so 16 at most
nbytes  = (nbits + 7) >> 3                    ; nbytes >= 16 wraps silently
payload = the value, little-endian
```

**The channel table.** It is at `0x007FB438`: 14 rows of 12 bytes,
`{u32 id; char *name; u8 maxRepeat; u8 skipOnRead; u16 pad}`, with
`id == index`. The writer (`0x0057D5D1`) reads byte +8 of a row and the
reader (`0x0057E31A`) reads byte +9. Reading the table one dword late also
produces plausible-looking rows, but with `id == index + 1`.

| ch | name suffix | producer / consumer | flags |
|---|---|---|---|
| 1 | `CONFIG` | `0x0057DDF0` / `0x00580130` | |
| 2 | `JOYEVENTS` | `0x005809C0` | |
| 3 | `TIMESTEP` | `0x0057EAD0` | maxRepeat 16 |
| 4 | `CHECKSUM` | `0x0057EE00`, `0x005FA770` | |
| 5 | `LOOP_COUNTER` | `0x0057EAD0` | |
| 6 | `QUEUEDFILE_STATUS` | `0x0057E800` | maxRepeat 16 |
| 7 | `MOVIE_PLAYER_STATUS` | `0x005660F0` | |
| 8 | `MEMORY_CARD` | 22 save/load functions | |
| 9 | `TRACK_STREAMER` | `0x005E6C10`, `0x005E7A40` | maxRepeat 16 |
| 10 | `RANDOM` | `0x0057ECB0`, `0x005815C0` | |
| 11 / 12 | `REPLAY_SNAPSHOT_INFO` / `_DATA` | **no producer** | skipOnRead |
| 13 | `PRINTF` | `0x0057D820`, the printf hook | skipOnRead |

Channel 0 is `NONE`.

- **maxRepeat.** A non-zero value makes the writer call `SleepEx(1)` once a
  channel repeats past the limit. It throttles busy-wait loops; it does not
  cap the size.
- **skipOnRead.** The frame-by-frame reader discards flagged records. A
  separate whole-file pass, `0x00573090`, ignores the flag.
- **A channel mismatch ends the replay.** If the record delivered is not on
  the channel the caller asked for, the reader sets `pos = size` (`0x0057E384`).
  It also calls `0x00579700`, which looks like a resync scan. That function
  computes a position and **stores nothing**: its whole body
  (`0x00579700`..`0x0057973F`) touches only registers.

**There are no state snapshots.** Not one call site of any joylog writer or
reader passes channel 11 or 12. The snapshot reader (`0x00580880`, called
once from `0x00580E2C`) is gated on `0x00864FEC`. That byte has one reference
(the read) and no writer. The retail joylog carries inputs and timing only.

### How to verify

- Read 168 bytes at file offset `0x003FB438`. Fourteen rows should parse with
  `id` equal to the index, and names should run from `JOYLOG_CHANNEL_NONE` to
  `..._PRINTF`.
- For each `push 0xb` or `push 0xc` found in front of a call to a joylog
  function, check the callee. Every one of them is the gated pre-pass.

## 3. What one frame records

```mermaid
sequenceDiagram
    participant GL as NFSU2_FN_GAME_LOOP
    participant J as joylog file
    GL->>GL: 0x005811FD flush if requested
    GL->>J: 0x005812BC checksum 0x0057EE00 (ch 4), not while racing
    GL->>J: 0x005812ED timestep 0x0057EAD0 (ch 3, ch 5)
    GL->>J: one of 0x005813AF / 0x005813ED / 0x00581434 / 0x0058146B: input pump 0x005809C0 (ch 2)
    Note over GL,J: capture writes each value;<br/>replay reads it back instead of the clock, the RNG or the pads
    GL->>J: while RACING, the checksum is 0x005FA770, reached through World::Update
```

**Input: `0x005809C0`.** On capture the pump polls two devices through
`0x0057B0B0`. The device bound is 2: `cmp esi,0x865930` at `0x00580AD2`, at a
stride of 0x1C8. It writes a count (8 bits) and then each event as 19 bits,
`(device << 16) | value16`. On replay it reads the same records and injects
them through `0x00579390`. **During a replay the hardware is never polled**:
`0x0057B0B0` has one caller, in the live branch.

⚠ **The pump has nine call sites**: four in `NFSU2_FN_GAME_LOOP` and five in
`NFSU2_FN_RC_ON_TRACK_LOADED`. So "one `JOYEVENTS` group per frame" is false
for any log that crosses an online race setup.

A rebuilt queue entry (`0x005793E8`) has the same bytes as a live one
(`0x0057B200`):

| offset | source |
|---|---|
| +0x00 | u16, `(magnitude << 8) | eventId` |
| +0x02 | device |
| +0x03 | event id |
| +0x04, +0x08 | copied from the registered binding |

The queue count is at `0x00865980` and holds at most 0x100 entries. Event ids
come from the 223-row `{id, name}` table at `0x007FABA8`. For example:
`0x8F` STEER, `0x91` THROTTLE, `0x94` BRAKE, `0xA3` NITRO_BOOST.

The value16 comes from one of **six** evaluator functions in slot +0x0C of
the 83 rows of the binding table at `0x007FDD10` (stride 0x20):

| evaluator | rows |
|---|---:|
| `0x00571C70` | 50 |
| `0x00571C10` | 11 |
| `0x005795C0` | 9 |
| `0x00571D50` | 6 |
| `0x00571CC0` | 5 |
| `0x00571BD0` | 2 |

Five of them end `shl eax,8 / add eax,[binding+8]`. `0x00571D50` instead
returns `[ebp+8]+0x100` on some arms. That is consistent with the encoding,
but it is not the same instruction pair. The low byte identifies the event.
Two bindings with the same event id on one device would therefore collide.
`0x00579410` computes a duplicate check and then overwrites the result at
`0x00579463`.

**Dispatch: the queue is replayed exactly, the callback argument is not.**
When the pump dispatches an event, it stores one byte at `0x00580D4D` into a
stack slot. Then at `0x00580D62` it pushes all four bytes of that slot as the
callback's magnitude. Callbacks are
`cdecl(device, eventId, magnitude, user)` (`add esp,0x10` at `0x00580D6B`).
The upper three bytes hold stale stack in a live run and something else on
replay. Two callbacks, `0x00407FC0` and `0x004080B0`, read the full dword,
and both only pass it to `0x0050D520`. That function is `ret 0xC`, an empty
stub. So the difference is invisible in retail as long as that stub stays
empty.

**Which callbacks exist is open.** There are 171 registration sites:
`0x00579410` ×165 and the two-device wrapper `0x005794B0` ×6. The 6 carry
callbacks registered nowhere else: `0x00446740`, `0x004C16A0` and
`0x0050C630`. A loop at `0x0052CDE6` adds runtime registrations from the
table at `0x007F91C8`. No full census of what every callback reads has been
done.

**Timestep: `0x0057EAD0`.** The timestep is an 8-bit count of 1/1800 s
ticks. `0x007A061C` holds 1800.0f and `0x007A0618` its reciprocal.

- **Capture.** It records the value on channel 3. On channel 5 it records
  `framesRendered & 0xF` (4 bits).
- **Replay.** It reads channel 3 into the timestep. It reads channel 5 and
  **discards** the result (`0x0057EAFC`, then `add esp,0x10; jmp`). Channel 5
  works purely as a tripwire on stream alignment.

Either way the timestep lands in `0x00865140`, and in seconds in
`NFSU2_FRAME_TIME`. The 0.05 s clamp times 1800 is 90, which fits in the
byte.

**Other channels.**

- **RNG.** The PRNG seed goes on channel 10 (32 bits, `0x0057ECB0`). Live, it
  is `time() + 0x12345678`.
- **Asynchronous results.** File-load completion (channel 6), the movie
  player (7), memory-card operations (8) and two track-streamer decisions (9)
  are all recorded. A replay therefore does not depend on disk speed.
- **Configuration.** `0x00580D90` writes a build-description string (pointer
  at `0x007FA734`) on channel 1. It then records or restores 22 startup
  globals on channel 1, among them `NFSU2_AUDIO_ENABLED`. **A replay
  overwrites those 22 globals with the captured values.**

**The checksum: `0x0057EE00`.** It runs while `NFSU2_GAMEFLOW_STATE` is not
6. It computes these terms:

| term | source |
|---|---|
| `W` | the World term `0x005F0F70`. It starts from world time, then for each car in `NFSU2_WORLD`+`NFSU2_O_WORLD_NCARS` does `h = h*0x21 - (int)((car+0x60 + car+0x64) * -65536.0f)`, then returns `(h>>16)+h`. |
| `F` | the open-screen term `0x0051BB20` |
| `R` | the PRNG state at `0x007EA624` |
| `N` | `framesRendered` at `0x0086514C` |

The car fields +0x60 and +0x64 are the car's world X and Y.

**Capture writes five 16-bit records per frame**: the sum
`(u16)(N+R+F+W)`, then W, F, R and N separately. **Replay compares only the
sum** (`cmp ax,si` at `0x0057EE54`) and reads the other four without using
them (`0x0057EE8E`..`0x0057EEAD`). A `.jlg` therefore already says which term
diverged; the game just never looks.

On a mismatch the checksum clears the replay pointer and the replaying flag,
then jumps to `NFSU2_FN_DEBUG_BREAK` (`int3`). Without a debugger attached,
that kills the process. In a race, `0x005FA770` checks the World term only and
calls `0x00573070` (`StopReplay`) instead.

**Printf.** On capture, `0x00580DA4` installs a print hook. Every engine print
then goes to channel 13 until the counter at `0x0086663C` reaches 0x40000
bytes.

### How to verify

- Disassemble `0x0057EE00`..`0x0057EF4B`. On the capture path you should see
  five `call 0x57d5b0`. On the replay path you should see one compared read
  and four `push 0x4; push 0x10; call 0x57e3b0` with no use of `eax`.
- Disassemble `0x0057EAE9`..`0x0057EB04`. The channel-5 read result is never
  used.

## 4. How big a log gets

A record is `1 + nbytes`. Per frame:

- timestep and loop counter: 4 bytes
- event count: 2 bytes
- each event: 4 bytes
- checksum: 15 bytes outside a race (five records), 3 bytes in one

A menu frame is about 21 bytes. A racing frame with six live controls is
about 33. At 60 fps that is roughly 1 to 2 KB/s, or a few hundred KB for a
three-minute race. Loads add channel-6 records, and printf adds up to 256 KB.

## 5. Turning it on

**The patch.** At `0x0057D6EE` (file offset `0x0017D6EE`), replace
`a1 c8 50 86 00` (`mov eax,ds:0x8650c8`) with `b8 01 00 00 00`
(`mov eax,1`). The instruction length is the same. Alternatively, write 1 to
the gate from `DllMain`. That survives, because `0x0057D6E0` does not run
until `NFSU2_FN_MAIN` calls `NFSU2_FN_SETUP_POOLS`.

**The procedure.**

1. Apply the patch and delete any `ReplayJoylog.jlg`.
2. Run the game and drive.
3. Set the flush request before quitting.
4. Rename `CaptureJoylog.jlg` to `ReplayJoylog.jlg` and run again.

A replay that reaches the end of the log has passed a per-frame comparison of
every car's X and Y, the frame count, the RNG state and the open screens. The
signature of a replay that stopped early is: gate set, both mode flags 0,
replay pointer NULL.

**What can make a correct replay fail.**

- **A different control binding or device order.** A log entry is matched to
  a node by event id within a device. A lookup that misses returns silently at
  `0x005793CB`.
- **Input outside the joy queue.** The cheat-code keystroke reader hooks
  `WndProc`, so it never reaches the joy queue.
- **The FPU environment.** A different x87 precision or rounding mode is
  reported as a desync.
- **The 22 restored config globals.** A replay overwrites them (section 3).
- **The `int3` on a desync.** Outside a race it kills the process. Hook the
  flag test at `0x0057EF25` to report the desync instead.

The joylog has no seeking: a replay always starts from the first frame.

### How to verify

After the patch, a first run creates `CaptureJoylog.jlg`. Its first record is
on channel 1: the low nibble of byte 0 is 1. A second run with the renamed
file should keep `0x008650D0` at 1 until the log is exhausted. At that point
the buffer's `pos` (+0x00) equals `size` (+0x10).

## 6. The snapshot replay, and why it never appears

The objects:

- **`ReplayManager`** is a static 0x34-byte object at `0x00865564`. Its
  constructor `0x0057AFA0` zeroes it, and no other code writes its fields.
- **`SnapshotManager`** is a 0x50F0-byte heap object pointed to by
  `0x008650B8`. `NFSU2_FN_RC_ON_TRACK_LOADED` allocates it, even offline.
- **`Snapshot`** objects are 0x9E8 bytes each: a 0x1E8 header and a 0x800
  bit buffer. The names `LAP_SNAPSHOT`, `INSTANT_REPLAY`, `HIGHLIGHT_SNAPSHOT`
  and so on are their name field at +0x08, looked up by `0x00578FD0`.

`REPLAY\REPLAY0.BIN` is written by `0x0057D3F0` as BinSections 0x39100,
0x39101 and 0x39102. Its only call site is gated by `ReplayManager+0x1C`. It
can be read back only through the generic BinSection loader (`0x00579340`).

**The UI exists.** Registry row 39 is `UI_ReplayControl.fng`. Its factory is
`0x004D7AD0` (non-NULL), its vtable `0x0079055C`, and its handler
`0x004D7BD0`. The twelve `JOY_EVENT_REPLAY_*` names (ids 0x83 to 0x8E) are
orphaned: no binding row, no `RegisterJoyEvent` call and no compare uses them.

**The soak driver is inert.** `0x0057BE30` runs every frame. It only fires
when the frame counter at `0x007FB724` equals `SnapshotManager+0x20 - 1`, and
the constructor sets +0x20 to `0x7FFFFFFF` (`0x0057A913`).

```mermaid
flowchart TD
    A["ReplayManager+0x00 at 0x00865564<br/>no writer, reads 0"] --> B["snapshot tick 0x00581050<br/>never sets SnapMgr+0x04"]
    B0["SnapMgr+0x8C bitstream = NULL<br/>the tick's first exit, 0x00581053"] --> B
    B --> C["0x0057D060 never runs:<br/>LAP_SNAPSHOT count SnapMgr+0xBC stays 0"]
    C --> D["post-race menu 0x004BEE10 hides Replay<br/>(guard 0x004BEFF0)"]
    D --> E["UI_ReplayControl.fng never opens"]
    E --> F["0x004C11A6 RequestState(5) never fires"]
    F --> G["RCSTATE_INSTANT_REPLAY never entered"]
```

The RaceCoordinator's handler table is at `0x0080214C`, dispatched at
`0x00600FE3`. The `NFSU2_RC_STATE_NAMES` strings beside it are referenced by
nothing. State 5's handler, `0x00603E20`, does nothing on enter or tick and
restores the cameras on exit. Message 5 is honoured only in the LOADING
state.

**Setting `ReplayManager+0x00` alone is not enough.** The tick's first test
(`0x00581053`) exits when the joystick bitstream at `SnapMgr+0x8C` is NULL,
and it is NULL mid-race. Bringing the instant replay back would need both,
and that has not been tried (**open**).

### How to verify

In the mod-free race capture, these read:

| address | value |
|---|---|
| `0x00865564` | 0 |
| `SnapMgr+0x78` / `+0x7C` | -1 / -1 |
| `+0x8C` | 0 |
| `+0xBC` | 0 |
| `+0x20` | `0x7FFFFFFF` |

In a debugger, a breakpoint on `0x004C11A6` never hits across a full race and
its results screen.

## Open questions

- A full census of the joy callbacks and what each reads: the 171 static
  registrations plus the runtime loop. This is the remaining audit behind the
  determinism claim.
- What 21 of the 22 restored config globals control. Only
  `NFSU2_AUDIO_ENABLED` is identified.
- Whether supplying a bitstream and setting `ReplayManager+0x00` restores the
  instant replay, and what it costs per frame.
- Where the text that `0x0057E690` extracts from a replay log's printf channel
  ends up.
