# verify/

`expected.json` is what `../verify.py` checks your game files against. It is
**generated** with the header, from the pinned build, and holds only SHA-256
digests of short byte windows, string hashes with their source strings, and the
shapes of the `GLOBALB.BUN` tables. No game code or data is in it, so it cannot
reconstruct anything; it can only say whether your copy matches.

    python3 verify.py "C:/Games/NFSU2/SPEED2.EXE"
    python3 verify.py SPEED2.EXE --game-dir "C:/Games/NFSU2" -q
    python3 verify.py SPEED2.EXE --json > report.json

| exit | meaning |
|---|---|
| 0 | your exe is the pinned build and every check passed |
| 1 | it is the pinned build and a check failed - please open an issue with the output |
| 2 | usage error, or a file could not be read |
| 3 | it is a different build; the report lists which entries still hold on it |

Exit 3 is useful rather than a dead end: on a patched or regional build most
functions often survive unchanged, and the report names exactly which header
entries are still safe to use.

Every check, one sentence each:

- **code** - a window of 8 to 32 bytes at each `NFSU2_FN_*` / `NFSU2_SITE_*`
  address hashes to the recorded digest. For a function, a WARN (never a FAIL)
  if the bytes before it no longer look like the end of the previous function.
- **data** - 16 bytes at each read-only data address (vtables and tables in
  `.rdata`).
- **string** - the NUL-terminated string at each `NFSU2_STR_*` address.
- **hash** - each string hash with a known source is recomputed with the game's
  hash (`h0 = 0xFFFFFFFF; h = h*33 + c`).
- **bun** - each `NFSU2_BINSEC_*` table is found in `GLOBAL/GLOBALB.BUN`, and its
  size, record stride, record count and digest compared.
- **header** - `nfsu2.h` beside `verify.py` still defines every checked name with
  the value this file was generated from.

`verify.py` is about 400 lines of standard-library Python, written to be read:
audit it before you run it on anything.
