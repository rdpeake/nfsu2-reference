# Saves and profiles

Where the game keeps profiles, what a profile file contains, what is restored
from it and what is rebuilt, and the one boot-time decision that depends on
the save folder.

## 1. Where saves live

The game builds its save root once, during front-end setup, in
`NFSU2_FN_SAVE_DIR_NONEMPTY` (0x004A9C40):

```mermaid
flowchart LR
    A["SHGetFolderPathA(CSIDL_LOCAL_APPDATA | CREATE)"] --> B["+ '\' + *NFSU2_SAVE_LEAF_PTR<br/>(default NFSU2_STR_SAVE_LEAF,<br/>'NFS Underground 2')"]
    B --> C[CreateDirectoryA, one level only]
    C --> D["NFSU2_FN_SAVE_SET_ROOT_THUNK<br/>-> NFSU2_FN_SAVE_SET_ROOT<br/>strncpy(device+0x174, path, 0x104)"]
```

The resulting string is cached on the save device. To read it in a running
game, follow **two** pointers from the anchor:

```
device = *(u32 *)( *(u32 *)NFSU2_SAVE_DEVICE_ANCHOR + NFSU2_O_SAVE_DEVICE_SLOT )
root   = (char *)( device + NFSU2_O_SAVE_DEVICE_ROOT )        /* char[0x104] */
```

Stopping one dereference short lands on another object whose bytes look like a
path but are the profile name.

Inside the root, each profile is one extensionless file in a folder of the
same name: `<root>\<ProfileName>\<ProfileName>`.

Facts that matter when redirecting saves:

- `NFSU2_SAVE_LEAF_PTR` is a pointer in `.data`, read once (at 0x004A9C80).
  Repointing it works only before the front end starts; after that, overwrite
  the 0x104-byte root buffer in place and the next save goes there.
- Both `CreateDirectoryA` calls (root and per-profile folder) create a single
  level. A leaf containing a path separator must have its parent folders
  created beforehand.
