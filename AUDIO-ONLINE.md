# Audio, music and the online stack

This document covers two subsystems that share one region of `.text`: EA's
in-house audio engine, and the online and LAN client built on EA's GmUtil
SDK. All addresses are for the pinned `SPEED2.EXE` (imagebase `0x400000`, no
ASLR). Everything here is static analysis. Nothing was observed in a running
game unless the text says so, and open items are marked **open**.

## 1. Where the libraries are

Both subsystems are mostly statically linked EA libraries. The ranges are
defined in the header:

| range | library |
|---|---|
| `NFSU2_TEXT_LIB_EA_SND_BEGIN`..`_END` (`0x0071FE8A`..`0x007359E0`) | EA SND mixer core, V9.03.04. It owns DirectSound. |
| `NFSU2_TEXT_LIB_EA_SPCH_BEGIN`..`_END` | EA SPCH speech, V3.17.02 |
| `NFSU2_TEXT_LIB_PATHFINDER_BEGIN`..`_END` (`0x00738E20`..`0x0073D5A0`) | EA Pathfinder interactive music, V4.04.11 |
| `NFSU2_TEXT_LIB_GMUTIL_BEGIN`..`_END` (`0x0073D5A0`..`0x0075A600`) | GmUtil: lobby, then transport from `NFSU2_TEXT_LIB_GMUTIL_NET_BEGIN`, RC4 variant, HTTP/TLS |
| `NFSU2_TEXT_LIB_MD5_BEGIN`, `NFSU2_TEXT_LIB_SHA1_BEGIN` | MD5 and SHA-1, used by the login |
| `NFSU2_TEXT_LIB_WS2_THUNKS_BEGIN`..`_END` | 22 `ws2_32` import thunks |

What follows `0x0075BC7E` is the MSVC CRT, not more SDK. The only audio
import is `dsound.dll!DirectSoundCreate`, imported by ordinal. There is no
third-party audio middleware.

### How to verify

Each `_BEGIN` comment in `nfsu2.h` names an anchor string. Find the string
and confirm its referencing instruction falls inside the range. For example,
`0x0073B130` is the only reference to the Pathfinder version banner.

## 2. The audio manager

`NFSU2_AUDIO_MANAGER` (`0x0082B884`) is a **pointer** to a 0xEC-byte object.
`NFSU2_FN_AUDIO_MGR_CTOR` constructs it inside `NFSU2_FN_AUDIO_SETUP`
(`0x004859B0`), and that function also creates the Audio Memory Pool.

**The pool size is decided by a flag.** `NFSU2_AUDIO_ENABLED` is read before
the pool exists. The pool is 4 MB when it is set and 16 KB when it is clear.
The flag also gates the demux `NFSU2_FN_AUDIO_PLAY_ID` and the tick
`NFSU2_FN_AUDIO_TICK`.

| field | meaning |
|---|---|
| +`NFSU2_O_AUDIOMGR_FE_MODE` (+0x90) | 1 = frontend. The constructor sets it, so the game boots in frontend mode. In game it is not 1 (a race capture reads 5). |
| +0xA0 | the jukebox object that owns the shuffle bags (section 3) |
| +`NFSU2_O_AUDIOMGR_BANK_B` / `_BANK_A` | the two frontend bank objects |

`NFSU2_AUDIO_SLOTPOOLS` (`0x0082AF34`) holds seven fixed-stride mixer slot
pools, all created by `NFSU2_FN_MIXER_POOLS`. Their element sizes are
immediates in that function. Their counts come from fields on the manager,
so they are not in the image. These pools, not the sounds themselves, are
what most of the Audio pool's live allocations are.

`NFSU2_FN_AUDIO_TICK` runs from two places:

- `NFSU2_FN_GAME_LOOP`, at `NFSU2_SITE_AUDIO_TICK_LOOP`
- the window procedure, at `NFSU2_SITE_AUDIO_TICK_WNDPROC`

That second site keeps audio running while the message pump blocks.

`NFSU2_AUDIO_DEBUG_ENABLE` is zero in retail. Set it non-zero and the engine
logs its mixer graph, stream ids and track changes.

### How to verify

Disassemble `NFSU2_FN_AUDIO_SETUP`. It reads `0x007FAAA8`, then runs
`neg/sbb`, `and 0x3FC000` and `add 0x4000`. The result is the size passed
to the pool registrar.

## 3. EA Trax: the licensed music

