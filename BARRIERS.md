# Barriers

The walls that close off parts of the map - career-stage blockades, race-route
fences, the walls that keep you on a race course. A "barrier" is not one object:
it is up to three independent layers tied together by a **group name**, and a
mod that changes one layer leaves the other two as they were.

## 1. The model

```mermaid
flowchart LR
    G["group name<br/>e.g. BARRIERS_CAREER2<br/>joined by nfsu2_cshash"]
    G --> L["LOGIC<br/>nfsu2_barrier<br/>AI and GPS routing"]
    G --> V["VISUAL<br/>nfsu2_barrier_desc<br/>is the wall drawn"]
    G --> C["COLLISION<br/>nfsu2_coll_object + nfsu2_registry_rec<br/>does a car hit it"]
```

| layer | controls | data | count | joined to the group by |
|---|---|---|---|---|
| logic | AI and GPS routes | `nfsu2_barrier` at `NFSU2_BARRIER_BASE` / `NFSU2_BARRIER_COUNT` (bin `0x3414D`) | 1788 | `group[4]` hashes in each record |
| visual | drawing | `nfsu2_barrier_desc` at `NFSU2_DESC_BASE` / `NFSU2_DESC_COUNT` (bin `0x34107`) | 6431 | the group record's `ids[]` list |
| collision | contact | `nfsu2_coll_object` in streamed tiles (bin `0x34134`), gated by `nfsu2_registry_rec` at `NFSU2_REGISTRY_BASE` (bin `0x3412F`) | 153,625 objects, 12,049 gated; 126 registry rows | the registry row's name hash |
| group | which of the above go together | `nfsu2_group_rec`, circular list at `NFSU2_GROUP_LIST_HEAD` (bin `0x34108`) | 130 | - |

The three id spaces are distinct: a group lists **descriptor** ids, logic
records carry group **hashes**, and a collision object carries a **registry
index**.

Each layer does one thing:

| write | AI / GPS routes around it | drawn | blocks the car |
|---|---|---|---|
| logic `solid` (`+0x10`) | yes, after the next track load | no | no |
| descriptor bit `NFSU2_DESCF_HIDDEN` (clear = drawn) | no | yes | no |
| collision `registryIndex` (`+0x00`) | no | no | yes |

```mermaid
classDiagram
    class nfsu2_group_rec {
      +0x00 next, prev
      +0x08 char name[32]
      +0x28 u32 hash
      +0x2C u32 applied
      +0x30 u32 count
      +0x34 u16 ids[count]
    }
    class nfsu2_barrier_desc {
      +0x00 u16 sectionIdx
      +0x02 u16 instanceIdx
      +0x04 u16 flags  "0x10 HIDDEN, 0x200 wall"
      +0x06 u16 nGroups
    }
    class nfsu2_barrier {
      +0x00 f32 ax, ay, bx, by
      +0x10 u8 solid
      +0x11 u8 ngroups
      +0x12 u8 everSolid
      +0x14 u32 group[4]
    }
    class nfsu2_registry_rec {
      +0x00 u32 hash
      +0x04 u32 memberCount
      +0x08 s8 arm
      +0x09 char name[23]
    }
    class nfsu2_coll_object {
      +0x00 u8 registryIndex  "0 = always solid"
      +0x01 u8 cornerSel
      +0x03 u8 flags
      +0x04 s16 zBase
      +0x08 s16 x[4], y[4]  "world = raw / 8"
      +0x18 s16 zFrac[4]
    }
    nfsu2_group_rec --> nfsu2_barrier_desc : ids[]
    nfsu2_barrier --> nfsu2_group_rec : group[] hash
    nfsu2_coll_object --> nfsu2_registry_rec : registryIndex
    nfsu2_registry_rec --> nfsu2_group_rec : same name hash
```

## 2. The four families, and the choke point

All barrier state is (re)built by one function, `NFSU2_FN_BARRIER_REBUILD`
(0x00578060), called from two places: track load (`NFSU2_SITE_REBUILD_TRACK`)
and the career stage transition (`NFSU2_SITE_REBUILD_CAREER`). It applies four
named families, keyed by the track id (`TrackInfo+0x8A`, `NFSU2_TRACK_INFO`)
or by the career stage:

```mermaid
flowchart TD
    Z[zone loop: registry arm for 19 numbered zone groups] --> CLR
    CLR["NFSU2_FN_BARRIER_CLEAR<br/>solid = 0 on all 1788 logic records"] --> R
    R["BARRIERS_%d (track id)<br/>registry arm, visuals shown, logic OR'd in"] --> P
    P["PLAYER_BARRIERS_%d (track id)<br/>registry arm, visuals shown, logic OR'd in"] --> Q{race type 0,<br/>i.e. free roam?}
    Q -- no --> E[done]
    Q -- yes --> F{career mode?<br/>NFSU2_GAME_MODE_BITS == 1}
    F -- yes --> FR["FREE_ROAM, or FREE_ROAM_STAGE0 / _STAGE0A at stage 0<br/>NFSU2_FN_GROUP_APPLY: registry + visuals, no logic"]
    F -- no --> CA
    FR --> CA["BARRIERS_CAREER%d (current stage)<br/>NFSU2_FN_GROUP_APPLY + NFSU2_FN_BARRIER_APPLY"]
    CA --> E
```

