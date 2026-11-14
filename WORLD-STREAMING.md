# World loading and streaming

How bundle files become live data, how the world is loaded and streamed in
tiles, and the two world tables a mod most often edits: markers and the road
graph.

## 1. Bundles and chunks

Every `.BUN` / `.BIN` file is a sequence of chunks:

```c
struct chunk { nfsu2_u32 magic; nfsu2_u32 size; /* size bytes follow */ };
/* magic & 0x80000000 -> the body is itself a sequence of chunks */
```

A stock `.LZC` file is the same thing compressed as a whole: it starts with
the ASCII `JDLZ` (`NFSU2_MAGIC_JDLZ`), a u8 version at `+4` that must be 2,
then the uncompressed and compressed sizes. `NFSU2_FN_JDLZ_DECOMPRESS`
(0x00573700) expands it before any chunk is walked; `NFSU2_FN_HUFF_DECOMPRESS`
is another codec. The game decides by the first eight bytes, not the
extension, so an uncompressed bundle under a `.LZC` name loads too. A parser
fed the raw stock `.LZC` sees one bogus chunk whose magic is `0x5A4C444A`. The
header, the codecs and the GLOBALB load path are in
[DATA-FORMATS.md](DATA-FORMATS.md).

### Who handles a chunk

`NFSU2_FN_LOAD_BINSECTION` (0x00570D70) and `NFSU2_FN_UNLOAD_BINSECTION`
(0x00577B10) look each chunk up in two places:

```mermaid
flowchart TD
    A[chunk magic m] --> B["hash buckets NFSU2_BINSECTION_BUCKETS<br/>64 chains, key (m + (m >> 12) + (m >> 6)) & 0x3F<br/>25 registered handlers"]
    B -- found --> H[handler load / unload function]
    B -- not found --> C["static table NFSU2_BINSECTION_LOAD_TABLE<br/>36 loaders, unload twin NFSU2_BINSECTION_UNLOAD_TABLE"]
    C -- claims it --> H
    C -- nobody --> X["NFSU2_FN_DEBUG_BREAK: int3<br/>at NFSU2_SITE_UNKNOWN_CHUNK_LOAD / _UNLOAD"]
    X --> D[debugger stops; a retail run crashes]
```

- Handlers are `nfsu2_binsection_handler` records `{magic, load, unload}`,
  linked as `nfsu2_binsection_map_entry` by `NFSU2_FN_REGISTER_HANDLER`
  (0x0043C0B0) and found by `NFSU2_FN_FIND_HANDLER`. 24 are registered by
  calls during static initialisation and one more is linked inline; the
  collision handler is `NFSU2_COLL_HANDLER_ENTRY` (magic `NFSU2_MAGIC_COLLISION`).
- Some loaders dispatch further on their own: the career tables `0x34A11..0x34A1F`
  are claimed as one container by `NFSU2_FN_LOAD_BIN_34A10` (see CAREER.md).

**For modders adding data:** a chunk with a magic nobody claims is not skipped -
it stops the game. To ship a new chunk type, register a handler for its magic
(`NFSU2_FN_REGISTER_HANDLER`) before the bundle that carries it loads.

### Data stays in the loaded buffer

The loaders store **pointers into the chunk** rather than copying: the barrier
descriptors (`NFSU2_DESC_BASE`), the collision sections (`NFSU2_FN_COLL_PARSE`),
texture packs (`NFSU2_FN_TPK_FIXUP` turns file offsets into pointers) and
geometry (`NFSU2_FN_GEOMETRY_LOAD` links the chunk into
`NFSU2_GEOMETRY_LIST_HEAD`). Editing the bytes in memory changes the live data
immediately, and lasts only until the chunk is unloaded and read again.

### How to verify

- Debugger: break on `NFSU2_SITE_UNKNOWN_CHUNK_LOAD` (0x00577AD3); a stock
  game never reaches it. Append a chunk `{0x12345678, 0}` to a bundle the game
  loads (work on a copy of the install) and it does, then executes `int3`.
- Walk `GLOBAL/GLOBALB.BUN` with the 8-byte header rule above: the chunk sizes
  tile the file exactly, with nested containers where bit 31 is set.
- `python3 verify.py SPEED2.EXE --only code` checks the dispatch and
  decompressor functions.

## 2. Loading a world

The world is brought up by two gameflow loaders, each a small phase machine:

```mermaid
stateDiagram-v2
    [*] --> InFrontEnd: NFSU2_GFSTATE_IN_FRONTEND
    InFrontEnd --> LoadingRegion: start free roam or a race
    LoadingRegion --> LoadingTrack: NFSU2_FN_REGION_LOADER phases done
    LoadingTrack --> Live: NFSU2_FN_TRACK_LOADER phases done
    Live --> UnloadingTrack: race start / quit / switch
    UnloadingTrack --> LoadingTrack: same region
    UnloadingTrack --> UnloadingRegion: different region
    UnloadingRegion --> LoadingRegion
    Live: NFSU2_GFSTATE_RACING (a drivable world is live)
```

- `NFSU2_FN_REGION_LOADER` (0x0057DC60) loads the region bundle
  (`TRACKS\L4RA.BUN` and its companions); `NFSU2_FN_TRACK_LOADER` (0x0057F2D0)
  loads routes and the race or free-roam specifics. Free roam is decided by
  `trackId % 1000 == 0` (`NFSU2_SITE_FREEROAM_TEST`).
- A late track-loader phase runs the track body, which calls
  `NFSU2_FN_BARRIER_REBUILD` and then `NFSU2_FN_GRAPH_BUILD` (see BARRIERS.md).