**The table.** `NFSU2_TRAX_ENTRIES` (`0x007ECD80`) holds `NFSU2_N_TRAX` (27)
rows of `nfsu2_trax_entry`, each 0x10 bytes of four `char*`: title, artist,
album, playWhen. It ends at `NFSU2_TRAX_ENTRIES_END`.

- Rows 0 to 5 point playWhen at `NFSU2_STR_PLAYWHEN_FE` ("FE"). Those are
  the 6 menu tracks.
- Rows 6 to 26 point at `NFSU2_STR_PLAYWHEN_IG` ("IG"). Those are the 21
  racing tracks.
- Two 16-byte rows after the table are localisation replacements, not tracks.

The jukebox settings are part of the profile:

- **Per-track choice.** `NFSU2_TRAX_CONFIG` holds 27 × `nfsu2_trax_config`,
  each `{u32 index; u8 playWhen}`: 0 off, 1 menu, 2 racing, 3 all.
- **Shuffle.** `NFSU2_TRAX_SHUFFLE` holds the shuffle flag.
- **Applying a change.** Write either, then call
  `NFSU2_FN_TRAX_REBUILD_MASKS`.

```mermaid
flowchart LR
    T["NFSU2_FN_MUSIC_TICK 0x0047B080<br/>(also 0x0047B260)"] -->|"override latch != -1"| X[no auto-advance]
    T -->|"mode +0x90 == 1"| FE[FE bag]
    T -->|otherwise| IG["IG bag, only if a RaceCoordinator<br/>exists and 0x004A9330() is false"]
    FE --> P["NFSU2_FN_TRAX_PICK<br/>clear the bit, sequential or random"]
    IG --> P
    P --> PL["NFSU2_FN_TRAX_PLAY_INDEX<br/>bound 27, stop, play, retitle HUD"]
    PL --> S["NFSU2_FN_STREAM_PLAY<br/>(Pathfinder)"]
```

**The bags.** They live on the **jukebox** object,
`*(NFSU2_AUDIO_MANAGER + 0xA0)`, and not on `NFSU2_AUDIO_MUSIC_MANAGER`.

| role | frontend | in-game |
|---|---|---|
| master mask | +0x84 (stock `0x3F`) | +0x8C (stock `0x7FFFFC0`) |
| remaining mask | +0x88 | +0x90 |
| cursor | +0xA8 | +0xAC |
| track count | +0x94 (6) | +0x98 (21) |

The shuffle flag is at +0x9C, copied from the profile. Each pick clears its
bit in the remaining mask, so a bag drains before it refills: sampling
without replacement. `NFSU2_RACE_TYPE == 8` also selects the frontend bag.

**Starting a track.** `NFSU2_FN_TRAX_PLAY_INDEX` (`0x0047AF90`) is a
`thiscall(idx)` on the music state object. It has no direct caller: it is
reached by one tail jump from `0x00480C1A`. `NFSU2_FN_STREAM_PLAY` unpacks
its id as `slot = (id>>8)&0xF, index = id&0xFF`.

**The override latch.** `NFSU2_MUSIC_OVERRIDE` (`0x0082AFD4`) is compared with
-1 at four sites. Any other value freezes auto-advance. Two of the compares
(`0x0047B0B1`, `0x0047B196`) are in `NFSU2_FN_MUSIC_TICK`. The other two
(`0x0047B31B`, `0x0047B5AD`) are in a **second** music tick, `0x0047B260`.
How that second tick relates to the first is **open**.

⚠ **The table cannot be extended in place.**

- 27 appears as `cmp …,0x1B` at ten sites: `0x0046B7B2`, `0x0046B85C`,
  `0x0046B8CF`, `0x0046B972`, `0x0046BA1C`, `0x0046BA8F`, `0x0047AD8A`,
  `NFSU2_SITE_TRAX_BOUND`, `0x0047B27F` and `0x0047B3AD`.
- It also appears as four `mov edi,0x1B` loop starts in
  `NFSU2_FN_TRAX_PICK`.
- The masks are 27 bits wide, the config array is a fixed 216 bytes, and
  live data follows the table.

Retitling a track or moving it between FE and IG is a pure pointer write.

**The files.** `NFSU2_MUS_PATH_PTR` and `NFSU2_MPF_PATH_PTR` are the two
dwords that name `PFData/MusicSFX.mus` and `.mpf`. Repointing them moves the
whole music system to another file pair. Loose files in `pfdata/` override
`sdat.viv`.

The stock `.mpf` is 6,840 bytes:

