# Verifying this reference

Nothing here asks to be trusted. This page covers what `verify.py` checks, the
habits that catch wrong reverse-engineering claims, and how to test a runtime
claim yourself with a debugger or a memory reader.

- [verify.py](#verifypy)
- [Static checks you can run](#static-checks-you-can-run)
- [Habits that catch wrong claims](#habits-that-catch-wrong-claims)
- [Testing a runtime claim](#testing-a-runtime-claim)
- [Reading a memory dump](#reading-a-memory-dump)
- [Reporting a correction](#reporting-a-correction)

---

## verify.py

```
python3 verify.py "C:/Games/NFSU2/SPEED2.EXE"
python3 verify.py SPEED2.EXE --game-dir "C:/Games/NFSU2" -q
python3 verify.py SPEED2.EXE --only code,hash --json > report.json
```

Standard-library Python, about 400 lines; read it before running it. It reads
`verify/expected.json`, which holds SHA-256 digests of short byte windows and
never the bytes themselves.

```mermaid
flowchart LR
  EXE["your SPEED2.EXE"] --> H{"SHA-256 = pinned?"}
  H -- yes --> C["run every check"]
  H -- no --> C3["run every check anyway<br/>exit 3: report what still holds"]
  C --> R{"any FAIL?"}
  R -- no --> E0["exit 0"]
  R -- yes --> E1["exit 1: open an issue"]
```

| kind | what it checks | what a PASS proves |
|---|---|---|
| `code` | 8..32 bytes at each `NFSU2_FN_*` / `NFSU2_SITE_*` address hash to the recorded digest; for a function, a WARN if the preceding bytes no longer end a function | the address holds the same instructions as the pinned build |
| `data` | 16 bytes at each read-only data address (vtables, tables) | the table or vtable is where the header says |
| `string` | the string at each `NFSU2_STR_*` | the string is at that address |
| `hash` | each string hash recomputed with `nfsu2_cshash` (`h = 0xFFFFFFFF; h = h*33 + c`) | the header's hash arithmetic, with no game file needed |
| `bun` | each `NFSU2_BINSEC_*` table found in `GLOBAL/GLOBALB.BUN`: size, stride, count, digest | your bundle is the shipped one |
| `header` | `nfsu2.h` beside `verify.py` defines each checked name with the checked value | your copy of the header is not stale |

**What it does not prove.** A PASS says the bytes match. It says nothing about
whether a name, a role or a field meaning is right. Those claims are tested
with the methods below and the "How to verify" step at the end of each topic in
the other documents.

Exit 3 means a different build. The report lists which entries still hold on
it, which is often most functions on a lightly patched exe.

**How to verify.** Flip one byte inside `NFSU2_FN_BARRIER_TEST`
(`0x005D2E60`) in a copy of the exe and run it again: the exit code is 3 (the
hash no longer matches) and that one `code` check FAILs.

---

## Static checks you can run

You need only `objdump` (binutils, reads `pei-i386`) and the exe. The image's
VAs are used directly.

```
objdump -d -M intel SPEED2.EXE > dis.txt                         # whole .text
objdump -d -M intel --start-address=0x005811C0 --stop-address=0x00581575 SPEED2.EXE
grep -c "call   0x57ef60" dis.txt                                 # direct callers: 36
grep "ds:0x865484" dis.txt                                        # every access to a global
```

The `grep` recipes are how the counts in these documents were produced. A
count that differs from the one stated here is worth reporting.

---

## Habits that catch wrong claims

Each habit exists because breaking it produces an answer that looks right.

### Count the callers, then read one call site

A function with one caller is a helper; one with hundreds is infrastructure.
What the caller does with the return value identifies a function better than
its body. `NFSU2_FN_GAME_LOOP` has one caller, `NFSU2_FN_MAIN`.

```
grep -c "call   0x4012b0" dis.txt     # 232
```

### Zero `call`s does not mean dead

Four mechanisms reach a function without a `call` to it:

```mermaid
flowchart LR
  F["function"] --- V["vtable slot<br/>(a dword in .rdata)"]
  F --- P["pushed or stored as an immediate<br/>(callbacks, thread starts, SEH)"]
  F --- T["tail jump (jmp)"]
  F --- S["stored into a scheduler slot<br/>(NFSU2_GF_PENDING)"]
```

Every `NFSU2_GFSTEP_*` has zero direct callers; they are reached through
`NFSU2_GF_PENDING`. Search for the address as an immediate (`grep 0x57ff10`)
and as a little-endian dword in `.rdata` before calling anything unused.

### Search both addressing forms

A global is reached absolutely (`ds:0x861f08`) or as a displacement from an
object pointer (`[reg+0x71c8]`). `NFSU2_OFFERED` has zero absolute references
in `.text`: every access is `NFSU2_CAREER` + 0x71C8.

```
grep -c "0x861f08" dis.txt            # 0
grep -c "+0x71c8\]" dis.txt           # the real accesses
```

### A name is evidence only on an exact address match

Names from other projects are sparse in places. "Nearest preceding symbol"
attributes a function to whatever named function sits before it, sometimes
hundreds of bytes earlier. Use a name only when its address equals the start.

Names that carry their author's doubt (`?`, `Maybe`, `Probably`) need their body
read before use. `0x004012B0` has been published under a name that says it updates a position; its 144
bytes are 25 `mov`, 8 `fld`, 8 `fstp`, 4 `fxch`, 2 `add` and a `ret`, with no
branch and no call: it copies a 4×4 matrix from its second argument to its
first. 232 call sites inherit the wrong name.

### Linear disassembly loses sync after a jump table

The compiler puts switch tables inside `.text`. `objdump` decodes them as
instructions, and the misalignment can run into the next function, hiding its
real start. `NFSU2_FN_RACE_CATEGORY` jumps through a table at `0x00500324`
(`jmp DWORD PTR [eax*4+0x500324]` at `0x00500301`); `objdump` prints those
dwords as `add` and `push` instructions. If a region reads as nonsense,
restart the disassembly at a known instruction boundary with
`--start-address`.

### Identify a function by its vtable slot, not by its neighbours

Two functions next to each other in `.text` need not belong to the same class.
A virtual method's identity is the vtable slot that points at it. `CLASSES.md`
lists the proven classes and their slots; check the slot (a dword in `.rdata`)
before naming a method after the class it sits near.

### One body can serve many callers

The linker folds identical functions. `NFSU2_FN_FE_DEBUG_PRINT` (`0x0050D510`,
`xor eax,eax; ret`) has 97 call sites and is also the target of 143 vtable
slots in `.rdata`. Patching it changes every one of them.

### A negative claim needs a test

"X never happens" and "nothing writes Y" are refuted by one counterexample. A
static search can miss a writer reached through a callback or a register.
Before relying on one, put a hardware write breakpoint on the address and play
through the case.

---

## Testing a runtime claim

The game has no ASLR, so every address here is the runtime address. Any
debugger (x32dbg, Visual Studio, gdb through Wine) or memory reader works.

| claim | do this | expect |
|---|---|---|
| the build is the pinned one | read 5 bytes at `NFSU2_SITE_PER_FRAME` (`0x005D2BBA`) | `A1 74 09 87 00` |
| gameflow state | read `NFSU2_GAMEFLOW_STATE` (`0x008654A4`) | 3 at the main menu, 6 in free roam |
| a same-name track switch goes through state 7 | hardware write breakpoint on `0x008654A4`, enter a city race from free roam | writes of 7, then 5, then 6; no 8 |
| free roam is `trackId % 1000 == 0` | breakpoint at `0x0057F3FD` on a load into free roam | `EAX` = 4000 before the `idiv`, `EDX` = 0 after |
| the gameflow slot is drained twice per frame | breakpoint at `0x0058122A` and `0x0058128C` while loading | the step address is in `ESI` |
| the world is not simulated while paused | breakpoint at `0x00581407`, open the pause menu | stops hitting |
| UI messages are delivered inside the FE tick | breakpoint on `NFSU2_FN_UI_PUMP` in a menu | return chain reaches `0x0058148E` |
| player cash | read `NFSU2_PLAYER_CASH` (`0x00861E74`) | the on-screen cash |
| a pool record is real | read `NFSU2_POOLS` + slot × 0x58 | `+0x00` points to the pool's name in `.rdata` |
| an allocation is live | read the byte at pointer − 0x14 + 0x09 | `0x22` (`NFSU2_ALLOC_GUARD`) |

**Watch, do not poll, when the question is "who writes this?"** A polling
reader sees the value change; a hardware write breakpoint stops on the writing
instruction.

**A per-frame sample cannot see a transient value.** States 2 and 8 are written
and left in the same frame. Break on the writer instead.

---

## Reading a memory dump

- **A dump holds writable pages.** `.rdata` is not in it: resolve string and
  name pointers against the exe.
- **Check what was loaded first.** Mods change memory. The streaming arena is
  58.6 MB stock and 117.2 MB with NFSU2Unlimiter; a doubled arena means the dump
  is not stock (see [MEMORY.md](MEMORY.md)).
- **Know the fill bytes.** `0xAA` is pool memory handed out but never written;
  `0xEE` is freed pool memory.
- **Do not trust a heap address across dumps.** Start at a static address and
  follow pointers.
- **Check the state before reading the world.** In the frontend the world,
  collision and streaming anchors read 0.

---

## Reporting a correction

Open an issue with the address, what the header says, what you observed, and
how (the command, or the breakpoint and the register values). Pull requests
are closed automatically because the header and tables are generated; see
`CONTRIBUTING.md`.
