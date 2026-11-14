# Career

How the career decides which races exist, which are offered, what a win
counts toward, and when the stage advances. Everything here is driven by
tables in `GLOBAL/GLOBALB.BUN` plus one in-memory object, `struct Career` at
`NFSU2_CAREER` (0x0085AD40, 0x8A0C bytes, one instance).

Offsets written `Career+0x...` are from `NFSU2_CAREER`; `race+0x...` are from
an `nfsu2_career_race` record.

## 1. The tables in GLOBALB.BUN

The career tables are chunks inside the container `0x80034A10`, bound once at
boot by `NFSU2_FN_LOAD_BIN_34A10` (0x00512C00), which dispatches on the chunk
id. The bundle carries **two copies** of the container; the game binds the
first and ignores the second. Counts below are for the first copy, which is
also the larger. The container format and the load path are in
[DATA-FORMATS.md](DATA-FORMATS.md).

| id | table | stride | rows | header type | live pointer / count |
|---|---|---|---|---|---|
| `0x34A11` | races (events) | `0x88` | 224 | `nfsu2_career_race` | `NFSU2_CAREER_RACES` / `NFSU2_CAREER_RACE_COUNT` |
| `0x34A12` | shops | `0xA0` | 24 | `nfsu2_career_shop` | `NFSU2_CAREER_SHOPS` / `NFSU2_CAREER_SHOP_COUNT` |
| `0x34A16` | showcase records (magazine / DVD) | `0x40` | 30 | `nfsu2_showcase_record` | `NFSU2_SHOWCASE_RECORDS` / `NFSU2_SHOWCASE_RECORD_COUNT` |
| `0x34A18` | stage settings | `0x50` | 6 | `nfsu2_stage_settings` | per stage, `NFSU2_STAGE_SETTINGS` |
| `0x34A19` | sponsors | `0x10` | 20 | `nfsu2_career_sponsor` | `NFSU2_SPONSORS` / `NFSU2_SPONSOR_COUNT` |
| `0x34A1B` | showcase offers | `0x18` | 28 | `nfsu2_showcase_offer` | `NFSU2_SHOWCASE_OFFERS` / `NFSU2_SHOWCASE_OFFER_COUNT` |
| `0x34A1C` | part unlock conditions | `0x28` | 86 | see section 7 | `NFSU2_UPGRADE_UNLOCKS` / `NFSU2_UPGRADE_UNLOCK_COUNT` |
| `0x34A1D` | string pool | 1 | 10,492 bytes | `char[]` | `NFSU2_STRING_POOL` / `NFSU2_STRING_POOL_SIZE` |
| `0x34A1E` | money pickups | `0x0C` | 59 | `nfsu2_money_marker_cfg` | - |
| `0x34A1F` | car unlocks | `0x0C` | 24 | `nfsu2_car_unlock` | `NFSU2_CAR_UNLOCKS` / `NFSU2_CAR_UNLOCK_COUNT` |

Tables join on **hashes**, never on indices: a race is identified by
`race+0x08`, a shop by `shop+0x38`, and a race sits on the map marker whose
`nfsu2_marker.hash` equals `race+0x28`. Names are `nfsu2_cshash` of the
upper-case identifier (`NFSU2_FN_CSHASH`, 0x0043DB50). Strings in the race
record are u16 offsets into the string pool.

### How to verify

- `python3 verify.py SPEED2.EXE --only bun` checks size, stride, row count and
  digest of every `NFSU2_BINSEC_*` table (races, shops, showcase records,
  stage settings, sponsors, showcase offers, part unlocks, string pool, car
  unlocks) in your `GLOBALB.BUN`.
- The money pickups (`0x34A1E`) are one section walk away: every chunk is
  `{u32 id; u32 size;}` followed by `size` bytes, and an id with bit 31 set is
  a container. The first copy is 708 bytes.
- Debugger: `[NFSU2_CAREER_RACE_COUNT]` reads 224 once the front end is up.

## 2. The race record

