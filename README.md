# nfsu2-reference

**Need for Speed: Underground 2, reverse engineered.** Structures, addresses,
data formats and how the game uses them: a freestanding C header, a
machine-readable symbol table, a verifier for your own copy of the game, and
documentation. Written for modders who want to check a claim rather than take
it on trust: every topic ends with how to verify it.

## The pinned build

Every address is a virtual address in one binary:

    SPEED2.EXE   retail   4,800,512 bytes
    SHA-256      f9dd86c054878ce6276beb07c1fd61874f7a1e4bf1f241b084c65b73e24168a7

Check your copy first:

    python3 verify.py "path/to/SPEED2.EXE"

Exit 0: the pinned build, every check passed. Exit 3: a different build; the
report lists which entries still hold on it. See [VERIFY.md](VERIFY.md).

<!-- BEGIN GENERATED -->
| | |
|---|---|
| pinned `SPEED2.EXE` SHA-256 | `f9dd86c054878ce6276beb07c1fd61874f7a1e4bf1f241b084c65b73e24168a7` |
| `nfsu2.h` SHA-256 | `7fcbc42b13874c0ca3c103438de3cf545dc0fe00d465702765c4671fcb3db4ec` |
| `symbols.tsv` blob | `699e7f169bbe93374e7774ceebfb0c02a5a1156b` |
| entries | 1810 defines, 105 structs - 316 used, 177 observed, 1422 static |
<!-- END GENERATED -->

## Files

| file | what it is |
|---|---|
| [`nfsu2.h`](nfsu2.h) | structures, offsets and addresses; freestanding C |
| [`symbols.tsv`](symbols.tsv) | every define, struct and field: name, value, kind, tag |
| [`verify.py`](verify.py) | checks your `SPEED2.EXE` and `GLOBALB.BUN` against the header |
| [`selftest.c`](selftest.c) | every struct size and field offset as a compile-time check |
| [VERIFY.md](VERIFY.md) | what `verify.py` proves, and how to test any other claim |
| [ARCHITECTURE.md](ARCHITECTURE.md) | boot, the frame, the gameflow scheduler, queues, hooking without a frame hook |
| [MEMORY.md](MEMORY.md) | address space, library code, allocators, static objects, other mods |
| [NOTES.md](NOTES.md) | traps, each with a check |
| [CAREER.md](CAREER.md) | races, stages, shops, availability |
| [DATA-FORMATS.md](DATA-FORMATS.md) | GLOBALB.BUN / .LZC, JDLZ, the career tables and how the game loads them |
| [SAVE.md](SAVE.md) | the career save |
| [BARRIERS.md](BARRIERS.md) | routing, visual and collision barriers |
| [WORLD-STREAMING.md](WORLD-STREAMING.md) | bundles, tiles and the streamer |
| [PERFORMANCE.md](PERFORMANCE.md) | car performance and the dyno |
| [FRONTEND.md](FRONTEND.md) | screens, widgets and UI messages |
| [REPLAY.md](REPLAY.md) | replays, timing and the world clock |
| [AUDIO-ONLINE.md](AUDIO-ONLINE.md) | audio, music, online and LAN |
| [ADDRESSES.md](ADDRESSES.md) | every address as a flat lookup table (generated) |
| [CLASSES.md](CLASSES.md) | C++ vtables: class, slots, key methods (generated) |

## Tags

Every entry in the header carries one tag.

| tag | means |
|---|---|
| `[used]` | read, written, called or hooked by working mod code |
| `[observed]` | seen in a running game or a memory capture of one |
| `[static]` | read from the code only; not exercised in game |

## Using the header

```c
#include "nfsu2.h"

/* Absolute addresses in the pinned image: check the exe first. */
nfsu2_u32 n = *(nfsu2_u32 *)NFSU2_CAREER_RACE_COUNT;
nfsu2_career_race *races = *(nfsu2_career_race **)NFSU2_CAREER_RACES;
```

- C99, freestanding, no `#include`. Works in a 32-bit mod DLL and in a 64-bit
  tool that parses a dump.
- In-game pointers are `nfsu2_ptr` (a 32-bit integer), so a struct has the same
  layout on any host. In a 32-bit mod, cast it to a pointer.
- The image loads at its preferred base `0x00400000` and has no ASLR: an
  address in the header is the runtime address. No rebasing.
- Do work on the game thread. The game does not lock its own data. See
  [ARCHITECTURE.md](ARCHITECTURE.md#hooking-without-a-frame-hook) for places
  the game will call your code without a code patch.

## Licence

MIT: build anything on this, including closed-source tools and mods.

## Corrections

Open an issue with the address, what the header says, and what you observed.
Pull requests are closed automatically because the header and tables are
generated; see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Acknowledgements

The analysis here is our own, of the pinned binary and its data files. These
projects were read and cross-checked against it. What came from them is
facts - names, addresses, formats - each re-checked on this build; no code or
text was copied from any of them. That use needs no permission; the credit
is given because the help was real.

- **nfsu2-re** by yugecin - <https://github.com/yugecin/nfsu2-re>. An
  independent reverse engineering of this same build. Many of the function,
  global and class names used here are theirs, adopted only where the
  address matches exactly.
- **NFSU2Unlimiter** by nlgxzef -
  <https://github.com/nlgxzef/NFSU2Unlimiter>,
  **WidescreenFix** by ThirteenAG -
  <https://github.com/ThirteenAG/WidescreenFixesPack>, and
  **NFSU2 ExtraOptions** by the ExOpts Team -
  <https://github.com/ExOptsTeam/NFSU2ExOpts>. Read to document what each
  one patches ([MEMORY.md](MEMORY.md#running-alongside-other-mods)), and as a
  cross-check on names.
- For [AUDIO-ONLINE.md](AUDIO-ONLINE.md): **vgmstream** -
  <https://github.com/vgmstream/vgmstream> (the `.mpf`/`.mus` format);
  **OpenUG2** by whoismept - <https://github.com/whoismept/OpenUG2> (the
  `.gin` format); **NFSU2CarSoundTuner** by nlgxzef -
  <https://github.com/nlgxzef/NFSU2CarSoundTuner> (the engine-sound tables);
  **NFSLAN** by xan1242 - <https://github.com/xan1242/NFSLAN> (`server.dll`);
  **NFS-Online-Server** by moio9 -
  <https://github.com/moio9/NFS-Online-Server> (the online login).
- **Ghidra** (<https://ghidra-sre.org>), for decompilation alongside our own
  disassembly.

`[used]` means exercised by working mod code: that mod is
[nfsu2-apclient](https://github.com/rdpeake/nfsu2-apclient), which this
reference was tested with. The reference documents the game, not the mod.

Need for Speed and Need for Speed: Underground 2 are trademarks of Electronic
Arts Inc. This is unofficial documentation of a binary, not affiliated with or
endorsed by EA; it contains no EA code and no EA assets.
