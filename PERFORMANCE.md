# Car performance and the dyno

How a car's physics numbers are built from its type, its installed parts and
its dyno settings, where the live values sit, and which of them are worth
writing.

## 1. Two specs, and only one is simulated

Each car type (`NFSU2_CARTYPE_ARRAY_PTR`, `NFSU2_N_CAR_TYPES` rows of
`NFSU2_CAR_STRIDE` bytes) carries a 0x2B0-byte **base spec** at
`+NFSU2_O_CARTYPE_SPEC`, followed directly by the **upgrade delta block** at
`+NFSU2_O_CARTYPE_UPGRADES` (spec + 0x2B0). Both are bundle data, the same for
every car of the type.

The simulation reads neither. `NFSU2_FN_SPEC_RECOMPUTE` (0x005AC4F0) copies the
base into a per-car **tuned spec** and applies the parts on top; the physics
objects keep pointers into that copy (rigid body to the mass, engine to the
torque curve, drivetrain to the driveline block, aerodynamics to the drag). A
write into the tuned spec is live on the next physics tick; a write into the
base spec does nothing until the next recompute, and a write into the tuned
spec is lost at the next recompute.

Spec field offsets (all relative to the spec, not to the car type):

| offset | field | offset | field |
|---|---|---|---|
| `NFSU2_O_SPEC_WHEELS` | 4 wheel records, `NFSU2_SPEC_WHEEL_STRIDE` | `NFSU2_O_SPEC_GEARS` | f32[8]: reverse, neutral, 1st..6th |
| `NFSU2_O_SPEC_TYRES` | 2 tyre blocks; grip at `+NFSU2_O_TYRE_GRIP` | `NFSU2_O_SPEC_RPM_IDLE` .. `_LIMIT` | idle, redline, rev limit |
| `NFSU2_O_SPEC_MASS` | mass | `NFSU2_O_SPEC_TORQUE` | torque curve, 9 points |
| `NFSU2_O_SPEC_INERTIA` | inertia tensor, derived | `NFSU2_O_SPEC_NITROUS` | nitrous curve, 9 points |
| `NFSU2_O_SPEC_BRAKE` | brake scalar | `NFSU2_O_SPEC_DRAG` | aero drag |
| `NFSU2_O_SPEC_SUSPENSION` | suspension block | `NFSU2_O_SPEC_DOWNFORCE_F` / `_R` | downforce |
| `NFSU2_O_SPEC_DRIVELINE` | drivetrain efficiency | `NFSU2_O_SPEC_STEERING` | steering / brake balance |
| `NFSU2_O_SPEC_FINALDRIVE` | final drive | `NFSU2_O_SPEC_SPEEDLIMIT` | speed limiter, mph; 0 = none |
| `NFSU2_O_SPEC_DRIVETYPE` | 0 FWD, 1 RWD, else AWD | `NFSU2_O_SPEC_TURBO` / `_B` | turbo fields |
| `NFSU2_O_SPEC_NGEARS` | gear count | | |

## 2. Where the live values are

Each of the `NFSU2_N_WORLD_CAR_INSTANCES` world cars at
`NFSU2_WORLD_CAR_INSTANCES` (stride `NFSU2_WORLD_CARINST_STRIDE`; index 0 is the
player) holds a performance block `T` at `+NFSU2_O_WCAR_TUNED`:

```mermaid
classDiagram
    class PerfBlock_T {
      +0x004 u8 class  "0..3, 0xFF = stale"
      +0x008 f32 score
      +0x014 f32 zeroToSixty
      +0x01C f32 quarterMile
      +0x020 f32 trapSpeed
      +0x030 tuned spec  0x2B0 bytes
      +0x2E0 nfsu2_car_parts  0x94 bytes
      +0x374 dyno working set
    }
    class nfsu2_car_parts {
      +0x00 f32 level[10]  "output"
      +0x28 u32 flag[10]
      +0x50 u8 installed[68]
    }
    PerfBlock_T *-- nfsu2_car_parts
```

The three blocks tile exactly (0x30 + 0x2B0 = 0x2E0, + 0x94 = 0x374), so the
player's tuned spec is at the constant `NFSU2_PLAYER_TUNED_SPEC`.

