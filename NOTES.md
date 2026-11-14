# Traps

Short list of things in `SPEED2.EXE` that read one way and work another. Each
ends with how to check it. Background is in the topic documents.

## Reading memory

**A table global is a pointer, and its count is a separate global.**
`NFSU2_CAREER_RACES` holds a heap address; the records are there, and the
count is `NFSU2_CAREER_RACE_COUNT`. Some counts sit before their pointer:
`NFSU2_SHOWCASE_RECORD_COUNT` (`0x00838408`) belongs to
`NFSU2_SHOWCASE_RECORDS` (`0x0083840C`).
*Check:* `[0x008383E0]` is a heap address; `[0x008383E4]` is 224.

**An address the code loads into `ecx` is the object.** `NFSU2_TRACK_STREAMER`
(`0x0088EB00`) is the streamer itself; dereferencing it reads its first field.
*Check:* `grep "mov    ecx,0x88eb00" dis.txt` finds the `this` loads.

**Some data is the streamed file's bytes.** The barrier logic array, the
descriptor table and the collision objects point into the buffer the bundle was
read into. A write lasts until that bundle or tile is read again.
*Check:* write a byte in a collision object, drive far enough for its tile to
unload, return: the byte is back.

**Zero absolute references is not "unused".** `NFSU2_OFFERED` is only reached
as `NFSU2_CAREER` + 0x71C8.
*Check:* `grep -c 0x861f08 dis.txt` is 0.

**Half of `.data` is not in the file.** Everything from `0x0081D000` is
zero-filled at load, including `NFSU2_CAREER` and `NFSU2_POOLS`.
*Check:* `objdump -h`: `.data` size `0xD35F8`, file size `0x35000`.

**Tile id is not tile slot, and the grid width is runtime data.**
`NFSU2_TILE_GRID_WIDTH` reads 10 in the exe and 20 once a world is loaded.
Hardcoding 10 lands on a different, real tile.
*Check:* read `0x00800DFC` in the frontend and in free roam.

**`0xAA` is not free memory.** The pool allocation path fills a new block with
`0xAA`; the free path fills with `0xEE`. `0xAA` is memory the game asked for and
never wrote.
*Check:* the fills are `rep stos` at `0x0043FE90` (alloc) and `0x0043FAFA` (free).

## Allocation

**Pool record `+0x04` is the free-list head, not the base.** It looks like a
base only while the pool is idle.
*Check:* `NFSU2_O_POOL_FREEHEAD`; follow it and the node's +0x0C is
`NFSU2_POOLBLK_GUARD`.

**Main Pool's size field grows.** `NFSU2_O_POOL_SIZE` on Main Pool is a budget
that rises as sub-pools are carved. Never compare it with a constant.
*Check:* read `NFSU2_POOL_MAIN` + 0x24 at the menu and in free roam.

**The Online pool's counters are never computed.** It reports 0 used and 0 free
while its free list holds the whole 215,040 bytes. If `NFSU2_O_POOL_NTOTALEVER`
is 0, the free figure is absent, not zero.
*Check:* read `NFSU2_POOL_ONLINE` + 0x20, + 0x28, + 0x30 offline.

**The pool allocator never returns NULL.** Exhaustion executes `int3` at
`0x0044052E`; in retail the process dies.
*Check:* disassemble `0x0044052E`.

**An unknown bundle chunk is a breakpoint.** If no handler claims a section
magic, the loader calls `NFSU2_FN_DEBUG_BREAK` (`int3; ret`) at
`NFSU2_SITE_UNKNOWN_CHUNK_LOAD`. A mod adding a new magic must register a
handler.
*Check:* `0x0043BD50` is `CC C3`.

**`minfree`, not `free`, says whether a block will fit.** A pool's free figure
moves; `NFSU2_O_POOL_MINFREE` is the low-water mark.

## Scheduling

**The gameflow slot is last-writer-wins and loaders clear it.** A step armed
during a load is lost, and arming over a pending game step deletes it.
*Check:* the four loader clears at `0x0057DC85`, `0x0057F2FC`, `0x0057FDAF`,
`0x0057FFFA`.

**A self-re-arming step runs twice per frame, not once.**
*Check:* drains at `0x00581202` and `0x00581269`; the first breaks on a re-arm,
the second runs it.