- header: `xDFP`, version 4, sub-version 0, 1 track, 3 sections, 79 events,
  162 nodes
- samples table: `NFSU2_N_MPF_SAMPLES` (43) entries of
  `{u32 offset, u32 duration_ms}` at file offset `NFSU2_MPF_SAMPLES_OFFSET`
- each offset is scaled by `NFSU2_MPF_OFFSET_SCALE` and lands exactly on an
  `SCHl` header in the 125,873,408-byte `.mus`
- the stream header gives 2 channels at 32,000 Hz, codec field 2

**How the 27 Trax rows map onto the 43 streams is open.**

### How to verify

- Read 27 × 16 bytes at `0x007ECD80`. Dword 3 of rows 0 to 5 should equal
  `0x00789BD8`, and of rows 6 to 26 `0x00789AF4`.
- In game, `+0x88` or `+0x90` on the jukebox should be missing exactly one
  bit relative to its master mask: the bit of the track that is playing.

## 4. Mix scenes, SFX and engine sound

**Mix scenes.** There are ten `{char* name, u32 id}` records at
`NFSU2_MIX_SCENES`, each with a permanently allocated control object, and
`NFSU2_FN_MIX_BIND_ALL` binds them. Each scene's entry point has exactly one
direct call, from a short thunk in `0x00510ED0`..`0x00510FE0`. The vtable
slots hold those thunks; **there is no single mix-scene vtable**.

On apply, `NFSU2_FN_MIX_APPLY` may return a negative value. The scene is then
re-bound and the apply retried. That lazy re-init is the scene transition.
Four `.mxb` mixmaps sit at `NFSU2_MIXMAP_TABLE`.

The `0x____721E` scene ids are neither cshash nor cihash of their names
(**open**).

**Frontend SFX: a byte matrix, no hashing.**

```text
id = NFSU2_SOUND_MATRIX[event*27 + widget]
```

The matrix is `signed char[26][27]`, and `NFSU2_SOUND_SILENT` (0xFF) means no
sound. `NFSU2_FN_SOUND_MATRIX_BUILD` is the only writer and
`NFSU2_FN_PLAY_FE_SOUND` the reader. `NFSU2_FN_AUDIO_PLAY_ID` then splits the
id space:

- ids 0x00 to 0x16 go to bank +0x78
- ids 0x17 to 0x5D go to bank +0x74, with 0x17 subtracted
- ids from 0x5E up are dropped silently

The tables of event and widget names (`NFSU2_FE_SOUND_EVENTS`,
`NFSU2_FE_SOUND_WIDGETS`) are never read. Rows 20 to 25 (the on-screen
keyboard) are never written, so **keyboard input is silent** on PC.

**Engine sound: four tables and a switch.**

1. `NFSU2_FN_CAR_AUDIO_INDEX` maps a car type to an audio index through a
   31-arm switch whose default is 18. The mapping is not the identity.
2. `NFSU2_AUDIO_CAR_TABLE`, indexed by (audio index, upgrade level 0..3),
   gives an engine row, a gear index and a turbo index.
3. The rows come from `NFSU2_ENGINE_TABLE` (43 × 0x4C),
   `NFSU2_ENGINE_DECEL_TABLE`, `NFSU2_GEAR_TABLE` and `NFSU2_TURBO_TABLE`.

The engine record's `NFSU2_O_ENGREC_MAXRPM` and `_IDLERPM` match each `.gin`
file's own header. AI and traffic cars use `NFSU2_FN_AI_ENGINE_PICK` instead.
**No audio loader checks a file magic.**

### How to verify

- Count the non-0xFF bytes in rows 20 to 25 of the 702 bytes at `0x00837FE0`
  after boot. There should be none.
- Each thunk in `0x00510ED0`..`0x00510FE0` is the only caller of its scene
  entry point (`0x0046D150`..`0x0046D580`).

## 5. Online: what ships

The whole client ships: GmUtil, the UDP session layer, a dedicated server
(`server.dll`), and **42 OL/LAN screens**. All 42 have a live factory in
`NFSU2_FNG_REGISTRY`.

**The menu path to it is ungated.** `NFSU2_FN_MAIN_MENU_HANDLER` stores 8
(online) to `NFSU2_GAME_MODE_BITS` at `NFSU2_SITE_SET_MODE_ONLINE`, with no
condition in front of the store. It then calls `NFSU2_FN_CREATE_LOGIN_FLOW`.