- `T+0x04` (`NFSU2_O_TUNED_DIRTY`) is a performance class byte, 0 the fastest,
  computed by `NFSU2_FN_SPEC_REFRESH_INNER` (0x005B4DC0) by integrating a
  speed run into the score at `T+0x08` and comparing it with four thresholds;
  `0xFF` marks it stale, which is what `NFSU2_FN_SPEC_GET_LAZY` tests.
- 0-60, quarter mile and trap speed (`NFSU2_O_TUNED_0_60`, `_QUARTER`,
  `_TRAP_SPEED`) are good values to read and useless to write.
- **Recomputed from scratch every time, never write:** `level[10]`, the inertia
  tensor, `T+0x04..+0x20`.

The parts block is the only performance input that is saved: the career car's
copy is at `CareerCar+0x2CC`, and `installed[]` is
`NFSU2_O_CARECAR_INSTALLED` (68 bytes, by purchase index).

### How to verify

- Debugger, in free roam: read the f32 at `NFSU2_PLAYER_TUNED_SPEC + 0x110` -
  the mass of your car - and compare with the stock car's base spec
  (`[NFSU2_CARTYPE_ARRAY_PTR] + carIndex*0x890 + 0x110 + 0x110`): equal on a
  stock car, lower after a weight-reduction part.
- On a stock car without an ECU part, write 0.0 to `NFSU2_PLAYER_TUNED_SPEC +
  0x290` and drive: the car passes its stock top-speed cap.

## 3. The recompute

```mermaid
flowchart TD
    A["copy 0x2B0 bytes base -> tuned (0x005AC50C)"] --> B{third argument == 0?}
    B -- yes --> C["accumulate each category's level<br/>NFSU2_FN_CATEGORY_ACCUM"]
    B -- no --> D
    C --> D["zero level[10] (NFSU2_SITE_LEVELS_ZEROED)"]
    D --> E["category applies 0..9<br/>(category 2 inline, NFSU2_SITE_APPLY_TURBO)"]
    E --> F["re-derive inertia from mass and body size<br/>(NFSU2_SITE_INERTIA_DERIVED)"]
```

| cat | function | writes (spec-relative) | label |
|---:|---|---|---|
| 0 | `NFSU2_FN_APPLY_WEIGHT` | mass, brake scalar | weight |
| 1 | `NFSU2_FN_APPLY_TRANSMISSION` | driveline .. drive type, gear count, gears | transmission |
| 2 | inline | `+0x2A0`, `+0x2AC` | - |
| 3 | `NFSU2_FN_APPLY_ENGINE` | torque curve, `+0x248..+0x250` | engine |
| 4 | `NFSU2_FN_APPLY_TURBO` | torque curve | turbo |
| 5 | `NFSU2_FN_APPLY_SUSPENSION` | wheel `+0x08` x4, steering | suspension |
| 6 | `NFSU2_FN_APPLY_BRAKES` | `+0x274..+0x27C` | brakes |
| 7 | `NFSU2_FN_APPLY_ECU` | RPM limits, torque, speed limiter | ECU |
| 8 | `NFSU2_FN_APPLY_TYRES` | both tyre blocks | tyres |
| 9 | `NFSU2_FN_APPLY_AERO` | downforce, `+0x26C` | aero |

The indices and the fields written are read from the code; the labels are
descriptive. Every category but transmission blends from the base value toward
a delta in the upgrade block, with the category's level as the weight.
Transmission replaces the whole driveline block with one of three 0x40-byte
gearbox records at `base + 0x310 + level*0x40`, then counts the leading
non-zero ratios into the gear count.

**The speed limiter** is zeroed at `NFSU2_SITE_SPEEDLIMIT_ZERO` (0x005A71F5)
when `installed[0x2D]`, `[0x2E]` or `[0x33]` is set. Seven other stores to a
`+0x290` field exist in the image (`NFSU2_SITE_X290_STORE_GAME1`..`_LIB3`) on
objects not yet identified, so it is not established that nothing else writes
it.