**Forcing `NFSU2_GFSTEP_LOAD_REGION` hangs.** It is a thunk that needs
`NFSU2_GAMEFLOW_LOADDESC` set up. Use `NFSU2_FN_GF_ARM_LOAD_REGION`.

**The ninth undrained RaceCoordinator message crashes.** The node pool has 8
nodes (`NFSU2_RC_POOL_NODES`) and both posts write through a NULL node when it
is empty.
*Check:* `0x00601033` jumps to `xor eax,eax`, then `0x00601052` stores through
`eax`.

**The loader name at `NFSU2_O_GF_LOADER_NAME` is stale** unless
`NFSU2_O_GF_LOADER_VALID` is 1. At rest it still names the last loader.

**States 2 and 8 are never seen by a once-per-frame sample.** Break on their
writers (`0x00581A2E`, `0x00580EF8`).

**A same-name track switch still frees the track layer.** It goes through state
7 (`NFSU2_SITE_SWITCH_UNLOAD`) before the name test. Only the region survives.

**`NFSU2_SITE_PER_FRAME` is not only in the game loop.** Its function is also
called at boot and during track unload, and offline the loop can wait in
`GetMessageA` (see ARCHITECTURE.md, the OS pump).

## Frontend

**Do not replace `NFSU2_FN_FE_DEBUG_PRINT` with a real logger.** It is
`xor eax,eax; ret`, shared by 97 call sites and 143 vtable slots, and
`NFSU2_FN_SEND_MSG_QUEUED` keeps `ecx` live across both calls to it
(`0x0051CE00`, `0x0051CE34`). A replacement must preserve `ecx` and `edx` and
return 0.
*Check:* disassemble `0x0051CDF0..0x0051CE50`: `push ecx` at `0x0051CE19` with
no reload after the call.

**`NFSU2_FN_SEND_MSG_QUEUED` takes three arguments.** The third lands in
`NFSU2_O_UIMSG_PAYLOAD`.
*Check:* `0x0051CE39` reads the third stack argument.

**A queued UI message is delivered in the same frame** if queued before the FE
tick; the queue prevents re-entrancy, it does not delay.

**32 screens is the hard limit.** The screen stack's nodes come from
`NFSU2_LEVEL_SORTER_POOL`, a 32-slot pool.
*Check:* the slot-pool creation at `0x0053734A` pushes 32.

**Game mode is one bit at a time; compare with `==`.** `NFSU2_GAME_MODE_BITS`.

## Career

**"Finished" is equality with 1.** `NFSU2_FN_LOG_FIND` ends `cmp dl,1; sete`,
and other small values occur in that byte.
*Check:* `0x00500BBC`.

**The progression log holds 384 entries** (`NFSU2_N_LOG_MAX`), not 512.

**The offered-races rebuild empties the list before it can bail.**
`NFSU2_FN_REBUILD_OFFERED` zeroes `NFSU2_OFFERED` first; an early-out leaves
nothing offered. See `CAREER.md`.

## Code reading

**A name is evidence only at its exact start address.** See
[VERIFY.md](VERIFY.md).

**A hedged name with many callers is the most dangerous kind.** `0x004012B0`
(232 call sites) is a 4×4 matrix copy, not a position update.
*Check:* its 144 bytes contain no branch and no call.

**A `call` grep misses callbacks, vtable slots, tail jumps and scheduler
stores.** The `NFSU2_GFSTEP_*` functions have zero callers.

**About a third of `.text` is library code.** Check the
`NFSU2_TEXT_LIB_*` ranges before reverse engineering a function. See
[MEMORY.md](MEMORY.md).

**The exe is a reconstructed process image.** Its relocation table is orphaned
in the fifth section, the import directory is rebuilt, and `.text` is
writable. Do not expect its headers to be self-consistent.

**Every displayed string is a hashed label.** `"CAR_NAME_SKYLINE"` →
`0x3D698353` → "Skyline". The hash is `NFSU2_FN_CSHASH`, the same function used
for barrier groups and bundle names.
*Check:* `nfsu2_cshash("CAR_NAME_SKYLINE")` in the header returns `0x3D698353`.

## Dumps

**A dump from a modded game is not the game.** NFSU2Unlimiter doubles the
streaming arena (58.6 MB → 117.2 MB) with no extra data in it.
*Check:* `[0x0079DC54]` is 60000 stock. See [MEMORY.md](MEMORY.md).

**A dump has no `.rdata`.** Only writable pages are captured; resolve string
pointers against the exe.