- File reads go through a queue serviced once per frame; at most three reads
  are in flight (`0x0057E911`). Everything a level needs is resident before the
  world goes live, except the streamed tiles below and audio.
- The race parameters are at `NFSU2_RACE_PARAMETERS` (first dword: the track
  id); the loaded track is `NFSU2_TRACK_INFO`.

### How to verify

- Debugger: read `[NFSU2_GF_BLOCK + NFSU2_O_GF_LOADER_NAME]` while a loading
  screen is up; it names the active loader ("RegionLoader::..." or
  "TrackLoader::...").
- In game: starting a race from free roam unloads and reloads the track; the
  loading screen appears both ways.

## 3. Tiles

The streamed part of the world (`TRACKS\STREAML4RA.BUN`) is read in tiles by
the track streamer `NFSU2_TRACK_STREAMER`:

| field | meaning |
|---|---|
| `+NFSU2_O_STREAMER_RECORDS` / `_COUNT` | record array, `NFSU2_STREAM_REC_STRIDE` bytes each (393 for L4RA) |
| `+NFSU2_O_STREAMER_NAME` | the bundle path, e.g. `TRACKS\STREAML4RA.BUN` |
| `+NFSU2_O_STREAMER_RESIDENT` / `_INFLIGHT` / `_WANTED` | tile counters |
| record `+NFSU2_O_STREAMREC_TILE` | top byte 0x01 = world tile (id `col + 100*row`), 0x03 = shared buffer |
| record `+NFSU2_O_STREAMREC_STATE` | 4 = resident |
| record `+NFSU2_O_STREAMREC_BUFFER` / `_SIZE` | the tile's bytes, verbatim from the file |

A tile id maps to a manager slot through `NFSU2_FN_TILE_ID_TO_SLOT`, using the
grid width at `NFSU2_TILE_GRID_WIDTH` - a runtime value loaded from the track,
so read it live. Each tile carries a collision container
(`NFSU2_MAGIC_COLLISION`, 255 tiles) parsed into a `nfsu2_coll_section` by
`NFSU2_FN_LOAD_COLL_SECTION`, and scenery geometry (`NFSU2_MAGIC_STREAM_GEOM`).
Because buffers are verbatim, searching memory for a known run of bytes from
the file finds the streamed copy.

### How to verify

- Debugger, in free roam: walk `[NFSU2_TRACK_STREAMER]` for
  `[NFSU2_TRACK_STREAMER + 4]` records of 0x50 bytes; the records with state 4
  are the tiles around the car, and their buffers compare equal to the same
  bytes of `STREAML4RA.BUN`.

## 4. Markers

Every race start, shop door, showcase spot, money pickup and neighbourhood is
a **marker** (`nfsu2_marker`) in chunk `0x3414A` of
`TRACKS\ROUTESL4RA\Paths*.bin`, owned by `NFSU2_PATHS_DATA`:
`+NFSU2_O_PATHS_NUMMARKERS` (671 shipped), `+NFSU2_O_PATHS_ALLMARKERS` (sorted by
type) and `+NFSU2_O_PATHS_BYTYPE`, the first marker of each of the
`NFSU2_N_MARKER_TYPES` types.

```mermaid
classDiagram
    class nfsu2_marker {
      +0x00 u32 type
      +0x04 f32 anchorX, anchorY
      +0x0C f32 facingX, facingY
      +0x14 f32 z
      +0x20 f32 boundMin[2], boundMax[2]
      +0x30 u32 hash
      +0x34 s32 gpsDestX, gpsDestY, gpsDestZ
      +0x40 s16 numVertices
      +0x42 s16 markerStructSize  "the stride"
      +0x44 f32 vertex[numVertices][2]
    }
```

- Records are variable length: walk by `markerStructSize`
  (`0x44 + 8*numVertices`), never by `sizeof`.
- A trigger is 2-D only: a bounding-box test, then a point-in-convex-polygon
  test over `vertex[]` (`NFSU2_FN_POS_IN_POLYGON`). Z is never tested and there
  is no spatial index, so moving a marker means moving `anchor`, the bounds and
  every vertex by the same offset and rewriting `gpsDest`.
- `NFSU2_FN_MARKER_PROXIMITY_TICK` runs every frame per local player and fires
  enter / leave on a change (`NFSU2_O_C_LASTMARKER`). Races sit on type
  `NFSU2_MARKER_RACE_START` (13) markers, shops on `NFSU2_MARKER_SHOP` (14); a
  race joins its marker by `race+0x28 == marker.hash`.

## 5. GPS and the road graph

The AI and the GPS share one road graph, `NFSU2_GRAPH_MANAGER`, built from
`TRACKS\ROUTESL4RA\Routes*.bin` (nodes `0x34121`, links `0x34122` as
`nfsu2_graph_link`, 3289 rows) at every track load and pruned by the barrier
logic layer (BARRIERS.md section 4).

The GPS does not search for a destination. `NFSU2_FN_GPS_SETDEST`
(0x00529480) copies the marker's authored `gpsDestX/Y/Z` - whole-unit
integers, loaded with `fild` - into `NFSU2_GPS_MANAGER + NFSU2_O_GPS_DEST`.
`NFSU2_FN_GPS_SET_FOR_RACE` is its only caller.

### How to verify

- Debugger: set a GPS route to a race from the map, then read three floats at
  `NFSU2_GPS_MANAGER + 0x10`; they equal the race marker's `+0x34..+0x3C`
  integers.
- Read `[NFSU2_PATHS_DATA + 0x434]` in free roam: 671.
- In game: move a shop marker's polygon (all vertices, bounds and anchor) by
  the same offset; the shop prompt now appears at the new spot, and the old
  door does nothing.