**The level** of a category is the sum of the installed parts'
`contributes[]` (`NFSU2_O_PART_CONTRIBUTES` in the part record) over levels
1..3, read by `NFSU2_FN_PART_CATEGORY_LEVEL`.

### Part flags

`flag[10]` is a separate path, applied by `NFSU2_FN_SPEC_APPLY_PARTS`
(0x005997E0) after the recompute. Each non-zero flag adds a fixed delta from the
upgrade block (offsets below are base spec + n, i.e. inside the delta block):

| flag | effect on the tuned spec |
|---:|---|
| 0 | mass *= (1 - `base+0x2B0`) |
| 1 | drive type = `base+0x2B4` (replaced) |
| 2 | `+0x2AC` += `base+0x2B8` |
| 3 | torque curve += 9 floats at `base+0x2D0` |
| 4 | torque curve **and** nitrous curve += 9 floats at `base+0x318` |
| 5 | not read |
| 6 | `+0x274` += `base+0x2BC` |
| 7 | torque curve += 9 floats at `base+0x2F4` |
| 8 | tyre `+0xDC`, `+0xE0`, `+0xFC`, `+0x100` += `base+0x2C0`, `+0x2C8`, `+0x2C4`, `+0x2CC` |
| 9 | not read |

No flag touches the gear ratios or the steering field.

### After a change

An installed part changes nothing until a recompute. Call
`NFSU2_FN_VEH_REFRESH` (0x005B4FC0) after editing the parts block or the dyno
working set, or set `T+0x04` to `0xFF` and let `NFSU2_FN_SPEC_GET_LAZY` refresh
on its own schedule.

### How to verify

- Debugger: write 1.0 to `level[0]` (`NFSU2_PLAYER_TUNED_SPEC + 0x2B0`, i.e.
  `T+0x2E0`), call `NFSU2_FN_VEH_REFRESH`, read it back: it is whatever the
  applies computed, not 1.0.
- Set `flag[1]` (`T+0x2E0+0x2C`) to 1 on a RWD car and refresh: the drive type
  at `NFSU2_PLAYER_TUNED_SPEC + 0x1C0` becomes the value stored at
  `base+0x2B4`.
- `python3 verify.py SPEED2.EXE --only code` checks every function above.

## 4. The dyno

The dyno edits **41 bytes** (`NFSU2_SIZEOF_DYNO_BLOCK`) that are **25
parameters** (`NFSU2_N_DYNO_PARAMS`): 23 scalars (index `0x00..0x16`, byte at
`block+index`) and two 9-point curves (`NFSU2_DYNO_IDX_ECU_CURVE` at
`block+0x17+sub`, `NFSU2_DYNO_IDX_TURBO_CURVE` at `block+0x20+sub`).

**Value law.** A byte runs 0..200 and `NFSU2_DYNO_STOCK_BYTE` (100) is stock:

```
read   t    = clamp(-1, +1, (byte - 100) * 0.01)        NFSU2_FN_DYNO_READ
write  byte = clamp(0, 200, trunc(t * 100 + 100.5))     NFSU2_FN_DYNO_WRITE
value  = stock value moved by t across the range row's [a, b]
```

**Which field.** `NFSU2_FN_DYNO_FIELD` (0x0059B200) returns the tuned-spec field
for `(index, sub)` through a 25-entry jump table (`NFSU2_DYNO_FIELD_JUMPTABLE`):

| idx | spec offset | idx | spec offset |
|---:|---|---:|---|
| 0 | `+0x174` | 12..15 | gears 3..6 (`+0x1E0..+0x1EC`) |
| 1 | `+0x178 + sub*4` | 16 | `+0x2A0` |
| 2 | `+0x180` | 17 | `+0x2AC` |
| 3 | wheel `+0x18 + sub*0x30` (inverted) | 18 | `+0x27C` |
| 4 | `+0x194` | 19 | front tyre `+0xDC` / `+0xE0` |
| 5 | `+0x198 + sub*4` | 20 | rear tyre `+0xFC` / `+0x100` |
| 6 | `+0x1A0` | 21 | front downforce |
| 7 | wheel `+0x78 + sub*0x30` (inverted) | 22 | rear downforce |
| 8 | steering | `0x17` | torque curve `+0x200 + sub*4` |
| 9 | final drive (inverted) | `0x18` | nitrous curve `+0x224 + sub*4` |
| 10, 11 | gears 1, 2 (`+0x1D8`, `+0x1DC`) | | |

