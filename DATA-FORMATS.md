# Data formats: GLOBALB and the career tables

How `GLOBAL/GLOBALB.BUN` and `GLOBAL/GlobalB.lzc` are laid out, how the game
loads one of them, where the career tables end up in memory, and what an edit
to them has to respect. The table rows themselves are described in
[CAREER.md](CAREER.md); the chunk dispatch for every other bundle is in
[WORLD-STREAMING.md](WORLD-STREAMING.md#1-bundles-and-chunks).

## 1. The chunk container

A bundle is a sequence of chunks, each an 8-byte header followed by its body:

```c
struct chunk { nfsu2_u32 id; nfsu2_u32 size; /* size bytes of body follow */ };
/* id & 0x80000000: the body is itself a sequence of chunks (a container)  */
/* id == 0:         padding; the loader skips it                           */
```

- Sizes are exact: the next chunk starts at `header + 8 + size`, with no
  implicit alignment. The top-level chunks of the shipped `GLOBALB.BUN` tile
  its 8,008,064 bytes exactly.
- Padding is an ordinary chunk with id 0. `NFSU2_FN_LOAD_BINSECTION`
  (0x00570D70) returns "handled" for id 0 before any lookup.
- A container's size covers everything nested inside it, so a body that grows
  or shrinks changes the size of every enclosing container up to the top
  level.

The career lives in one container, `NFSU2_BINSEC_CAREER_CONTAINER`
(`0x80034A10`). The shipped file carries it **twice**; only the first copy is
used (section 3).

```mermaid
flowchart TD
    F["GLOBALB (expanded)<br/>298 top-level chunks"] --> P["id 0: padding"]
    F --> O["other top-level chunks<br/>textures, fonts, front end, ..."]
    F --> C1["0x80034A10 #1  (71,344 bytes)<br/>bound by the game"]
    F --> C2["0x80034A10 #2  (25,616 bytes)<br/>claimed, ignored"]
    C1 --> T1["0x34A1D string pool"]
    C1 --> T2["0x34A11 races, 0x88"]
    C1 --> T3["0x34A12 shops, 0xA0"]
    C1 --> T4["0x34A14 / 0x34A15 parts"]
    C1 --> T5["0x34A16 showcase records, 0x40"]
    C1 --> T6["0x34A17 messages"]
    C1 --> T7["0x34A19 sponsors, 0x10"]
    C1 --> T8["0x34A18 stage settings, 0x50"]
    C1 --> T9["0x34A1A, 0x34A1B showcase offers 0x18,<br/>0x34A1C part unlocks 0x28, 0x34A1E, 0x34A1F"]
```

The children are shown in file order. Note that `0x34A19` comes before
`0x34A18`; section 3 explains why that order matters.

| id | define | stride | rows (first copy) |
|---|---|---|---|
| `0x34A11` | `NFSU2_BINSEC_CAREER_RACES` | `0x88` | 224 |
| `0x34A12` | `NFSU2_BINSEC_CAREER_SHOPS` | `0xA0` | 24 |
| `0x34A16` | `NFSU2_BINSEC_SHOWCASE_RECORDS` | `0x40` | 30 |
| `0x34A18` | `NFSU2_BINSEC_STAGE_SETTINGS` | `0x50` | 6 |
| `0x34A19` | `NFSU2_BINSEC_SPONSORS` | `0x10` | 20 |
| `0x34A1B` | `NFSU2_BINSEC_SHOWCASE_OFFERS` | `0x18` | 28 |
| `0x34A1C` | `NFSU2_BINSEC_UPGRADE_UNLOCK` | `0x28` | 86 |
| `0x34A1D` | `NFSU2_BINSEC_STRING_POOL` | 1 | 10,492 bytes |

### How to verify

- `python3 verify.py SPEED2.EXE --only bun` walks your `GLOBALB.BUN` and checks
  size, stride, row count and digest of each table above, plus the part and car
  unlock tables.
- Hex editor, stock `GLOBALB.BUN`: at file offset `0x751480` read
  `10 4A 03 80` (id `0x80034A10`) and size `B0 16 01 00` (71,344). The races
  header is at `0x753D8C`: `11 4A 03 00`, size `00 77 00 00` (30,464 =
  224 x 0x88). The second container starts at `0x762B80`.

## 2. `.lzc` and `.BUN`

`GlobalB.lzc` is the same bundle compressed as a whole. The stock file is JDLZ
(`NFSU2_MAGIC_JDLZ`):

```mermaid
classDiagram
    class jdlz_header {
      +0x00 char[4] "JDLZ"
      +0x04 u8 version  "must be 2"
      +0x05 u8 0x10
      +0x06 u16 0
      +0x08 u32 expanded size
      +0x0C u32 compressed size  "whole file, header included"
      +0x10 u8 flags A
      +0x11 u8 flags B
      +0x12 token stream
    }
```

`NFSU2_O_JDLZ_VERSION` is a byte compared to 2, `NFSU2_O_JDLZ_USIZE` the size
to allocate, `NFSU2_O_JDLZ_CSIZE` the length of the whole file including this
header, and the token stream starts at `NFSU2_O_JDLZ_STREAM`. The stock
`GlobalB.lzc` (5,145,778 bytes) expands byte-for-byte to the shipped
`GLOBALB.BUN` (8,008,064 bytes): the `.BUN` is the uncompressed twin.

**The game opens exactly one of the two, and it is the `.lzc`.**
`NFSU2_FN_LOAD_GLOBALB` (0x0057FB40) creates the read slot with
`NFSU2_FN_CREATE_RESSLOT`, passing the `.lzc` name through the operand at
`NFSU2_SITE_GLOBALB_LZC_IMM` (string `NFSU2_STR_GLOBALB_LZC`) and flags 9. The
read is queued under that name. Only afterwards does it copy the `.BUN` name
(operand at `NFSU2_SITE_GLOBALB_BUN_IMM`, string `NFSU2_STR_GLOBALB_BUN`, at
most `NFSU2_N_GLOBALB_PATH_MAX` bytes) into the slot's name field
`NFSU2_O_RESSLOT_NAME`. The `.BUN` is not a fallback: if the `.lzc` name does
not resolve, the game does not open the `.BUN`. It runs on and fails later, at
the first texture fetch.

Decompression depends on the bytes, not on the extension. When a read
completes, `NFSU2_FN_RESSLOT_FINISH` (0x00577DE0) tests the slot flag
`NFSU2_RESSLOT_DECOMPRESS` (set in GLOBALB's 9), then `NFSU2_FN_IS_COMPRESSED`
on the first eight bytes:

| tag | version byte | codec |
|---|---|---|
| `JDLZ` (`NFSU2_MAGIC_JDLZ`) | 2 | `NFSU2_FN_JDLZ_DECOMPRESS` |
| `HUFF` (`NFSU2_MAGIC_HUFF`) | 1 | `NFSU2_FN_HUFF_DECOMPRESS` |
| `RAWW` (`NFSU2_MAGIC_RAWW`), `COMP` (`NFSU2_MAGIC_COMP`) | 1 | via `NFSU2_FN_DECOMPRESS` |

A tagged buffer is expanded into a new allocation of the declared size and the
packed copy is freed. Anything else is walked as it is. **An uncompressed
bundle saved under the `.lzc` name therefore loads too**, and a tool reading
the file has to check the first four bytes the same way: fed the raw stock
`.lzc`, a chunk walker sees one bogus chunk with id `0x5A4C444A`.

### How to verify

- Hex editor, stock `GlobalB.lzc`: bytes 0..7 are `4A 44 4C 5A 02 10 00 00`.
  The u32 at `+0x08` equals the size of your `GLOBALB.BUN` (`80 31 7A 00`),
  and the u32 at `+0x0C` the size of the `.lzc` itself.
- Debugger: break on `kernel32!CreateFileA` from launch. The first GLOBALB
  name it receives is `GLOBAL\GLOBALB.LZC`; the `.BUN` name never arrives.
- Debugger: break at `0x00577E12`, the call to `NFSU2_FN_IS_COMPRESSED` inside
  `NFSU2_FN_RESSLOT_FINISH`. ESI is the slot and EDI the read buffer. For
  GLOBALB, `ESI + NFSU2_O_RESSLOT_NAME` already reads `GLOBAL\GLOBALB.BUN`
  (the name copied in after the read was queued), and `[EDI]` is `0x5A4C444A`
  on a stock install.

## 3. How the game imports the career tables

GLOBALB is read once per process, during start-up, before the front end:

```mermaid
sequenceDiagram
    participant M as NFSU2_FN_MAIN
    participant G as NFSU2_FN_LOAD_GLOBALB
    participant R as read slot
    participant F as NFSU2_FN_RESSLOT_FINISH
    participant W as NFSU2_FN_WALK_CHUNKS
    participant L as NFSU2_FN_LOAD_BINSECTION
    participant C as NFSU2_FN_LOAD_BIN_34A10
    M->>G: via NFSU2_FN_SETUP_POOLS (one call site)
    G->>R: NFSU2_FN_CREATE_RESSLOT(".lzc name", flags 9), queue the read
    G->>R: copy ".BUN name" into the slot
    G->>R: pump NFSU2_FN_SERVICE_ONESHOT until no read is pending
    R->>F: read complete
    F->>F: codec tag? expand, free the packed buffer
    F->>W: via NFSU2_FN_LOAD_CHUNK_BUFFER
    loop every top-level chunk
        W->>L: chunk
        alt hash buckets or static table claim it
            L->>C: 0x80034A10 (NFSU2_BINSECTION_LOAD_TABLE + 0x70)
            C->>C: first time only: set NFSU2_CAREER_TABLES_BOUND,<br/>store pointer + count per child
            C-->>L: handled (also for the second copy)
        else nobody claims it
            L-->>W: 0
            W->>W: NFSU2_FN_DEBUG_BREAK: int3
        end
    end
```

The dispatch (`NFSU2_BINSECTION_BUCKETS`, 25 registered handlers, then the
36-entry `NFSU2_BINSECTION_LOAD_TABLE`) is described in WORLD-STREAMING.md. An
unclaimed **top-level** id reaches `int3` at `NFSU2_SITE_UNKNOWN_CHUNK_LOAD`
(0x00577AD3): a debugger stops there and a retail run crashes. **Inside** the
career container the dispatch is a `switch` on the child id with no default,
so an unknown child is skipped silently.

What `NFSU2_FN_LOAD_BIN_34A10` (0x00512C00) does with the container:

- **It binds once.** It tests and sets `NFSU2_CAREER_TABLES_BOUND`
  (0x008641F4), and nothing else in the program touches that flag. The second
  `0x80034A10` is claimed and ignored, and no later load, profile load or new
  career re-parses the tables. Edits to the tables in memory last until the
  process exits.
- **It copies nothing.** Each table's static is set to the chunk body inside
  the loaded bundle buffer, and each count is `size / stride` (integer
  division; a partial row is dropped). The buffer stays resident.
- **It rewrites one table in place.** `NFSU2_FN_STORE_STAGE_SETTINGS`
  (0x00512A70) replaces each stage row's five `sponsors[]` hashes (`+0x08`)
  with pointers, looked up by `NFSU2_FN_FIND_SPONSOR_BY_HASH` in the sponsor
  table. That table has to be bound first, which is why `0x34A19` precedes
  `0x34A18` in the file. In memory those five dwords are pointers, not the
  hashes the file holds.

```mermaid
flowchart LR
    subgraph statics["statics in .data"]
      R["NFSU2_CAREER_RACES / _COUNT"]
      S["NFSU2_CAREER_SHOPS / _COUNT"]
      SR["NFSU2_SHOWCASE_RECORDS / _COUNT"]
      ST["NFSU2_STAGE_SETTINGS_TABLE / _COUNT"]
      SP["NFSU2_SPONSORS / _COUNT"]
      SO["NFSU2_SHOWCASE_OFFERS / _COUNT"]
      U["NFSU2_UPGRADE_UNLOCKS / _COUNT"]
      PL["NFSU2_STRING_POOL / _SIZE"]
    end
    subgraph buf["GLOBALB buffer, first 0x80034A10"]
      b11["0x34A11 body"]
      b12["0x34A12 body"]
      b16["0x34A16 body"]
      b18["0x34A18 body<br/>sponsors[] now pointers"]
      b19["0x34A19 body"]
      b1B["0x34A1B body"]
      b1C["0x34A1C body"]
      b1D["0x34A1D body"]
    end
    R --> b11
    S --> b12
    SR --> b16
    ST --> b18
    SP --> b19
    SO --> b1B
    U --> b1C
    PL --> b1D
    b18 -. "sponsors[5]" .-> b19
```

The career object (`NFSU2_CAREER`) reads these tables but owns none of them.
What it rebuilds is its own state: the offered list
(`NFSU2_FN_REBUILD_OFFERED`, through `NFSU2_FN_CAREER_REFRESH`) and the
per-stage settings pointers `NFSU2_STAGE_SETTINGS`, which point at rows of the
`0x34A18` table. Those run on profile load and on career events; they read the
bound tables and never the file.

### How to verify

- Debugger: break at `0x00512C11`, the flag test in `NFSU2_FN_LOAD_BIN_34A10`.
  The function sits in the static table and is offered every chunk the hash
  buckets do not claim, but only a `0x80034A10` gets past its id test to this
  instruction. It is hit twice during boot: `[NFSU2_CAREER_TABLES_BOUND]` is 0
  the first time and 1 the second, and `[NFSU2_CAREER_RACE_COUNT]` stays 224.
- Debugger, at the front end: the 8 bytes before `[NFSU2_CAREER_RACES]` are the
  chunk header `11 4A 03 00 00 77 00 00`. The pointer is the body inside the
  loaded bundle, not a copy.
- Debugger: pick a stage-settings row whose `+0x01` (sponsor count) is
  non-zero and read its dword at `+0x08`. It lies inside the sponsor table,
  `[NFSU2_SPONSORS]` to `+[NFSU2_SPONSOR_COUNT]*0x10`, while the same field in
  the file is a hash.
- Debugger: keep the breakpoint at `0x00512C11`, load a profile, start a new
  career: no further hits.

## 4. Modifying the data safely

**Overwrite in place.** Every row is fixed-stride and every table is located
by its chunk id, so changing a field's value is a byte write at
`body + row * stride + field`. Nothing else in the bundle refers to that byte.
Tables refer to each other by **hash**, not by index or offset: a race's id is
`race+0x08`, its marker is `race+0x28`, a sponsor is named by hash in the
stage settings. The hash is `NFSU2_FN_CSHASH` (0x0043DB50):

```c
nfsu2_u32 h = 0xFFFFFFFF;
for (; *s; s++) h = h * 33 + (unsigned char)*s;
```

applied to the upper-case identifier. A new reference is a new hash, so the
target row has to exist under that name.

**Strings** in the race record are `u16` offsets into the string pool
`0x34A1D`, which caps the pool at 65,535 bytes. Pointing a field at another
existing string is an in-place edit; adding a string means growing the pool.

**Changing a table's length** (adding rows, growing the pool) is supported by
the loader, because counts are derived from sizes. It costs more than an
overwrite:

- update the table's own `size` and the enclosing `0x80034A10` size, and keep
  the size a whole multiple of the stride;
- everything after it in the file moves. The career statics are pointers into
  the buffer, so they follow; whether every other section of GLOBALB tolerates
  being moved has not been checked here. An in-place edit avoids the question;
- the consumers have fixed capacities that the file does not show: 64 offered
  races (`NFSU2_N_OFFERED`), `NFSU2_N_LOG_MAX` progression-log entries, and a
  32-entry candidate buffer per group in the offered-list rebuild (see
  CAREER.md).

**Keep the first container first.** Only the first `0x80034A10` is read.
Editing the second copy changes nothing, and a tool that picks the larger copy
gets the right one for the shipped file only because the first is also the
larger. Keep `0x34A19` before `0x34A18`.

**Edit a copy, not the original.** The bundle name is a 4-byte operand read
once during start-up, so it can point at a renamed copy:

1. copy `GlobalB.lzc` (or its expanded form; both load) to a new name in
   `GLOBAL\`, no longer than `NFSU2_N_GLOBALB_PATH_MAX` bytes with the NUL;
2. edit the copy;
3. before `NFSU2_FN_MAIN` reaches `NFSU2_FN_SETUP_POOLS`, point the operand at
   `NFSU2_SITE_GLOBALB_LZC_IMM` at a string holding the new name. Point the one
   at `NFSU2_SITE_GLOBALB_BUN_IMM` at the matching `.BUN` name as well, so the
   slot's recorded name agrees with the file it read.

The installed files stay untouched, and restoring the original is a matter of
not patching the operand. The `nfsu2-apclient` mod loads an edited copy this
way, which is where the redirect and in-place edits are exercised in a running
game.

### How to verify

- Hex editor and debugger: overwrite one race's `stageIndex` byte
  (`race+0x37`) in a copy and redirect the operand to it. `kernel32!CreateFileA`
  receives the new name, and `[NFSU2_CAREER_RACES] + index*0x88 + 0x37` holds
  the edited byte. A race moved to the stage you are on becomes a candidate
  for the map (CAREER.md section 3).
- `python3 verify.py SPEED2.EXE --bun path/to/copy`: an in-place edit keeps
  every size, stride and count check passing and fails only the digest of the
  table you changed.