- The track's own families are applied by id. Free roam is track 4000
  (`NFSU2_FREEROAM_TRACK_ID`) and ships no `BARRIERS_4000`, so in free roam only
  the career families do anything.
- `BARRIERS_CAREER%d` uses `NFSU2_CURRENT_STAGE`; the shipped bundle has
  `CAREER0`..`CAREER4`, so stage 5 and later apply nothing.
- `NFSU2_FN_BARRIER_APPLY` (0x005D5010) sets `solid` and `everSolid` on every
  logic record whose `group[]` holds the name's hash; its third argument is
  never read. `NFSU2_FN_BARRIER_CLEAR` clears only `solid`.
- A race cannot inherit career barriers and vice versa: the logic array is
  cleared at the top of every rebuild, and entering a race is a track load.

The shipped `L4RA.BUN` has 130 group records: `BARRIERS_CAREER0..4`, 60
`BARRIERS_4xxx`, 60 `PLAYER_BARRIERS_4xxx`, `BARRIERS_DEMO`, `FREE_ROAM`,
`FREE_ROAM_STAGE0`, `FREE_ROAM_STAGE0A` and `SMOKEABLE`.

### How to verify

- Debugger: break on `NFSU2_FN_BARRIER_REBUILD` (0x00578060) in career free
  roam; it is hit at world load and again at each career stage change.
- After it returns at career stage 2, count records at `[NFSU2_BARRIER_BASE]`
  (stride 0x24, `[NFSU2_BARRIER_COUNT]` = 1788) with `+0x10 != 0`: they are
  exactly the records that list `cshash("BARRIERS_CAREER2")` in `+0x14..+0x23`
  (5 of them).
- `python3 verify.py SPEED2.EXE --only code,string` covers every function
  above and the strings `NFSU2_STR_BARRIERS` and `NFSU2_STR_PLAYER_BARRIERS`.

## 3. Collision: who a wall blocks

A collision object with `registryIndex == 0` blocks **every** car. A non-zero
index names a registry row, and the broadphase (`NFSU2_GATE_BROADPHASE`,
0x005E1027) accepts the object only while that row's `arm` byte is non-zero.

`arm` is not persistent state. Each car of driver type 1 or 2 (player and
racers; traffic registers nothing) registers group hashes in its query context
through `NFSU2_FN_REGISTER` (0x005D80F0), called from `0x005F54A0`:
`PLAYER_BARRIERS_n` and `BARRIERS_n` (n = `NFSU2_PATHS_ROUTE_ID`), plus
`BARRIERS_CAREER<stage>` in career free roam. Every collision query
(`NFSU2_FN_GATHER`, 0x005E5890) then does:

```mermaid
sequenceDiagram
    participant Q as gather (per car, per query)
    participant R as registry rows
    participant B as broadphase
    Q->>R: arm = 1 for each group this car registered
    Q->>B: NFSU2_FN_BROADPHASE
    B->>B: obj[0] == 0 -> accept
    B->>R: obj[0] != 0 -> accept only if arm != 0
    B->>B: stop at NFSU2_GATHER_CAP (160) results, silently
    Q->>R: arm = 0 on the same rows
```

So a gated wall blocks exactly the cars that registered its group. The arm
written by the rebuild survives only for groups that no car registers.
`NFSU2_FN_ARM_INIT` sets `arm = (index == 0)` for all rows at track load.

Geometry. A gated object is a vertical panel: corners `[A, A, B, B]` with
`A = (x[0], y[0])`, `B = (x[2], y[2])`, z running bottom, top, top, bottom. A
panel with `registryIndex != 0` is two-sided; one with `registryIndex == 0` is
one-sided, blocking from the side where `(Bx-Ax)*(Py-Ay) - (By-Ay)*(Px-Ax) > 0`.
The ground and ray query (`NFSU2_GATE_GROUNDRAY`, 0x005E75C9) repeats the gate
without the 160 cap.

### How to verify

- In game, career free roam at stage 1: drive at a stage blockade and you
  stop. In a debugger set `registryIndex` of one of its panels to the index of
  a registry row no car registers (a `BARRIERS_4xxx` row of a race); that panel
  no longer stops you while the wall is still drawn.
- Debugger: break on `NFSU2_FN_REGISTER` while the world loads; the pushed
  hash is `cshash("PLAYER_BARRIERS_<n>")`, then `BARRIERS_<n>`, then
  `BARRIERS_CAREER<stage>`, once per player or racer car.
- Read any registry row's `arm` (`[NFSU2_REGISTRY_BASE] + i*0x20 + 8`) while
  driving: it reads 0 for groups your car registers, because every query
  clears it on the way out.

