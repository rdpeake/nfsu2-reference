# Memory

Where things are in a running `SPEED2.EXE`: the image layout, which code is not
the game's, how the game allocates, the big static objects, and what the common
third-party mods change. Image base `0x00400000`, no ASLR, so an image address
is the same in the file, in memory and in a dump. Heap addresses change between
runs; start every lookup from a static address.

- [Address space](#address-space)
- [Code that is not the game's](#code-that-is-not-the-games)
- [Allocators](#allocators)
- [Static objects](#static-objects)
- [Struct catalogue](#struct-catalogue)
- [Finding things in a running game](#finding-things-in-a-running-game)
- [Running alongside other mods](#running-alongside-other-mods)

---

## Address space

![SPEED2.EXE address space to scale](docs/img/address-space.svg)

| section | range | notes |
|---|---|---|
| `.text` | `0x00401000..0x00782AF1` | marked writable in this image |
| `.rdata` | `0x00783000..0x007E71DB` | vtables, strings, the IAT at its start |
| `.data` | `0x007E8000..0x008BB5F8` | only `0x35000` bytes are in the file; `0x0081D000` onward is zero-filled at load |
| `.rsrc` | `0x008BC000..0x008F454E` | |
| (eight spaces) | `0x008F5000..0x0092FC16` | `NFSU2_SECTION_ORPHAN_RELOC`: mapped read/write (`0xC2000040`); holds a relocation table no code uses up to `0x00923B09`, zeros after |
| (no name) | `0x00930000..0x00932000` | the rebuilt import directory |

Most of the game's static state is in the zero-filled part of `.data`:
`NFSU2_CAREER`, `NFSU2_POOLS`, the gameflow block, the world anchors. A file
viewer shows nothing there; read it in a running process or a full dump.

The image is a reconstructed process dump, not a linker output: the relocation
directory entry is zeroed (the table is orphaned in the fifth section), imports
are rebuilt, and `.text` is writable. For `.text`, `.rdata` and `.data` the
file offset equals the RVA.

**How to verify.** `objdump -h SPEED2.EXE` lists the six sections with these
VMAs. `python3 verify.py SPEED2.EXE` confirms you have the pinned build.

---

## Code that is not the game's

32.0% of `.text` (1,178,257 of 3,676,913 bytes) is statically linked library
code in 17 ranges, all above `0x0063BD30`. Each range is a `[begin, end)` pair
in the header (`NFSU2_TEXT_LIB_<NAME>_BEGIN` / `_END`), confirmed by a string or
byte signature in the exe. Before reverse engineering a function, check it is
not in one of these.

| range | what |
|---|---|
| `NFSU2_TEXT_LIB_D3DX9_*` | Direct3D extensions, including the shader compiler (629 KB) |
| `NFSU2_TEXT_LIB_DINPUT_DATA_*` | DirectInput data formats (data, not code) |
| `NFSU2_TEXT_LIB_EAGL_*`, `_REALGRAPH_*`, `_REALCORE_*` | EA graphics library, RealGraph, RealCore file system |
| `NFSU2_TEXT_LIB_VP6_*` | On2 VP6 video decoder |
| `NFSU2_TEXT_LIB_EA_SND_*`, `_EA_SPCH_*`, `_PATHFINDER_*` | EA audio engine, speech, interactive music |
| `NFSU2_TEXT_LIB_GMUTIL_*` | EA GmUtil online SDK (sub-ranges `_NET_`, `_RC4_`, `_HTTP_`) |
| `NFSU2_TEXT_LIB_MD5_*`, `_SHA1_*`, `_ZLIB_*` | MD5, SHA-1, zlib 1.1.4 inflate |
| `NFSU2_TEXT_LIB_CRT_*`, `_EH_FUNCLETS_*` | MSVC C runtime; compiler exception-handling funclets |
| `NFSU2_TEXT_LIB_WS2_THUNKS_*`, `_IMP_THUNKS_*` | import thunks |

Two more stretches are library by call and vtable census only and are not
listed: `0x006E2350..0x006F4F00` and `0x00715ED9..0x0071FE8A`. Code above
`0x0077A700` is the game again: static initialisers and their destructors.

**How to verify.** Each `_BEGIN` row's comment in `nfsu2.h` names its anchor,
for example `"D3DX_VERSION"` referenced from `0x006467E5`, or zlib's
`"inflate 1.1.4 Copyright"` string at `0x007DD418`. `strings -t x SPEED2.EXE`
finds the strings; subtract the section's file offset to get the VA.

---

## Allocators

```mermaid
flowchart TD
  NEW["operator new NFSU2_FN_CRT_MALLOC<br/>1,595 call sites"] --> CRT["CRT heap"]
  DEL["NFSU2_FN_CRT_FREE<br/>1,214 sites"] --> CRT
  NP["NFSU2_FN_NEW_DROPS_POOL_ID<br/>7 sites, ignores its pool id"] --> CRT
  SCR["frame scratch buffers<br/>NFSU2_FN_FRAME_SCRATCH_INIT"] --> CRT
  PA["NFSU2_FN_POOL_ALLOC (size, flags)<br/>199 sites"] --> PT["NFSU2_FN_POOL_ALLOC_TAGGED"]
  PT -- "flags & 7 selects the pool" --> SEL{"NFSU2_POOL_SELECTOR_TABLE<br/>[flags & 7] set?"}
  SEL -- yes --> OV["forwarded to the selector's function"]
  SEL -- no --> POOLS["pool record in NFSU2_POOLS"]
  POOLS --> MAIN["Main Pool, slot 0<br/>chunks come from CRT malloc"]
  MAIN --> SUB["sub-pools carved from Main Pool:<br/>FEng 2, Online 3, Cars 4, Language 5, Audio 6"]
  MAIN --> AR["streaming arena<br/>Main Pool's largest block"]
  SP["NFSU2_FN_CREATE_SLOTPOOL<br/>84 sites, fixed-size items"] --> PA
```

**Objects come from the CRT heap.** `NFSU2_FN_CRT_MALLOC` (`0x00575620`) is a
`jmp` to `malloc` and is the image's operator new; `NFSU2_FN_CRT_FREE` is
`free`. Heap objects with vtables come from here: of the image's
vtable-bearing constructions, only 46 use the pool allocator, all of them audio.

**Bulk data comes from the pools.** `NFSU2_FN_POOL_ALLOC_TAGGED (size, name,
tag, flags)` takes the pool slot from `flags & 7` (`0x004403BE`). If
`NFSU2_POOL_SELECTOR_TABLE[slot]` is non-zero the request is forwarded to that
object's function at `+0x0C` and no pool header is written; otherwise the pool
record is used. Main Pool is created by the first allocation (`0x004403E2`),
not by a call of its own. Every block carries a 0x14-byte `nfsu2_alloc_hdr`
just before the returned pointer, with guard `NFSU2_ALLOC_GUARD` at +0x09, and
sits on its pool's live list (`NFSU2_O_POOL_LIVEHEAD`). There is no per-block
name: all 199 calls through `NFSU2_FN_POOL_ALLOC` pass NULL.

**The pool allocator never returns NULL.** Out of memory is `int3` at
`0x0044052E`. In retail that is an unhandled breakpoint: the process dies.

**Each sub-pool is made the same way:** `NFSU2_FN_POOL_ALLOC(size, 0)` from Main
Pool, then `NFSU2_FN_CREATE_POOL(slot, block, size, name)`.
`NFSU2_FN_CREATE_ONLINE_POOL` is the shortest example.

| pool | record | size | notes |
|---|---|---|---|
| Main Pool | `NFSU2_POOL_MAIN` | grows | `NFSU2_O_POOL_SIZE` is a running budget, not a capacity |
| FEngMemoryPool | `NFSU2_POOL_FENG` | 400,000 (`NFSU2_FENGPOOL_SIZE`) | effectively unused: no allocation selects slot 2 |
| Online | `NFSU2_POOL_ONLINE` | 215,040 | its used/free counters are never computed |
| Cars | `NFSU2_POOL_CARS` | `NFSU2_CARS_BUDGET_KB[tier]` × 1024 | 11,264,000 at tier 0 |
| LanguageMemoryPool | `NFSU2_POOL_LANGUAGE` | 437,184 | |
| Audio Memory Pool | `NFSU2_POOL_AUDIO` | 4 MB, or 16 KB if `NFSU2_AUDIO_ENABLED` is 0 | |

**The streaming arena** is `NFSU2_ARENA_SIZE_KB[tier]` × 1024 bytes (61,440,000
at tier 0), taken from Main Pool by the track streamer on every region load.
The tier and both budgets are read at each region load (`0x0057A615`,
`0x0057A61C`): tier 1 when `[0x0089E7C0]` is 2, tier 2 for the track named
`L4RG`, otherwise 0. `NFSU2_RCMP_ARENA_PTR` holds the arena's start.

**Slot pools** are fixed arrays of fixed-size items, each with a 0x30-byte
header that names itself (`NFSU2_SLOTPOOL_MAGIC` at +0x14, name at
`NFSU2_O_SLOTPOOL_NAME`). Capacities are immediates at the 84 call sites of
`NFSU2_FN_CREATE_SLOTPOOL`. Some limits a mod can reach:

| slot pool | items | created at |
|---|---:|---|
| `CarLoadedRideInfoSlotPool`, `CarCollisionBodySlotPool` | 22 | `0x0061C74F`, `0x005A023F` |
| `LevelSorterSlotPool` (open screens) | 32 | `0x0053734A` |
| `CollisionSlotPool` / `ContactSlotPool` | 32 / 48 | `0x00592B0E`, `0x00593DBB` |
| `EventSlotPool` | 60 | `0x005D7AFB` |
| `QueuedFileSlotPool` / `ResourceFileSlotPool` | 100 / 80 | `0x005736DB`, `0x00570F8E` |
| `TexturePackSlotPool` | 128 | `0x0048B1FE` |
| `eModelSlotPool` | 5000 | `0x00488EFE` |
| `RCQueuedMessageSlotPool` | 8 (`NFSU2_RC_POOL_NODES`) | `0x006010C0` |

**How to verify.** In a running game, read each record in `NFSU2_POOLS`
(stride `NFSU2_POOL_STRIDE`): `+0x00` points to the pool's name in `.rdata`,
for example `"Main Pool"` at `0x00786EF4`. For a sub-pool, `+0x28` used plus
`+0x30` free equals `+0x24`. Walk a pool's live list from
`NFSU2_O_POOL_LIVEHEAD`: each node's byte at +0x09 is `0x22`. For a slot pool,
the item size and count are the first two values pushed before the call at the
listed site (`objdump -d --start-address=<site-0x20>`).

---

## Static objects

```mermaid
flowchart LR
  subgraph bss[".data, zero-filled part"]
    P["NFSU2_POOLS 0x00828218"]
    UI["NFSU2_UI_DATA 0x008384C4 (ptr)"]
    GT["NFSU2_CAREER_RACES ... 0x008383E0<br/>GLOBALB table pointers"]
    PR["NFSU2_PROFILE_DATA 0x0083A9D0"]
    CC["NFSU2_CAR_COLLECTION 0x0083AD90"]
    C["NFSU2_CAREER 0x0085AD40"]
    GF["NFSU2_GF_BLOCK 0x00865480"]
    TI["NFSU2_TRACK_INFO 0x00883DAC (ptr)"]
    TS["NFSU2_TRACK_STREAMER 0x0088EB00"]
    PD["NFSU2_PATHS_DATA 0x0088F298"]
    CM["NFSU2_COLL_MANAGER 0x0088F768"]
    W["NFSU2_WORLD 0x00890080 (ptr)"]
    RC["NFSU2_RACECOORD 0x008900D8 (ptr)"]
    WC["NFSU2_WORLD_CAR_INSTANCES 0x00890160"]
    RP["NFSU2_RACE_PARAMETERS 0x0089E7A0"]
  end
  subgraph heap["heap"]
    GB["GLOBALB bundle: race, shop,<br/>sponsor and car tables"]
    WO["World, cars, movers"]
    RCO["RaceCoordinator"]
    UIO["frontend singleton"]
  end
  GT --> GB
  W --> WO
  RC --> RCO
  UI --> UIO
```

Objects drawn without "(ptr)" are inline: the address is the object.
`NFSU2_TRACK_STREAMER` is the streamer itself, not a pointer to it. A pointer
global (`NFSU2_WORLD`, `NFSU2_RACECOORD`, `NFSU2_UI_DATA`, the GLOBALB table
pointers) reads 0 until its object exists.

`NFSU2_CAREER` is one static object of 0x8A0C bytes, built by a static
initialiser before `main` (`0x0077D370`, listed at `0x007E8438`). It lives for
the whole process.

```mermaid
flowchart TB
  subgraph career["NFSU2_CAREER 0x0085AD40 .. 0x0086374C"]
    direction TB
    z["+0x0000 map entries, 64 x 0x18: marker, race, shop ... (NFSU2_O_ZONE_*)"]
    e["+0x0600 NFSU2_O_CAREER_ENGAGE: Marker*[128], NFSU2_ENGAGE_MARKERS"]
    m["+0x0800 NFSU2_O_CAREER_MONEY: Marker*[256], NFSU2_MONEY_MARKERS"]
    s["+0x5D20 NFSU2_SMS_LIST_OBJECT"]
    cash["+0x7134 NFSU2_O_CAREER_CASH, NFSU2_PLAYER_CASH"]
    off["+0x7148 NFSU2_O_CAREER_OFFERS; +0x71C8 offered[64], NFSU2_OFFERED"]
    st["+0x72D8 NFSU2_O_CAREER_STAGES: nfsu2_career_stage[8], 0x104 each"]
    cs["+0x7AF8 NFSU2_O_CAREER_CURSTAGE, NFSU2_CURRENT_STAGE"]
    lg["+0x7AFC log count, +0x7B00 nfsu2_log_entry[384], NFSU2_LOG"]
    px["+0x8700..0x872F proximity state (NFSU2_O_CAREER_PROX_*)"]
    fl["+0x873C started, +0x873D has car, +0x873F offer gate, +0x8740 active car slot"]
    pos["+0x8744 spawn valid, +0x8750 position, +0x8760 heading"]
    mc["+0x8768 money collected u8[256], NFSU2_MONEY_ID_COLLECTED"]
    z --- e --- m --- s --- cash --- off --- st --- cs --- lg --- px --- fl --- pos --- mc
  end
```

The map-entry list is sized 64. A mod that raises the 64 bounds without moving
the list overwrites `+0x0600` and `+0x0800` (see
[Running alongside other mods](#running-alongside-other-mods)).

**How to verify.** In a career, `[0x00861E74]` (`NFSU2_PLAYER_CASH`) equals the
cash on screen, and `[0x00862838]` (`NFSU2_CURRENT_STAGE`) is the stage index.
`NFSU2_OFFERED` holds non-NULL pointers into the race table at
`[NFSU2_CAREER_RACES]`, stride 0x88.

---

## Struct catalogue

Every `struct` in `nfsu2.h`, where an instance lives, and the fields most
mods use. Sizes are checked at compile time by `selftest.c`.

| struct | size | where it lives | fields of interest |
|---|---:|---|---|
| `nfsu2_career_race` | 0x88 | `[NFSU2_CAREER_RACES]`, count `NFSU2_CAREER_RACE_COUNT` | `hash`, `stageIndex`, `isHidden`, `triggers` |
| `nfsu2_race_trigger` | 0x8 | inside `nfsu2_career_race.triggers` | `triggerKind`, `triggerHash` |
| `nfsu2_career_shop` | 0xA0 | `[NFSU2_CAREER_SHOPS]` | `shopType`, `stageIndex`, `isHiddenShop` |
| `nfsu2_showcase_record` | 0x40 | `[NFSU2_SHOWCASE_RECORDS]` | `stageIndex`, `required` |
| `nfsu2_showcase_offer` | 0x18 | `[NFSU2_SHOWCASE_OFFERS]` | `condKind`, `threshold` |
| `nfsu2_career_sponsor` | 0x10 | `[NFSU2_SPONSORS]` | `requiredAvgReputation` |
| `nfsu2_car_unlock` | 0xC | `[NFSU2_CAR_UNLOCKS]` | `carNameHash`, `raceIfRegionUS` |
| `nfsu2_money_marker_cfg` | 0xC | money pickup table | `moneyMarkerId`, `hash` |
| `nfsu2_career_stage` | 0x104 | `NFSU2_CAREER` + `NFSU2_O_CAREER_STAGES`, 8 inline | `stageFinished`, `settings` |
| `nfsu2_stage_settings` | 0x50 | `[NFSU2_STAGE_SETTINGS + n*0x104]` | `goalRace`, quotas |
| `nfsu2_log_entry` | 0x8 | `NFSU2_LOG`, count `NFSU2_LOG_COUNT` | `hash`, `finished` |
| `nfsu2_marker` | 0x54+ | `[NFSU2_PATHS_DATA+0x440 + type*4]`, variable stride | `type`, `hash`, `markerStructSize` |
| `nfsu2_barrier` | 0x24 | `[NFSU2_BARRIER_BASE]`, count `NFSU2_BARRIER_COUNT` | `solid`, `group` |
| `nfsu2_barrier_desc` | 0x8 | `[NFSU2_DESC_BASE]`, count `NFSU2_DESC_COUNT` | `flags` |
| `nfsu2_group_rec` | 0x38 | list at `NFSU2_GROUP_LIST_HEAD`, ends at the head | `hash`, `ids` |
| `nfsu2_scenery_instance` | 0x40 | via `NFSU2_SCENERY_SECTIONS` | `pos`, `flags` |
| `nfsu2_scenery_info` | 0x44 | bundle section 0x34102 | `name` |
| `nfsu2_registry_rec` | 0x20 | `[NFSU2_REGISTRY_BASE]`, count `NFSU2_REGISTRY_COUNT` | `arm`, `name` |
| `nfsu2_coll_section` | 0x6C | `[NFSU2_COLL_SECTIONS + slot*4]` | `objects`, `objectCount`, `tileId` |
| `nfsu2_coll_object` | 0x20 | `nfsu2_coll_section.objects` | `registryIndex` |
| `nfsu2_coll_instance` | 0x80 | pool of 1024 at `[0x00883D90]` | `object` |
| `nfsu2_graph_link` | 0x20 | `[NFSU2_LINK_BASE]` | `typeFlags` |
| `nfsu2_binsection_map_entry` | 0x10 | chains in `NFSU2_BINSECTION_BUCKETS` | `value` |
| `nfsu2_binsection_handler` | 0xC | inside a map entry | `loadfunc`, `unloadfunc` |
| `nfsu2_ui_data` | 0x18 | `[NFSU2_UI_DATA]` | `msgQueueHost`, `stackNext` |
| `nfsu2_level_sorter_entry` | 0x1C | `NFSU2_LEVEL_SORTER_POOL`, 32 slots | `fngName` |
| `nfsu2_fe_package` | 0x54 | list at `NFSU2_FE_PACKAGE_LIST` | `fngInfo` |
| `nfsu2_fng_info` | 0x98 | from `NFSU2_FN_GET_FNGINFO` | `rootUIElement` |
| `nfsu2_ui_element` | 0x5C | tree under `nfsu2_fng_info.rootUIElement` | `hash`, `flags` |
| `nfsu2_fng_data` | 0x1C | `NFSU2_FNG_REGISTRY` .. `NFSU2_FNG_REGISTRY_END` | `name` |
| `nfsu2_cheat` | 0x34 | `NFSU2_CHEAT_TABLE` | `hasBeenTriggered` |
| `nfsu2_cheat_input` | 0x3C | `NFSU2_CHEAT_INPUT` | `cheats`, `numCheats` |
| `nfsu2_alloc_hdr` | 0x14 | 0x14 bytes before every pool pointer | `poolId`, `guard`, `userSize` |
| `nfsu2_pool_free_block` | 0x10 | pool free list from `NFSU2_O_POOL_FREEHEAD` | `size`, `guard` |
| `nfsu2_pool_chunk` | 0x10 | Main Pool's chunk list | `base`, `size` |
| `nfsu2_trax_entry` | 0x10 | `NFSU2_TRAX_ENTRIES` | `title`, `playWhen` |
| `nfsu2_trax_config` | 0x8 | `NFSU2_TRAX_CONFIG` | `playWhen` |
| `nfsu2_car_parts` | 0x94 | career car + 0x2CC | `installed` |
| `nfsu2_dyno_range` | 0x18 | `[NFSU2_DYNO_RANGE_TABLE]` | `tuningIndex`, `mode` |

**How to verify.** `grep -P "\tstruct\t" symbols.tsv` lists the 105 structs with
their sizes. Compile `selftest.c` with any C compiler: it fails if a size or
offset disagrees with the header.

---

## Finding things in a running game

1. **Check the build.** Read the 5 bytes at `NFSU2_SITE_PER_FRAME`
   (`0x005D2BBA`): `A1 74 09 87 00`, `mov eax,[0x00870974]`. Anything else means
   another mod patched it or this is not the pinned build.
2. **Check the state.** `NFSU2_GAMEFLOW_STATE`: 3 frontend, 6 in the world.
   World, collision and streaming anchors read 0 outside the world.
3. **Follow pointers from `.data`.** Never cache a heap address across a load:
   the bundles are re-read and land elsewhere.
4. **Sanity-check a table.** Count and base are separate globals, sometimes in
   either order. The career race count is 224 and the shop count 24 in the
   shipped data.
5. **Know what the fill bytes mean.** `0xAA` is pool memory handed out but never
   written (the allocation fill); `0xEE` is freed pool memory.

---

## Running alongside other mods

Most players run `SPEED2.EXE` with NFSU2Unlimiter, WidescreenFix and
NFSU2ExtraOptions. All three patch the process in memory at load and leave the
file on disk unchanged, so check bytes in memory, not on disk and not in their
ini files. Each "Verify" reads a value in a running game; the vanilla value is
what the pinned exe holds.

```mermaid
flowchart LR
  subgraph img["SPEED2.EXE image"]
    AK["NFSU2_ARENA_SIZE_KB<br/>vanilla 60000 / Unlimiter 120000"]
    CK["NFSU2_CARS_BUDGET_KB and _2<br/>vanilla 11000 / Unlimiter 22000"]
    FK["NFSU2_FENGPOOL_SIZE<br/>vanilla 400000 / Unlimiter 800000"]
    SX["frame scratch immediates 0x0048CD60<br/>vanilla 0x64000 / Unlimiter 0xFA000"]
    ZB["zone bounds 0x00500E2F and 10 more<br/>vanilla 0x40 / Unlimiter 0x7F"]
    O5["0x00925000 in the fifth section<br/>vanilla zero / ExtraOptions drift table"]
    AE["NFSU2_AUDIO_ENABLED<br/>ExtraOptions EnableSound=0 writes 0"]
  end
  subgraph dll["mod DLL memory"]
    UT["Unlimiter: traffic manager, car id table,<br/>opponent lists, extra stock cars"]
  end
  AK --> AR["streaming arena 58.6 MB / 117.2 MB"]
  CK --> CP["Cars pool"]
  FK --> FP["FEng pool, still unused"]
  AE --> AP["Audio pool 16 KB"]
```

### NFSU2Unlimiter

Applied in `DLL_PROCESS_ATTACH`, before `main` runs, whatever the load order.

**Pools resized by data.** Both KB tables are doubled: arena
61,440,000 → 122,880,000 bytes, Cars 11,264,000 → 22,528,000 at tier 0. The
extra arena is reserve: the streamed data is the same size with or without it,
and the allocation fill (`0xAA`) grows by the same amount. Main Pool's
`NFSU2_O_POOL_SIZE` moves by the sum.
*Verify:* `[0x0079DC54]` reads 120000 instead of 60000; `[0x007FA9D4]` reads
22000 instead of 11000.

**FEng pool doubled** to 800,000. Nothing allocates from that pool, so this
costs 400 KB of Main Pool and gains nothing.
*Verify:* `[0x007F917C]` reads 800000; the pool record's used field stays 0.

**Frame scratch buffers** 409,600 → 1,024,000 bytes each: the immediates at
`0x0048CD62`, `0x0048CD6C`, `0x0048CD91`, `0x0048CDA2` change from `0x64000`
to `0xFA000`. Read each as a whole dword; reading one byte off gives
"1600 → 4000", which is not a count.
*Verify:* `[0x0082DA54]` (`NFSU2_FRAME_SCRATCH_SIZE`) reads `0x000FA000`.

**Zone caps raised without moving the list.** Eleven bounds go from 64 to 127:
`0x00500E2F 0x00500E6F 0x00500EB0 0x00500F0B 0x00500F1F` (imm8), `0x00500F38`
(imm32), `0x0053345B 0x005334BB 0x0053352A 0x0053355B 0x0053362B` (imm8). The
list is still 64 × 0x18 at `NFSU2_CAREER` + 0. Entries 64..126 overwrite
`NFSU2_ENGAGE_MARKERS` and `NFSU2_MONEY_MARKERS`. None of `+0x000..+0xBFF` is
saved, so the risk is a crash or wrong UI, not a corrupt save. Usable capacity
is still 64.
*Verify:* the byte at `0x00500E2F` is `0x7F` (vanilla `0x40`, `cmp eax,0x40`).

**Relocated tables (always on).**
- Car-type count: the array-size operands (vanilla `0x189E0` = 46 × 0x890, for
  example `0x0041AB83`) and count bytes (vanilla `0x2E`, for example
  `0x005596CB`, `0x00610150`) are rewritten from the loaded car chunk. The
  `CarTypeInfo` array stays at `[NFSU2_CARTYPE_ARRAY_PTR]`.
  *Verify:* the byte at `0x00610150` equals the loaded type count.
- Car id/name table `NFSU2_CAR_NAME_TABLE`: the ten operands that address it
  point into the DLL.
- Traffic car manager: the 13 operands holding `0x0081E810` point at a DLL
  buffer for 64 cars. The vanilla object is then stale.
  *Verify:* `[0x00417A8E]` is no longer `0x0081E810`.
- Frontend car database: accessors such as `0x005162D0` are replaced; tuned
  cars 21..40 use the player-2 database `NFSU2_CAR_COLLECTION_P2`.
  *Verify:* the byte at `0x005162D0` is `E9` (vanilla `53`).
- File-system handle pool: `push 0xC` at `0x00486530` and `0x00486540` becomes
  the configured size (64 by default).

**Vtable slots replaced.** Part-row and package-member painters at
`NFSU2_VT_PART_ROW_PAINT` (`0x0079B62C`, vanilla `0x0053B870`) and
`NFSU2_VT_PKG_MEMBER_PAINT` (`0x0079B5C4`, vanilla `0x0053B7B0`), plus other
customise and shop slots in `0x0079B5C4..0x0079D8FC`.

### WidescreenFix

No pool, heap or table-size changes. It finds its sites by byte pattern.
- Replaces the `ADVAPI32` registry imports in the IAT (settings go to an ini),
  hooks `SHGetFolderPathA` when configured (this moves the save folder) and can
  replace `CreateThread` for single-core affinity.
  *Verify:* the IAT entry for `RegQueryValueExA` points outside `ADVAPI32.dll`.
- 5-byte hooks at `0x005D2B65` (before EndScene, vanilla `mov eax,[0x00870974]`),
  `0x005811EE` (the loop's first call) and `0x005D1C97` (before Reset). These do
  not overlap `NFSU2_SITE_PER_FRAME`.
- Data writes: intro movie names (`0x004A888B`, `0x004A895B`, `0x004A8CEB`,
  `0x004A8B74`), a no-disc fix at `0x005C0D3F` and `0x005C0D54`, frame-time and
  FOV constants.

### NFSU2ExtraOptions

No pool resizes.
- **Uses the fifth section as storage.** The drift multiplier thresholds move
  from `.rdata 0x0079DA84` to `0x00925000..0x00925103`, and the index scale at
  `0x0056CC98` goes from ×4 to ×8 (5 levels become 9). That space is inside
  `NFSU2_SECTION_ORPHAN_RELOC`, after the dead relocation table. It is the only
  free static memory in the image; two mods that use it collide.
  *Verify:* `0x00925004` holds non-zero dwords with ExtraOptions loaded, zeros
  without.
- **Sound off shrinks a pool.** `EnableSound=0` writes 0 to
  `NFSU2_AUDIO_ENABLED`; the audio pool is then 16 KB.
- **UnlockAllThings** sets `NFSU2_UNLOCK_ALL_THINGS` and NOPs the `jne` at
  `0x0050F0D8`. This bypasses the availability checks a mod may rely on: shop
  and part gating, car unlocks. It can be toggled by hotkey at runtime.
- **Barrier removal** changes one letter (`I` → `M`) in the barrier-group format
  strings at `0x007A078B`, `0x007A0798`, `0x007A073C`, with a hook at
  `0x00578070`, so the group names no longer match.
- **Multiple instances:** `0x00580E11` becomes `EB`. **Hotkey poll:** a `call` at
  `0x00581470`, which is an empty stub call in vanilla.

### Where they overlap

| site | who | effect |
|---|---|---|
| `0x005C0D3F`, `0x005C0D54` | WidescreenFix and ExtraOptions | same no-disc bytes; harmless in either order |
| `NFSU2_UNLOCK_ALL_THINGS`, `0x0050F0D8` | ExtraOptions | availability checks bypassed while on |
| `0x0079B62C`, `0x0079B5C4` | Unlimiter | slots no longer hold the vanilla painters |
| `NFSU2_CAR_COLLECTION_P2` | Unlimiter | used as overflow; anything walking player 2's database sees tuned cars 21..40 |
| `0x00580E00..0x00580E06`, `NFSU2_SITE_PER_FRAME` | none | free |

### Targeting both vanilla and Unlimiter

- **Check bytes in memory.** Not the ini, not the file on disk.
- **Accept either known value at a site.** Where Unlimiter raises a bound
  (`0x40` → `0x7F`), accept both. Where a pointer was replaced, chain to what is
  there if it points into a loaded module's code; refuse anything else.
- **Size your data for 64 zones.** 127 is a bound, not capacity.
- **Follow operands, not vanilla addresses,** for relocated objects: the traffic
  manager (`[0x00417A8E]`), the car id table, the opponent lists.
- **Do not compare pool sizes with constants.** Main Pool's size field grows
  during a session, Cars depends on the tier, and Unlimiter doubles both tables.
  Read the KB tables.
- **Do not assume Unlimiter's memory on vanilla.** Vanilla has a 58.6 MB arena
  and 400 KB scratch buffers. Either make the same table edits yourself or
  require Unlimiter.
- **Change pool sizes early.** The FEng pool and scratch sizes are read once at
  boot; the arena and Cars tables at every region load (`0x0057A615`,
  `0x0057A61C`). A change takes effect at the next read.
- **Do not use `0x00923B0A..0x0092FC16` blindly.** ExtraOptions already uses
  `0x00925000..0x00925103`. Allocate static space in your own module.

**How to verify.** Load each mod alone and read the "Verify" values above; with
none loaded they read the vanilla values, which `verify.py` (exit 0) confirms
are the shipped bytes.