- **Indices 3, 7 and 9 are inverted** (higher byte, lower value) when the range
  row's `mode` is `NFSU2_DYNO_MODE_INVERTIBLE` - handled at
  `NFSU2_SITE_DYNO_INVERTED`.
- **`sub` is not bounds-checked**; only the index is (`NFSU2_SITE_DYNO_IDX_BOUND`).
  Clamp `sub` to 0..8 yourself.

### Locked sliders

A slider is usable only if an installed part unlocks it. The rows of
`nfsu2_dyno_range` (bin `NFSU2_BIN_DYNO_RANGES`, `NFSU2_N_DYNO_RANGES` = 62, at
`NFSU2_DYNO_RANGE_TABLE`) map `(partSlot, level)` to a tuning index and its
range:

```mermaid
flowchart TD
    A[slider index i] --> B["NFSU2_FN_DYNO_RANGE_FIND<br/>highest-level row with tuningIndex == i<br/>and installed[partSlot] != 0"]
    B -- none --> L[locked]
    B -- row --> G{i in 10..15<br/>a gear ratio?}
    G -- no --> U[tunable, range a..b]
    G -- yes --> N{"i - 8 < gear count + 2?"}
    N -- yes --> U
    N -- no --> L
```

- `NFSU2_FN_DYNO_IS_TUNABLE` (0x0059B080) is that whole test, including the
  gear bound: on a four-speed box, gears 5 and 6 are locked even though their
  range rows exist.
- `NFSU2_FN_DYNO_RANGE` (0x005B2980) returns without writing its two output
  floats when the slider is locked; initialise them before calling.
- `NFSU2_FN_DYNO_SET` (0x005B4670) writes the byte and the spec field
  unconditionally (`NFSU2_SITE_DYNO_SET_WRITE`) - it does not call the guard for
  the parameter you set. It then recomputes dependent siblings: setting a gear
  ratio revisits gears 10..15, each through the guard
  (`NFSU2_SITE_DYNO_SET_GUARD`). Call `NFSU2_FN_DYNO_IS_TUNABLE` first.

### Which car, and what is saved

The dyno edits the car you are driving:
`[[NFSU2_LIVE_CAR_SINGLETON] + 4] + NFSU2_O_WORLD_CARINST_MCI + NFSU2_O_MCI_WORKING`,
which resolves to world car instance 0. Changes are in the physics the same
frame. `NFSU2_DYNO_SESSION_PTR` holds the same pointer only while the dyno
screen is open; outside it, it is stale.

The career car stores `NFSU2_N_DYNO_PRESETS` presets of
`NFSU2_DYNO_PRESET_STRIDE` bytes at `CareerCar+NFSU2_O_CARECAR_DYNO`, one per
race type (`NFSU2_DYNO_PRESET_CIRCUIT`, `_DRAG`, `_DRIFT`, `_STREET_X`, `_URL`).
Moving a slider does not touch them; only committing a preset does.
`NFSU2_FN_APPLY_TUNING18` copies one preset onto a car.

### How to verify

- Debugger: in the dyno screen, read `NFSU2_DYNO_SESSION_PTR`; it equals the
  chain above, and the chain resolves to `NFSU2_WORLD_CAR_INSTANCES + 0x10`.
- Move a gear slider by one step and read the byte in the working set at
  `+0x14 + index` (the 41 bytes start 0x14 into the working set): it moves
  away from 100, and the gear ratio at `NFSU2_PLAYER_TUNED_SPEC + 0x1D0 +
  gear*4` changes with it.
- Call `NFSU2_FN_DYNO_FIELD(spec, 0x18, 9)`: the pointer is `spec + 0x248`, one
  dword past the nitrous curve - the unchecked `sub`.
- Without the parts that unlock it, a slider is drawn locked; break on
  `NFSU2_FN_DYNO_RANGE_FIND` and it returns 0 for that index.