**There is no online gameflow state.** The one value that branches is
`NFSU2_GAME_MODE_BITS`. The same car-select, customize, options and
post-race screens test it as `== 8` for online and `== 0x200` for LAN. The one
online-specific race artefact is result code 12 in `NFSU2_RACE_RESULT_CODES`.

**The login flow is a list of screens.** `NFSU2_LOGIN_FLOW` is a pointer to
a 0x154-byte sequencer. It is built by `NFSU2_FN_LOGIN_FLOW_CTOR` and walked
by `NFSU2_FN_LOGIN_FLOW_NEXT`. It holds six `{next, prev, fngName, predicate,
predicate}` nodes at `NFSU2_O_LOGINFLOW_LIST`, in this order:

1. ISPConnect
2. EALogin
3. WebOffer2
4. SelectPersona
5. CreateUser
6. UseExisting

## 6. Transport

- **UDP only.** `NFSU2_FN_TRANSPORT_FACTORY` picks a transport class from
  flag bits. The only literal ever passed is `NFSU2_TRANSPORT_FLAGS_UDP`, so
  the TCP, SRP and TAPI/serial transports are dead code.
- **Sockets.** `NFSU2_FN_CREATE_SOCKET` makes every socket non-blocking.
  Every datagram socket also gets `SO_BROADCAST`.
- **Threads.** The OL thread `NFSU2_FN_OL_THREAD` is a 50 ms timer, not a
  receive loop. Receives are polled each frame.
  `NFSU2_SITE_SELECT_CALL` is the image's only `select()`.
- **Where the ws2_32 calls are.** Most are in `0x0074A0B0`..`0x0074AD54`.
  `WSAStartup` (`0x00754248`) and `WSACleanup` (`0x007542DC`) are outside
  that range.

| port | role | stored |
|---|---|---|
| 20920 | EA lobby | `NFSU2_PORT_EA_LOBBY`, u16 **host order** (bytes `B8 51`). It is also read by the `nfs5` room open at `0x00590A42`. |
| 9900 | local lobby | `NFSU2_PORT_LOCAL_LOBBY`, host order (`AC 26`) |
| 3658 | in-race session | `NFSU2_PORT_RACE_SESSION`, host order (`4A 0E`). Read at `0x0058DE07`, `0x0058F4A5` and `0x0058F66E`. |
| 9999 | LAN discovery | `NFSU2_PORT_LAN_DISCOVERY`: literal network-order bytes `27 0F` inside `NFSU2_FN_LAN_DISCOVER` |
| 13505 | buddy default | `NFSU2_PORT_BUDDY_DEFAULT` |

There is no `htons()` call. **Where the stored host-order ports are swapped
for the wire is open.**

**EA or localhost.** `NFSU2_EA_HOSTNAME` holds `*pcnfs05.ea.com`. The leading
`*` is a GmUtil sentinel. It is the only matchmaking host in the image.
`NFSU2_LOCAL_ADDRESS` is a writable 16-byte buffer, initialised to
`127.0.0.1`. Two LAN screen handlers `strcpy` an address into it, at
`0x004A2EA3` and `0x004FB70F`; `NFSU2_FN_CONNECT_TO_SERVER` only reads it.
The choice between EA and local is one compare, `NFSU2_SITE_PICK_LOCAL`:
`[NFSU2_GAME_MODE_BITS] == 0x200`. The lobby connect is GmUtil `0x00745160`
(6 arguments).

**The in-race protocol.**

- **Message names.** They are in the clear at `NFSU2_STR_RACE_MSG_NAMES`, in
  the form `MSG_<R|U>_<SC|CS|BI>_<NAME>` (reliable or unreliable; server to
  client, client to server, or both ways). Both channels share one UDP socket.
- **The car state.** `NFSU2_FN_NET_QUANTIZERS` builds the per-car state
  vector. Most fields step by 0.01:
  - position: ±16384 for X and Y, ±2048 for Z
  - velocity: ±200, read from `0x007FC6EC`
  - matrix: ±1
  - acceleration: ±100
  - angular velocity: ±20
- **Exceptions to that step.** Control input steps by 0.05, hydraulics by
  0.125 and RPM by 100. Gear, car slot, car type and part index are integers.
- ⚠ **The velocity bound is a global, not a pair of immediates.** Nothing
  else in the quantizer table works that way. The global is also read by a
  physics speed clamp, `0x0059C5F0` (compare at `0x0059C660`). Widening the
  network range retunes the physics too.