- The game never calls `SetCurrentDirectory`; other data (`memcard\`,
  `pfdata\`) is loaded relative to the working directory, not the save root.

### How to verify

- Debugger: after the main menu appears, evaluate the two-pointer chain above;
  the string is your `%LOCALAPPDATA%\NFS Underground 2`.
- In game: create a profile named `TEST`; the file
  `%LOCALAPPDATA%\NFS Underground 2\TEST\TEST` appears on the first save.
- `python3 verify.py SPEED2.EXE --only code,string` checks
  `NFSU2_FN_SAVE_SET_ROOT`, the thunk and `NFSU2_STR_SAVE_LEAF`.

## 2. The "save folder is non-empty" byte, and the PSA skip

The same function lists `<root>\*` and reports whether it holds anything
besides `.` and `..`. The boot memory-card callback stores the answer at
`[NFSU2_SAVE_DEVICE_ANCHOR] + NFSU2_O_SAVE_DEVICE_NONEMPTY` (byte `+5`). It has
one reader: the PSA movie screen's handler `NFSU2_FN_PSA_MOVIE_MSG`
(0x004C53D0).

```mermaid
stateDiagram-v2
    [*] --> Playing: LS_PSAMovie.fng
    Playing --> Next: movie finished (always)
    Playing --> Next: button, if anchor != 0 and byte +5 != 0
    Playing --> Playing: button, if the save folder is empty
    Next --> [*]: next boot screen
```

So on a fresh install, or with a redirected save root that is still empty, the
public-service-announcement movie cannot be skipped; once any file or folder
exists in the root it can. The other boot movies are not gated by this byte.

### How to verify

- In game: rename your save root folder away (or point the leaf at a new empty
  folder) and launch: pressing a button during the PSA movie does nothing.
  Put any file in the root and relaunch: the button skips it.
- Debugger: read the byte at `[NFSU2_SAVE_DEVICE_ANCHOR] + 5` at the main
  menu - 1 with existing profiles.

## 3. What is in a profile

The profile write is `0x0052A280` (player write): the car collection first,
then the career, then options and other per-player data. The career part is
`0x00514530` and has a fixed shape:

```mermaid
classDiagram
    class CareerSave {
      stage[8]  0x101 bytes each
      fixed     0xD30 bytes
      sms       NFSU2_SMS_SAVE_BYTES
      tail      0x1A4 bytes
    }
    class StageRecord_0x101 {
      +0x00 u32 regularWins[35]
      +0x8C u32 sponsorWins[4]
      +0x9C u32 urlWins[10]
      +0xC4 u32 showcases[6]
      +0xDC s32 outrunsWon
      +0xE0 f32 totalReputation
      +0xE4 s32 racesFinished
      +0xE8 u32 sponsor[5]  "cshash of the sponsor name, 0 = none"
      +0xFC u8 stageFinished
      +0xFD s32 settings  "saved as the stage index"
    }
    class Fixed_0xD30 {
      +0x000 s32 cash  "Career+0x7134"
      +0x00B s32 currentStage
      +0x00F s32 logCount
      +0x013 log[384]  "8 bytes each"
      +0xC13 u8 isCareerStarted, u8 hasCarBought
      +0xC15 u32 activeCarSlotHash
      +0xC19 u8 spawnValid, vec spawn position, u16 heading
      +0xC30 u8 moneyCollected[256]
    }
    class Tail_0x1A4 {
      16 bytes  Career+0x8869
      0x190 bytes  Career+0x887C, incl. the stage-announce latch
      u32 pending race hash
    }
    CareerSave *-- StageRecord_0x101
    CareerSave *-- Fixed_0xD30
    CareerSave *-- Tail_0x1A4
```

The stage record mirrors `nfsu2_career_stage` except for the two pointers,
which are **saved as join keys**: the sponsor as the hash of its name, the
settings as the stage index. The fixed block also saves the DDay gate bytes
(`NFSU2_O_DD_GATE1`, `NFSU2_O_DD_GATE2`) and a few fields whose meaning is not
known (`Career+0x872C`, `+0x8764`). The SMS inbox is written by
`NFSU2_FN_SMS_WRITE_SAVE`, `NFSU2_SMS_SAVE_REC` bytes per slot.

## 4. Loading a profile

```mermaid
sequenceDiagram
    participant FE as front end
    participant P as 0x005344D0 player read
    participant C as 0x00529230 career read
    participant S as 0x00514400 stage read x8
    participant T as tables (GLOBALB)
    FE->>P: profile bytes
    P->>P: NFSU2_FN_INIT_ON_PROFILE_LOAD(1) - reset career state
    P->>P: car collection read (0x00516850)
    P->>C: career bytes
    loop 8 stages
        C->>S: 0x101 bytes
        S->>T: sponsor hash -> sponsor record
        S->>T: stage index -> 0x34A18 row (none for 6, 7)
    end
    C->>C: cash, stage, log, spawn, money flags
    C->>C: NFSU2_FN_SMS_READ_SAVE
    C->>T: pending race hash -> NFSU2_FN_FIND_RACE_BY_HASH
    C-->>P: done
    P->>P: options, controller settings
    Note over FE,T: later: NFSU2_FN_REBUILD_OFFERED rebuilds offered[64]
```

### Persisted versus rebuilt

| restored from the save | rebuilt or reset on load |
|---|---|
| per-stage win arrays, showcases, outruns, reputation, sponsor | `offered[64]` and the category counters - rebuilt by `NFSU2_FN_REBUILD_OFFERED`, with a fresh random refill |
| `currentStage`, cash, progression log | the marker-proximity state at `Career+0x8700` |
| spawn position (`NFSU2_O_CAREER_POS_VALID`, `_CARPOS`, `_CARANGLE`) | current race and shop pointers |
| money pickups collected (`NFSU2_MONEY_ID_COLLECTED`) | four pointer fields inside `Career+0x887C`, zeroed |
| pending race (as a hash) | the tables themselves - always from `GLOBALB.BUN` |

Because joins are by hash and index, a save survives a `GLOBALB.BUN` edit that
reorders or resizes tables. A pending-race hash that matches no race loads as
none. A mod that wants state to persist has to place it in a saved field: the
career save has no spare block, but `regularWins` of stage 7 is saved and is
never written by the game: wins are filed under a race's own `stageIndex`
(0..5 in the shipped table) and `currentStage` never exceeds 6.

`NFSU2_FN_INIT_ON_PROFILE_LOAD` does not clear `Career+0x8730`, `+0x8734` and
`+0x8738` (current race, shop, pending race); the save read sets the pending
race, but the other two keep values from the previous profile until used.

### How to verify

- Debugger: break on `0x00529230`; `ecx` is `NFSU2_CAREER`, and the first
  0xE8 bytes at the source pointer equal the first 0xE8 bytes of stage 0 in
  memory after the call (`NFSU2_CAREER + NFSU2_O_CAREER_STAGES`). The next 20
  bytes differ: sponsor hashes in the file, sponsor pointers in memory.
- Load the same profile twice and compare 64 dwords at `NFSU2_OFFERED` after
  each load: `currentStage` and the win arrays match, the offered set can
  differ.
- Profile file: the career block starts right after the car collection; the
  stage-0 record's first dword is the hash of the first regular race you won.