```mermaid
classDiagram
    class nfsu2_career_race {
      +0x00 u16 nameStrOffs
      +0x08 u32 hash  "the race id"
      +0x0C u8 unlockCondType
      +0x0D u8 isSuvRace
      +0x0F u8 raceType  "0 circuit 1 sprint 2 streetX 3 URL 4 drag 5 drift"
      +0x10 u32 unlockCondValue
      +0x18 u8 routes[16]  "course"
      +0x28 u32 markerHash  "== Marker.hash, type 13"
      +0x30 s32 bankToWinFromRace
      +0x34 u8 raceRewardType  "0 DDay 1 sponsor 2 URL 3 regular"
      +0x35 u8 numTriggers
      +0x36 s8 trafficLevel
      +0x37 s8 stageIndex  "the stage that offers it"
      +0x38 union triggers[8] / opponents[5]
      +0x7C s8 numOpponents
      +0x7D s8 dragAiScaleIdx
      +0x7F u8 isHidden
    }
    class opponent_slot {
      +0x00 u16 driver name (pool offset)
      +0x02 u8 perf selector 0..3
      +0x03 s8 literal perf level
      +0x04 u32 car preset hash ("RANDOM" = pick)
      +0x08 s8 skill[3]  "easy / medium / hard"
      +0x0B s8 extra
    }
    nfsu2_career_race "1" *-- "0..5" opponent_slot : +0x40, stride 0x0C
```

`+0x38..+0x7B` is a union. Two records (the intro pair `DDAY_EVENT_A` /
`DDAY_EVENT_B`, `NFSU2_HASH_DDAY_EVENT_A` / `_B`) use it as a trigger list
counted by `+0x35`; the other 222 use it as up to five opponent slots counted by
`+0x7C`. No shipped record has both counts non-zero, so the non-zero count tells
you which arm is live. Ten drift races have neither (solo-scored).

`raceRewardType` (`+0x34`) is the most important byte in the record: it
decides which win counter a win feeds (section 4), and `== 2` is also what
makes a race a URL race for the map icon.

## 3. Availability: `offered[64]`

A race can be entered only if it is in **`offered[64]`**, an array of 64
race pointers at `NFSU2_OFFERED` (`Career+0x71C8`, `NFSU2_N_OFFERED`). The
marker gate `NFSU2_FN_FIND_RACE_FOR_MARKER` (0x00527780) walks the race table in
index order and returns the first race that sits on the marker **and** is in
`offered[]`. It tests nothing else - no stage, no unlock condition.

`offered[]` is not saved. `NFSU2_FN_REBUILD_OFFERED` (0x00527D30) rebuilds it
from scratch, from `NFSU2_CURRENT_STAGE` (`Career+0x7AF8`) and the progression
log. It runs through `NFSU2_FN_CAREER_REFRESH` after a race, on shop entry and
on profile load.

```mermaid
flowchart TD
    A[snapshot the old offered list<br/>zero offered 64, the 32-dword block<br/>and the 16 category counters] --> B{stage 0 and DDay<br/>gates not passed?<br/>or a DDay step pending}
    B -- yes --> Z[return: nothing offered]
    B -- no --> C{stage 5 and endgame race's<br/>prerequisite +0x10 finished<br/>but it is not?}
    C -- yes --> C1[offer that one race alone] --> Z2[return]
    C -- no --> D{stage 5's goal race finished?}
    D -- yes --> Z
    D -- no --> E[showcase offers: rows of 0x34A1B<br/>whose stageIndex == current]
    E --> F[KEEP: races from the old list with<br/>stageIndex == current and not finished<br/>SUV races only while driving an SUV]
    F --> G[REFILL groups 0..10 up to their quota<br/>random pick among non-hidden races<br/>stageIndex == current, not finished]
    G --> H[HIDDEN: isHidden races at current stage<br/>not finished, not offered<br/>until hiddenRaceCap, -1 = no cap]
    H --> I[URL: raceRewardType 2 at current stage<br/>not finished, not offered<br/>and unlock condition met]
```

The rules that matter in practice:

- **`stageIndex == currentStage` is the whole availability test.** Moving a
  race to another stage is one byte (`race+0x37`).
- **The refill is random.** Candidates are shuffled, so after a reload (which
  starts with an empty old list) a different subset can be offered. The quotas
  are the signed bytes `circuitQuota`..`suvQuota` of `nfsu2_stage_settings`
  (`+0x30..+0x37`); `-1` means unbounded. Groups 6..10 are sponsor races of the
  same five types, with a quota computed rather than stored.