### How to verify

- Read the words at `0x007FBDFC`, `0x007FBE00` and `0x007FBE04` as
  little-endian. You should get 3658, 20920 and 9900.
- At `NFSU2_SITE_PICK_LOCAL` you should see `cmp [0x850078],0x200` followed by
  `sete`.

## 7. The lobby: requests and the drain

**Requests.** Lobby verbs are dword immediates whose bytes spell a tag, such
as `0x61757468` = `'auth'`. String tooling cannot find them. They are pushed
into `SendRequest` `0x005869A0`, which **does not send**: it enqueues on
`net+0x3C` and returns an id.

| verbs (push site) |
|---|
| `acct` `0x00587126` · `lost` `0x00587211` · `cper` `0x00587385` · `dper` `0x00587431` · `auth` `0x00588A0B` · `pers` `0x00588ADE` · `rank` `0x00588D19` |
| `gsta` `0x0058A9ED` · `rept` `0x0058BD13` · `gcre` `0x0058D688` · `gjoi` `0x0058D7DA` · `gdel` `0x0058D901` · `glea` `0x0058D919` · `auxi` `0x0058E1F1` · `onln` `0x0058E366` |
| `user` `0x0058E8E3` · `gsea` `0x0059077F` · `conn` `0x0058870E` · `sele` `0x00586BE1` · room product `nfs5` `0x00590A67` |

`offl` (`0x0074431C`) and `disc` (`0x00744340`) arrive as `mov`, not `push`.
The `'auth'` reply handler, `0x004B9110`, compares eight error tags at
`0x004B912C`..`0x004B91D0`: `logn`, `blak`, `imst`, `pass`, `ikey`, `tosa`,
`dber` and `lock`.

**The drain.** `0x00586760` is the pump. It runs only when no request is in
flight: `mov eax,[edi+0x4c]; test; jne` at `0x005867C2`..`0x005867C9`. It pops
`net+0x3C` into `net+0x4C` and transmits through GmUtil `0x007446C0`, the
generic request transmit, at `0x005867F6`. Its callers are `0x0060AF36` (the
second state machine, `0x0060AEE0`, in state 1) and `0x004F45F7`. The
protocol engine `0x00745540` has one caller, `0x00586779`.

**Faults in the shipped code.**

- **The send result is never tested.** It is stored as a handle at
  `0x005867FE`. A failed send (-1 or -2) therefore leaves the queue blocked
  forever.
- **A failed allocation is dereferenced.** The `'conn'` request is allocated
  through `NFSU2_FN_NEW_DROPS_POOL_ID` (`push 3; push 0x2C`). That function
  drops the pool id and calls CRT `malloc`, so requests never touch
  `NFSU2_POOL_ONLINE`. If `malloc` returns NULL, the NULL arm at `0x00588739`
  stores through the pointer it just tested (`0x0058873E`) and loads through
  it again (`0x00588744`).
- **The Online pool stays unused.** It is 215,040 bytes, created at boot by
  `NFSU2_FN_CREATE_ONLINE_POOL`, and reads 0 used because no allocation
  reaches it.

### How to verify

- Disassemble `0x005867C2`..`0x005867FE`. You should see the in-flight check,
  the unlink, the transmit and the unchecked store.
- Disassemble `0x006D7110`. It is `mov eax,[esp+4]; push eax; call 0x75c6c8;
  add esp,4; ret`, and the second argument is never read.

## 8. The connect state machine

The online tick reads `0x008500CC`, `0x008500D0` and `0x008500D4`. They are
the fields +0x4C (rollback byte), +0x50 (current state) and +0x54 (previous
state) of one object at `0x00850080`.

- **The setter.** `0x005031B0` does `prev = cur; rollback = 0; cur = arg`.
  It has 51 call sites, every one with `ecx = 0x850080`. Two functions inline
  the same three stores by absolute address: `0x005309E0` (state 3) and
  `0x00558F50` (state 0x11).
- **The rollback byte.** Seven sites set it, all in error-raising reply
  handlers. The next tick reads it and restores the previous state. The tick
  functions that do this are `0x004CFCB0`, `0x004CFD80`, `0x004CFE10` and
  `0x004CFEE0`; only the last returns -2.
- **The ladder.** `0x004CFEE0` advances toward a target state. It dispatches
  `current − 2` through an 11-entry table at `0x004D0324`, so it covers states
  2 to 12.