## 4. Visuals and routing

**Visual.** `NFSU2_FN_VISUAL_APPLY` (0x005710A0) clears `NFSU2_DESCF_HIDDEN` on
every descriptor listed by the group and pushes the flags into the scenery
instance through `NFSU2_FN_DESC_NOTIFY`; `NFSU2_FN_VISUAL_REMOVE` sets it again.
A wall panel descriptor has flags `0x0210` (`NFSU2_DESCF_MIRRORABLE` set);
descriptors without bit `0x200` are race start/finish gates, shop beams or the
601 `SMOKEABLE` props. `nfsu2_group_rec.applied` records which state the group
is in.

**Routing.** The logic layer is read only while the road graph is built,
once per track load (`NFSU2_FN_GRAPH_BUILD`, one caller at
`NFSU2_SITE_GRAPH_BUILD`). `NFSU2_FN_BARRIERS_TO_GRAPH` marks every graph node
cut by a solid barrier with `NFSU2_NODEF_BARRIERED`, nothing ever clears that
bit, and the links of disabled nodes are pruned from
`NFSU2_LINK_COUNT_PRISTINE` (3289) down to `NFSU2_LINK_COUNT_WORKING`. Changing
`solid` in free roam therefore changes the AI and the GPS only after the next
track load; the GPS (`NFSU2_GPS_MANAGER`) routes on the pruned graph.

```mermaid
flowchart LR
    A[track load] --> B[NFSU2_FN_BARRIER_REBUILD] --> C[NFSU2_FN_GRAPH_BUILD]
    C --> D[solid barriers -> node bit 0x1000]
    D --> E[propagate, disable orphan nodes]
    E --> F[prune links, sort]
```

### How to verify

- Debugger: compare `[NFSU2_LINK_COUNT_WORKING]` with
  `[NFSU2_LINK_COUNT_PRISTINE]` in career free roam: the working count is lower
  (3245 against 3289 in captures) by the links the pruning removed.
- In game: clear `solid` on a career barrier's logic records while in free
  roam; GPS routes do not change. Start a race and quit it (a track load): the
  next route goes through the gap.

## 5. Opening and closing a barrier

| goal | logic | visual | collision |
|---|---|---|---|
| open a group | clear `solid` on records listing its hash, then reload the track | `NFSU2_FN_VISUAL_REMOVE` on its group record | stop cars registering it, or point its objects at an unregistered row |
| close a group | `NFSU2_FN_BARRIER_APPLY` with its name, then reload the track | `NFSU2_FN_VISUAL_APPLY` | register it on the cars (`NFSU2_FN_REGISTER`), or set its objects' `registryIndex` to 0 (blocks everyone, one-sided) |

Traps:

- **Groups overlap.** 2418 of the 6431 descriptors belong to more than one
  group; removing one group's visuals can hide a wall another applied group
  still wants.
- **Everything is rebuilt at a stage change and a track load.** Anything you
  wrote into these layers is overwritten by the next `NFSU2_FN_BARRIER_REBUILD`;
  hook after it, not before.
- **Collision objects are per tile.** A query sees only the tile the car is in
  (`NFSU2_FN_TILE_ID_TO_SLOT`, `NFSU2_COLL_SECTIONS`); a wall crossing a tile
  edge is stored in both tiles. Edit object bytes while `instanceIdx` (`+0x06`)
  is `0xFFFF`, before the tile builds instances.
- **Streamed bytes change at runtime.** Compare live collision data with the
  file only after masking the tile header's `parsed` byte, object flag
  `NFSU2_COLLF_GATHERED` and `instanceIdx`.

### How to verify

- In game, career stage 1 free roam: call `NFSU2_FN_VISUAL_REMOVE` on the
  `BARRIERS_CAREER1` group record (`NFSU2_FN_GROUP_LOOKUP` with its hash finds
  it). The blockade walls vanish but still stop the car; the next stage-change
  rebuild draws them again.

## 6. Counts

| quantity | value |
|---|---|
| logic records (`0x3414D`, identical in every `Paths*.bin`) | 1788 |
| descriptors: walls / gates and beams / smokeable | 5610 / 220 / 601 |
| registry rows (index 0 is an empty sentinel) | 126 |
| collision objects: whole map / gated / tiles | 153,625 / 12,049 / 255 |
| graph nodes populated of `NFSU2_N_GRAPH_NODE_SLOTS` | 1403 of 2048 |
| solid logic records per career group, CAREER0..4 | 11, 11, 5, 4, 5 |

### How to verify

`python3 verify.py SPEED2.EXE --only code` checks the barrier functions named
here. The counts come from walking `TRACKS/L4RA.BUN` (sections `0x34107`,
`0x34108`, `0x3412F`), `TRACKS/STREAML4RA.BUN` (containers
`NFSU2_MAGIC_COLLISION`) and any `TRACKS/ROUTESL4RA/Paths*.bin` (`0x3414D`,
64368 bytes = 1788 x 0x24).