- **Hidden races** (`race+0x7F` = 1, 33 rows) are admitted only by the hidden
  pass, never by the refill, and draw no map icon (`NFSU2_FN_RACE_ICON_GATE`,
  0x00532C20). The cap is `settings+0x41` (`NFSU2_O_STAGESET_HIDDEN_CAP`),
  shipped `-1, -1, 4, 8, 10, 10` for stages 0..5; `-1` skips the cap. Setting
  `+0x7F` does not grant a race - it moves it from the refill to the hidden
  pass. The game never writes `+0x7F`.
- **The career-over gate.** Once stage 5's goal race is finished, every rebuild
  returns before filling anything, so a completed save shows nothing.
- **Writing `offered[]` directly works until the next rebuild**, which wipes
  it.

### Modding limits

- The refill's candidate buffer is 32 entries on the stack with no bound
  check: more than 32 admissible races in one group at one stage overruns it.
  Shipped data peaks well below that.
- A full `offered[]` drops further additions silently, but the category
  counter was already bumped.
- The progression log (`NFSU2_LOG`, `NFSU2_N_LOG_MAX` = 384 entries of
  `nfsu2_log_entry`) is appended by `NFSU2_FN_LOG_FIND_OR_ADD` (0x00512F10) with
  no bound check; the proximity fields at `Career+0x8700` follow it directly.
  Retail uses about 276 entries.

### How to verify

- Debugger: break on `NFSU2_FN_REBUILD_OFFERED` (0x00527D30), step out, and
  dump 64 dwords at `NFSU2_OFFERED`. Every non-zero entry points at a race whose
  byte `+0x37` equals `[NFSU2_CURRENT_STAGE]`.
- In game: save, quit to the menu, reload the profile, open the map. The set of
  regular race icons at the current stage changes between reloads; URL races
  and the goal race do not.
- Write `-1` to the current stage settings' `+0x41`
  (`[NFSU2_STAGE_SETTINGS + stage*0x104] + 0x41`), then trigger a rebuild (finish
  any race): every unfinished hidden race of the stage enters `offered[]`.

## 4. Win counters and stage progression

Each of the 8 stages is an inline `nfsu2_career_stage` (`Career+0x72D8`,
stride `0x104`). When a race is won, `NFSU2_FN_ON_RACE_FINISHED` (0x00541420)
marks the log entry finished, pays out, and calls `NFSU2_FN_STAGE_ADD_RACE`
(0x00513390) on **the race's own stage** (`race+0x37`), which files the race
hash into one array by reward type:

| `raceRewardType` | array | slots | counted by |
|---|---|---|---|
| 3 regular (and not SUV) | `regularWins` `+0x00` | 35 | `NFSU2_FN_COUNT_REGULAR_WINS` |
| 1 sponsor | `sponsorWins` `+0x8C` | 4 | `NFSU2_FN_COUNT_SPONSOR_WINS` |
| 2 URL | `urlWins` `+0x9C` | 10 | `NFSU2_FN_COUNT_URL_WINS` |
| 0 (DDay pair), or 3 with `isSuvRace` | nowhere | - | - |

The arrays hold hashes, de-duplicated, and saturate silently. Every consumer
**counts** them (non-zero slots); nothing asks which races filled them. The
consumers are the URL unlock conditions, part unlocks, shop visibility,
sponsor availability, showcase offers and the opponent ramp - and they read the
**current** stage's arrays, while a win is filed under the race's own stage.
A race moved to another stage therefore credits a stage the player may not be
on.

Payout is skipped (but the race still counts) unless `Career+0xD26 != 0` and
`Career+0xD27 == 0`. A sponsor race (`+0x34 == 1`) pays the signed sponsor's
`bankPerSponsorRace` instead of `+0x30`.

### URL races and the unlock condition

The URL pass offers a reward-type-2 race when
`NFSU2_FN_IS_RACE_UNLOCK_COND_MET` (0x00513510) passes. `race+0x10` is read by
`race+0x0C`:

| `unlockCondType` | test (counts of the current stage) |
|---|---|
| 3 | `value >> 16` <= regular wins |
| 4 | required showcases done, and `(value >> 8) & 0xFF` <= regular, `(value >> 16) & 0xFF` <= sponsor, `value >> 24` <= URL wins |
| 0 | `value` is a race hash (used by the stage-5 short circuit) |

### The stage advance

`NFSU2_FN_STAGE_INCREMENT` (0x00532C60) runs after each finished race or
showcase and is the only path to `NFSU2_FN_SET_CURRENT_STAGE` (0x00528320):

```mermaid
stateDiagram-v2
    [*] --> Open: stage entered
    Open --> Open: race won, hash filed by reward type
    Open --> CheckGoal: race or showcase finished
    state CheckGoal <<choice>>
    CheckGoal --> GoalRule: settings.goalRace != 0
    CheckGoal --> AllRule: settings.goalRace == 0
    GoalRule --> Finished: goal race and required 0x34A16 rows finished
    GoalRule --> Open: otherwise
    AllRule --> Finished: every race with this stageIndex finished
    AllRule --> Open: otherwise
    Finished --> [*]: stage+0xFC = 1, currentStage += 1 if it was current
```

`NFSU2_FN_SET_CURRENT_STAGE` advances by exactly one, and only when the stage
that completed is the current one; completing any other stage marks it
finished and changes nothing else. The shipped settings table has six rows
(stages 0..5); stage 6 is the "career over" value and has no settings record.
The hidden pass of the rebuild reads `settings+0x41` without a null check, so
it is only the career-over gate (stage 5's goal finished) that keeps
`currentStage == 6` from dereferencing a null settings pointer. Do not advance
to 6 any other way.

The goal race (`nfsu2_stage_settings.goalRace`, `NFSU2_O_SETTINGS_GOALRACE`)
is in practice a URL race whose kind-4 condition is the stage's win targets,
so the counters gate the goal and the goal gates the advance. Stage 0's goal is
`NFSU2_STAGE0_GOAL_RACE` (`DDAY_EVENT_B`), finished by entering the crib.
Required showcases are tested in the progression log
(`NFSU2_FN_STAGE_REQ_DONE`), not in the 6-slot `showcases[]` array.

On a `goalRace == 0` stage, moving a race into the stage adds it to the
completion requirement.

### How to verify

- Debugger: before and after winning a regular race, read the stage block at
  `NFSU2_CAREER + 0x72D8 + race_stage*0x104`; one new hash appears in the first
  35 dwords and it equals the race's `+0x08`.
- Break on `NFSU2_FN_SET_CURRENT_STAGE` (0x00528320): it is hit when the goal
  race of the stage is won, with the finished stage's index as its argument;
  `[NFSU2_CURRENT_STAGE]` is one higher on return.
- In game: win a sponsor race; the regular-race count shown in the career
  stats does not move, the sponsor count does.

## 5. Sponsors and garage slots

`NFSU2_FN_SIGN_SPONSOR` (0x00532CF0) acts only if the current stage has no
signed sponsor (`stage+0xE8`), and then does three things: unlocks the next car
slot (`NFSU2_FN_UNLOCK_NEXT_CAR_SLOT`, clearing one `NFSU2_O_CARECAR_ISLOCKED`
byte), adds `signingBonus` (`sponsor+0x0C`) to the bank, and records the
sponsor. So each stage with sponsors grants one garage slot, up to
`NFSU2_N_CAREER_CAR_SLOTS` (5).

A sponsor slot is offered (`0x00500670`, `GetNumAvailableSponsors`) when
`settings.sponsors[i]` is set, `sponsorReqRegularWins[i]` <= the stage's
regular-win count (1 on every shipped slot), and the sponsor's
`requiredAvgReputation` <= the previous stage's average reputation per race.

### How to verify

- In game: sign a sponsor at a stage with an empty garage slot; the car lot
  then offers one more slot. Read `NFSU2_CARECAR_ISLOCKED_0 + i*NFSU2_CARECAR_STRIDE`
  before and after: exactly one byte goes from 1 to 0.
- Debugger: break on `NFSU2_FN_UNLOCK_NEXT_CAR_SLOT` (0x005284D0); its only
  caller is `NFSU2_FN_SIGN_SPONSOR`.

## 6. Opponent difficulty

`0x005322E0` (career race setup) copies `race+0x36` and `race+0x7D` to race
globals and calls `0x005260B0`, which builds one AI racer per opponent slot:

```mermaid
flowchart LR
    S[opponent slot] --> P{slot+0x02<br/>perf selector}
    P -- 0 --> L[literal level slot+0x03]
    P -- 1 --> M[match the player's car]
    P -- 2 --> N[no tuning]
    P -- 3 --> R[stage ramp]
    R --> RR["floor + (ceil-floor) * progress / rampLen<br/>stage = CURRENT stage<br/>progress = regular + URL + sponsor wins"]
    S --> K[skill = slot+0x08 + difficulty<br/>easy / medium / hard byte]
```

- The ramp is `0x005132E0` over `nfsu2_stage_settings.opponentPerfFloor`,
  `opponentPerfCeil` and `opponentPerfRampLen` (`+0x44`, `+0x48`, `+0x42`),
  evaluated on **the player's current stage**, not the race's. Shipped
  (floor..ceil): stage 0 `0..0`, 1 `0..1`, 2 `0..3`, 3 `3..4`, 4 `4..8`,
  5 `8..10`, in perf-rating units 0..10; it returns the ceiling once progress
  exceeds `rampLen`.
- Shipped slots use selector 1 at stages 0-1 and on SUV races, and 3
  everywhere else.
- The skill bytes and `dragAiScaleIdx` are per race; nothing derives them from
  the stage.

### How to verify

- Debugger: break on `0x005132E0` at race start; on return `st(0)` is the
  ramp value. With `regularWins` empty at stage 2 it equals `floor` (0.0); win
  races and it climbs toward `ceil`.
- Patch one opponent slot's `+0x02` to 0 and `+0x03` to 10 in memory before
  accepting the race: that opponent's car is fully upgraded regardless of stage.

## 7. Shops and part availability

**Shop on the map.** `NFSU2_FN_SHOULD_SHOW_SHOP` (0x00513110):

```mermaid
flowchart TD
    A{NFSU2_SHOW_ALL_HIDDEN_SHOPS set?} -- yes --> Y[shown]
    A -- no --> B{"currentStage < shop.stageIndex (+0x9D)?"}
    B -- yes --> N[hidden]
    B -- no --> C{isHiddenShop +0x51<br/>and its log entry shopVisible != 1?}
    C -- yes --> N
    C -- no --> D{condType +0x9C}
    D -- 0 --> Y
    D -- 1 --> E[race hash condValue finished]
    D -- "2 / 3 / 4" --> F["condValue <= URL / regular / sponsor<br/>wins of the shop's own stage"]
```

**Part availability.** `NFSU2_FN_UPGRADE_AVAILABLE` (0x00515360, `eax` = upgrade
id 1..86, `edi` = level) reads one row of the `0x34A1C` table: three 12-byte
level slots at `NFSU2_O_UPGRADE_SLOT1/2/3`, each with a price
(`NFSU2_O_UPGSLOT_PRICE`), a condition type byte at `NFSU2_O_UPGSLOT_TAG` and a
value at `NFSU2_O_UPGSLOT_VALUE`:

| type | condition |
|---|---|
| 1 | the shop whose hash is the value is shown on the map |
| 2 | low 16 bits <= **regular** wins of stage `value >> 16` |
| 3 | low 16 bits <= **URL** wins of that stage |
| 4 | low 16 bits <= **sponsor** wins of that stage |
| other | always available |

The shop condition and the part condition use the same numbers 2/3/4 for
different counters. `NFSU2_UNLOCK_ALL_THINGS` bypasses the gate.
The per-category list filter is `NFSU2_FN_PART_AVAILABLE`.

### How to verify

- Debugger: break on `NFSU2_FN_UPGRADE_AVAILABLE` while opening the
  performance shop; `eax` and `edi` are the id and level, `al` on return is the
  verdict.
- In game: a shop whose `stageIndex` is above the current stage is absent from
  the map; write 1 to the byte `NFSU2_SHOW_ALL_HIDDEN_SHOPS` and, after the map
  icons refresh (enter and leave any shop), it is drawn - this function tests the
  flag before any other clause.