```mermaid
stateDiagram-v2
    [*] --> S4: 2,3 advance
    S4 --> S5: STARTUP
    S5 --> S6: connect reply (0x004B9090)
    S6 --> S7: issue 'auth'
    S7 --> S8: auth reply (0x004B9110)
    S8 --> S9: issue 'pers'
    S9 --> S10: persona reply (0x004B9220)
    S10 --> S11: open the nfs5 room
    S11 --> S12: room ready
    S12 --> S13: issue 'user' + 'rank'
    S14 --> S15: issue (0x004E37D0)
    S15 --> S16: reply 0x004D0350, status 0
    S16 --> S17: driver picks it up
    S7 --> S6: rollback byte set
```

Every even state from 4 to 12 issues one request. Every odd state from 5 to
11 takes the default arm: it waits, because the reply handler advances it.
The reply handlers `0x004B9090`, `0x004B9110`, `0x004B9220` and `0x004D0350`
have **no direct callers**. Each is pushed once as a callback address. So a
search for writers of the state that walks callers finds none of them. State
16 is written exactly once, at `0x004D0377`.

`0x00586B80` is the transport completion callback. On success it sets
`net+0x48 = 1` and sends `'sele'` with a fixed option string (one reference,
`0x007A1368`).

### How to verify

In a debugger, break on `0x005031B0` and step through the online login.
`[esp+4]` should run 4, 5, 6, … in ladder order. A bad password should make
the next tick call it with the previous state.

## 9. LAN, end to end

```mermaid
sequenceDiagram
    participant H as host game
    participant D as server.dll
    participant C as client game
    H->>H: NFSU2_FN_LAN_MENU_ENTRY: mode = 0x200
    H->>H: NFSU2_LAN_IS_HOST = 1
    H->>D: NFSU2_SITE_START_SERVER: LoadLibraryA("server"), StartServer
    H->>H: own IP into NFSU2_LOCAL_ADDRESS, port 9900
    C->>C: NFSU2_FN_LAN_DISCOVER: 384-byte 'gEA' to 255.255.255.255:9999
    H-->>C: advert reply, one text record per server
    C->>C: pick server: NFSU2_LAN_IS_HOST = 0, strcpy host, copy port
    C->>D: NFSU2_FN_CONNECT_TO_SERVER, local branch (mode 0x200), to the host's lobby
    C->>H: race over UDP 3658
```

- **Discovery.** Replies are tab- and newline-delimited text. They land in
  the 0x800-byte buffer at `NFSU2_O_LANBROWSER_BUFFER` on the server-browser
  screen (`NFSU2_VTABLE_LAN_BROWSER`). Each record becomes a 0x24-byte node.
  The host stays a string all the way to the connect call (`inet_addr` is
  not imported).
- **The server DLL.** It exports StartServer, StopServer and
  IsServerRunning. Their addresses are cached at `NFSU2_SERVERDLL_START`,
  `_STOP` and `_RUNNING`.
- ⚠ **A host cannot also join itself.** The host writes its own LAN IP into
  the same buffer the loopback client reads.
- **Broadcast reach.** Discovery is a broadcast, so it does not cross
  subnets. A layer-2 VPN avoids the problem.
- **The game room.** `NFSU2_VTABLE_OL_GAMEROOM` keeps its players in a
  linked list. `NFSU2_O_GAMEROOM_MAXPLAYERS` is initialised to 10, and that
  is the only cap candidate found (**open**).

**Redirecting the internet path takes two writes.** Put a hostname in
`NFSU2_EA_HOSTNAME` and a host-order port in `NFSU2_PORT_EA_LOBBY`. The
alternative is to force mode 0x200 and run `server.dll` yourself. A full
replacement server must also speak GmUtil's `$TAG=value` protocol and the
`RC4+MD5-V2` login.

### How to verify

1. Force mode 0x200.
2. Take the LAN path on two machines on one subnet.
3. Break on `NFSU2_FN_NET_SEND` and `NFSU2_FN_NET_RECV`.

Traffic should appear on 9999, then 9900, then 3658.

## Open questions

- How the 27 Trax rows map onto the 43 Pathfinder streams, and what the
  second music tick `0x0047B260` is for.
- How the mix-scene ids are formed.
- Where the host-order ports are byte-swapped for the wire.
- The game room's real player cap.
- The names of the connect states beyond 17. Whether `GmLanAdvertise`
  (`NFSU2_FN_LAN_DISCOVER_REPLY`) leaks four uninitialised bytes of a fresh
  record into every advert.
