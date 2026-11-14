# Frontend (FEng)

This document covers how the menus work:

- the screen-controller and widget classes
- the screen registry and stack
- the message system
- the widget API and the `.fng` package format
- where a mod can hook in

Every address is for the pinned `SPEED2.EXE` (imagebase `0x400000`, no ASLR).
Everything here is static analysis; none of it was observed in a running
game. Unresolved items are marked **open**.

## 1. The object model

A **screen controller** (`FNGObject`) is one C++ object per open `.fng`
package and holds the logic. A **widget** (`UIElement`) is one node of the
package's visual tree and holds data only.

```mermaid
classDiagram
    class FNGObject {
        <<screen controller, CRT heap>>
        +0x00 dtor(bool)
        +0x04 Clone(bool)  stub
        +0x08 MessageHandler(msg, a2, a3, FNGInfo*)
        +0x0C 5-arg policy hook
    }
    class FNGInfo {
        <<live screen, 0x98>>
        +0x0C fngName
        +0x1C controlMask x4
        +0x4C rootUIElement
    }
    class UIElement {
        <<widget, 0x5C>>
        +0x04 nextSibling
        +0x10 hash
        +0x18 type
        +0x1C flags
        +0x24 textureHash
    }
    class UILabel {
        <<type 2, 0x78>>
        +0x60 langHash
        +0x64 customString
    }
    class UIContainer {
        <<type 5, 0x68>>
        +0x60 numChildren
        +0x64 root
    }
    class FEPackage {
        <<loaded package, 0x54>>
        +0x14 fngObject
        +0x18 fngInfo
        +0x20 fngData
    }
    UIElement <|-- UILabel
    UIElement <|-- UIContainer
    FEPackage --> FNGObject
    FEPackage --> FNGInfo
    FNGInfo --> UIElement : root of tree
    UIContainer --> UIElement : children
```

**Screen vtables.** There are 151 screen vtables, 4, 5, 6 or 7 slots wide
(95, 18, 1 and 37 tables respectively). Only slot +0x04
(`NFSU2_O_FNGVT_CLONE`) and slot +0x08 (`NFSU2_O_FNGVT_MESSAGE`) have an
established meaning.

- **Slot +0x04 is a stub.** In every screen vtable it holds
  `NFSU2_FN_FNGOBJECT_CLONE_STUB` (`0x0040D080`, `mov eax,[esp+4]; ret 4`).
- **Widgets have the real clone.** `NFSU2_FN_FEOBJECT_CLONE` (`0x005545D0`)
  allocates 0x5C bytes and copy-constructs. It sits in the same slot of
  `NFSU2_VTABLE_FEOBJECT_A` and `NFSU2_VTABLE_FEOBJECT_B`. So **widgets can be
  cloned, screens cannot**.
- **Two false hits.** The stub value occurs 153 times in `.rdata`. Two of
  those hits (`0x00784A4C`, `0x007A25C4`) are interior slots of unreferenced
  tables.
- **Slot +0x0C varies.** It holds `NFSU2_FN_RETURN0_POP5` in 63 of the 151
  tables, which is a plurality only: there are 21 distinct values.

**Widgets.** `nfsu2_ui_element` is the base:

| offset | holds |
|---|---|
| +0x18 | type: `NFSU2_UIELEM_TYPE_*`, where 2 is a label. `NFSU2_FN_FIND_LABEL_BY_HASH` refuses anything else. |
| +0x1C | flags: `NFSU2_UIELEM_F_*` |
| +0x10 | the widget's identity hash. A click on the widget arrives as this id. |

**Screens and control masks.** `nfsu2_fng_info` is the live screen. Its four
dwords from +0x1C are control masks:

- `NFSU2_FN_SET_CONTROL_MASK` writes the same value to all four.
- `NFSU2_FN_MAKE_CONTROL_MASK` maps a pad index to a one-hot bit (0→1, 1→2,
  2→4, 3→8).
- **When mask 0 is zero, every input message is dropped** (section 3).

### How to verify

- Run `python3 verify.py SPEED2.EXE --only code`. It checks the bytes at each
  `NFSU2_FN_*` cited here.
- Count `.rdata` dwords equal to `0x0040D080`. You should get 153.

## 2. Registry, stack and the screen API

**The registry.** `NFSU2_FNG_REGISTRY` holds 180 × `nfsu2_fng_data` rows of
0x1C bytes. Each row has a file name, a factory, a `HELP_*` language label and
a help-bar mask. There are only 137 packages in `FrontB`, so many rows have
no package there.

- **23 rows have a NULL factory.** `NFSU2_FN_CREATE_FNGOBJECT` refuses them
  at `NFSU2_SITE_FNGREG_NULL_CHECK`.
- **A row can be claimed in one call.** `NFSU2_FN_SET_FNG_INIT_HANDLER`
  (`0x0050B8E0`) takes `(name, factory)`. It matches the name without regard
  to case and writes the factory.
- **Dead rows.** `MU_QRTransmissionSelect.fng` (index 63) and
  `MU_PostRaceConfirm.fng` (index 116) have no controller and no package in
  any shipped bundle.
- **No appending.** The table cannot be appended to, because its end
  `NFSU2_FNG_REGISTRY_END` is also live data (`NFSU2_FENGPOOL_INDEX`).
  Growing it means moving it and patching the `NFSU2_SITE_FNGREG_*`
  immediates.

**Three collections.**

| collection | holds |
|---|---|
| `nfsu2_ui_data` at `NFSU2_UI_DATA` | The singleton. +0x08 hosts the message queue. +0x10 is a **circular sentinel** heading the screen stack, so a walk ends back at +0x10, not at NULL. |
| `NFSU2_LEVEL_SORTER_POOL` | The stack nodes (`nfsu2_level_sorter_entry`). There are 32 slots, so **32 open screens is the hard cap**. |
| `NFSU2_FE_PACKAGE_LIST` | The loaded packages (`nfsu2_fe_package`). A package can be loaded without being on the stack. |

```mermaid
sequenceDiagram
    participant M as caller
    participant A as NFSU2_FN_SHOW_FNG_BY_NAME
    participant U as NFSU2_FN_ADD_FNG
    participant R as registry row
    M->>A: ("UI_X.fng", mask)
    A->>U: (flags 0, name, anchor NULL, 0xFF, mask)
    U->>R: find by name, call factory → new FNGObject
    U->>U: take a level-sorter slot, renumber z
    A->>A: tail-jump NFSU2_FN_ADD_JOY_HANDLERS
    Note over U: NFSU2_FN_POP_PACKAGE later sends NFSU2_FEMSG_POPPED<br/>NFSU2_FN_SWITCH_PACKAGES sends NFSU2_FEMSG_SWITCHED_AWAY
```

**The screen API.**

- `NFSU2_FN_SHOW_FNG_BY_NAME` (`0x00555E80`) is `cdecl(name, mask)` and opens
  a screen in one call.
- `NFSU2_FN_SHOW_FNG_OVER` shows a screen over an anchor screen.
- `NFSU2_FN_ADD_FNG` is the underlying `thiscall(flags, name, anchor, mask,
  data)`. `flags & 6` picks the position: top, before the anchor, after the
  anchor, or after the last flagged node.
- `NFSU2_FN_GET_FNGINFO` (`0x0052CEF0`) maps a name to a live `FNGInfo*`.

⚠ **A name lookup reorders the package list.** `NFSU2_FN_FE_PACKAGE_TO_TOP`
(`0x0051BB70`) relinks the match at the head. It runs under
`NFSU2_FN_IS_FNG_LOADED`, `NFSU2_FN_SEND_MSG_TO_FNG` and
`NFSU2_FN_SEND_MSG_QUEUED`, so asking whether a screen is loaded has a side
effect. Do not rely on list order across those calls.

**Hashing.** Names are hashed by `NFSU2_FN_CIHASH`:

```text
h = 0xFFFFFFFF
for each c: if 'a' <= c <= 'z' then c -= 0x20;  h = h*0x21 + c
```

- The compares are signed, so bytes ≥ 0x80 are not folded.
- A NULL string returns `0xFFFFFFFF`.
- It agrees with `NFSU2_FN_CSHASH` only on names without lowercase letters.
- Examples: `cihash("UI_CareerCrib.fng")` = `0xC2F18417`, and
  `cihash("Header_text")` = `0x42ADB44C`.

`NFSU2_GAMEFLOW_STATE_NAMES` lists the ten `NFSU2_GFSTATE_*` names. None of
them is an online state.

### How to verify

- Read the 180 rows at `0x007F7DC8`. Exactly 23 should have +0x04 == 0.
- Break on `NFSU2_FN_FE_PACKAGE_TO_TOP` in any menu. It hits on every
  `IsFNGLoaded` call.

## 3. Messages

A message id is the `cihash` of a name. There are two ways to deliver one:

- **Synchronous:** the handler runs on the sender's stack.
- **Queued:** the message is drained later in the same frame.

```mermaid
sequenceDiagram
    participant S as sender
    participant BN as NFSU2_FN_BASE_NOTIFY
    participant H as screen vtable +0x08
    participant P as NFSU2_FN_UI_PUMP
    participant E as NFSU2_FN_UI_DELIVER_ELEMENT
    participant I as NFSU2_FN_FNG_SCRIPT_RUN
    S->>BN: SendMessageToFNG(msg, name)
    BN->>BN: textbox, control-mask, dismiss gates
    BN->>H: (msg, a2, 1, fngInfo)
    S->>P: SendUIMessageQueued(msg, name, payload) → queue
    alt route -1 or -5
        P->>BN: via the FNGInfo-matching walk
    else route 0, -2, -3, -4, or a UIElement*
        P->>E: package / element bindings
        E->>I: run the binding (opcode 1 re-queues)
    end
```

**`BaseNotify` is the entry point.** The senders call `NFSU2_FN_BASE_NOTIFY`
(`0x0055B5C0`) with ECX set to the screen. BaseNotify then calls the screen's
slot +0x08 at `0x0055BC75`.

- **Its callers.** It has 30 call sites in 28 functions, and no screen handler
  is among them.
- **Arg 3 is replaced.** When forwarding, BaseNotify passes the literal 1 as
  arg 3 (`0x0055BC6F`). A handler never sees the caller's arg 3.

**BaseNotify's gates, in order:**

1. A set byte at `0x00838521` zeroes the screen's four masks.
2. `NFSU2_FN_HANDLE_TEXTBOX` may swallow the message.
3. An input message (per `0x0050B2A0`) is dropped if any of these holds:
   - the input-block byte at +0x11 is set
   - the screen has no `FNGInfo`
   - mask 0 is zero
4. Some ids are handled in place:
   - `NFSU2_FEMSG_BACK_TO_MAIN` tears every screen down and reopens
     `UI_Main.fng`.
   - Pad_Button1 opens the PC messenger, when its login and dialog conditions
     hold.
   - Pad_Button4 opens context help (`0x00558AC0`).
   - `0xF764CBE7` (cihash `FENG_CHALLENGE_MSG`) accepts a buddy invite.
5. Button_Pressed, Pad_Accept and Pad_Back are swallowed when arg 3 is 3 and
   the help bar is still animating (`0x0050CF10`). Which caller passes 3 is
   **open**; every site read so far passes 0.

**Senders.**

| call | behaviour |
|---|---|
| `NFSU2_FN_SEND_MSG_TO_FNG` (`0x0055DDA0`) | `cdecl(msg, fngName)`, 208 callers, synchronous. `NFSU2_FN_SEND_MSG_THIS` is its `thiscall` twin. |
| `NFSU2_FN_BROADCAST_MSG` → `NFSU2_FN_SEND_MSG_ALL` | Copies up to 32 live packages into a stack array, then re-tests each before calling it. Unregistering during a broadcast is safe. **The 33rd and later packages get nothing.** |
| `NFSU2_FN_SEND_MSG_QUEUED` (`0x0051CDF0`) | `cdecl(msg, fngName, payload)`: **three** arguments, route -1. It has four silent no-op exits. |
| `NFSU2_FN_QUEUE_UI_MESSAGE` (`0x0051AA20`) | The primitive, `thiscall(host, msg, param, FNGInfo*, target, payload)`. A queued message whose package unloads first is deleted. |

**The queue.** There is one queue, at `NFSU2_O_UIHOST_MSG_QUEUE` (+0x4114) on
the object at `NFSU2_UI_DATA`+0x08. A `UIMessage` is 0x20 bytes and its
vtable is `NFSU2_VTABLE_UIMESSAGE`.

| offset | field |
|---|---|
| +0x04 / +0x08 | Links, poisoned with `0xABADCAFE` when unlinked |
| +0x0C | `NFSU2_O_UIMSG_PARAM` |
| +0x10 | `NFSU2_O_UIMSG_TARGET`, the route |
| +0x14 | `NFSU2_O_UIMSG_ORIGIN` |
| +0x18 | `NFSU2_O_UIMSG_MSG` |
| +0x1C | `NFSU2_O_UIMSG_PAYLOAD` |

`NFSU2_FN_UI_PUMP` drains the queue to empty. At `0x00542019` it switches on
+0x10:

| +0x10 | delivered to |
|---|---|
| 0 | every package: bindings and element subscriptions |
| -1 | `0x0055DD50`, UIData vtable +0x18. It handles enable-inputs `0x7E4D1288` and disable-inputs `0x05922615`; anything else goes through `0x0055DCE0` to BaseNotify. |
| -2 / -3 / -4 | all packages' bindings / `msg->fng`'s bindings / find `msg->fng`, then as 0 |
| -5 | `0x0052CDC0`, UIData vtable +0x1C, then the twin walk `0x0052CC90` to BaseNotify |
| -6 | `0x59BED120` sets the input-enable byte, `0x5D4CE32D` clears it |
| other | a `UIElement*`, passed to `NFSU2_FN_UI_DELIVER_ELEMENT` |

**When the queue drains.** The pump has five call sites: two in the pad
producer `0x0054D4B0`, one in the mouse producer `0x0054E020`, and two in
`0x00558C00`. All of them run each frame under `NFSU2_FN_FE_TICK`.

- **The queue is a re-entrancy guard, not a delay.**
- **Each pad input is posted twice:** to the root element, and with route -5.
- **The tick broadcasts two ids itself.** `0xC98356BA` goes out every frame
  (`0x005663CB`; 88 handlers test it). `0x9803F6E2` goes out when the mouse
  is active (`0x005663EA`; 46 handlers).

**Script bindings.** `PkgR` (per package), `MsgR` (per widget) and `Targ`
(element subscriptions) are parsed into records. Each record has a count at
+0x10 and 12-byte `{Ri, Ru, Rt}` entries at +0x14.

- **The interpreter.** `NFSU2_FN_FNG_SCRIPT_RUN` (`0x0052C7C0`) runs the
  records.
- **Opcodes.** `Ri` is the opcode. The interpreter tests for 0 to 3, 0x100 to
  0x108, 0x200 to 0x204, 0x2C0 and up, 0x300, 0x301 and 0x500. Opcode 1
  re-queues at `0x0052C851`.
- **What each opcode means is open.**
- **Bindings do not limit a handler.** Any of the 208 `SendMessageToFNG`
  sites can deliver any id.
- **A BaseNotify hook misses interpreted routes.**

**Ids.** Message ids share one hash space with widget names, animation names
and language labels. The size of the message namespace is **open**:

- 426 candidate immediates (compared *or* pushed) occur in the handlers.
- 198 of those reverse to a name.
- A compare-only harvest keeps about 200 real ids, of which about 60 are
  named.

| group | ids |
|---|---|
| pad | Accept `0x406415E3`, Back `0x911AB364`, Up `0x72619778`, Down `0x911C0A4B`, Left `0x9120409E`, Right `0xB5971BF1`, Start `0xB5AF2461`, Button0..4 `0xC519BFBF`..`0xC519BFC3` |
| lifecycle | Button_Pressed `0x0C407210` (`NFSU2_MSG_UI_ACCEPT`), Init_Complete `0x35F8620B`, Exit_Complete `0xE1FDE1D1` |
| manager | `NFSU2_FEMSG_POPPED`, `NFSU2_FEMSG_SWITCHED_AWAY`, `NFSU2_FEMSG_BACK_TO_MAIN`, `NFSU2_FEMSG_ITEM_SELECTED` |

- **Dialog answers.** A dialog's answer arrives as its label hash, for
  example `NFSU2_LABEL_NOT_ENOUGH_MONEY`.
- ⚠ **Not a message: `NFSU2_FNG_ANIM_FORWARD`** (`0xDE6EFF34`). It is pushed
  89 times and compared 0 times. Every push goes to `0x00537C60` or
  `NFSU2_FN_IS_SCRIPT_RUNNING`.
- ⚠ **Not hashes: `0x11111111` and `0x22222222`.** The options screens
  synthesise them as two-button dialog answers.
- ⚠ **`FEPad_*` is not `Pad_*`.** The joy-event names (table `0x007F91C8`)
  are a separate vocabulary, and `cihash("FEPad_Up")` is not Pad_Up.

### How to verify

- Disassemble at `0x0055BC6F`. You should see `push 0x1`, then
  `call [eax+0x8]`.
- Search for `0xDE6EFF34`. You should get 89 `push` and 0 `cmp`.
- Break on `NFSU2_FN_UI_PUMP` in any menu. `[esi+0x10]` holds the route of
  each message.

## 4. Widgets: reading and writing

Every setter ORs `NFSU2_UIELEM_F_DIRTY` into +0x1C, and the FE tick picks the
change up next frame. **No refresh call is needed.** The by-name calls are
`cdecl(fngName, elementHash, …)`.

| what | calls |
|---|---|
| label from a language label | `NFSU2_FN_SET_LABEL_LANG`, `NFSU2_FN_SET_LABEL_LANG_H`, `NFSU2_FN_SET_LABEL_LANG_N` |
| label from **any runtime string** | `NFSU2_FN_SET_LABEL_FMT`, `NFSU2_FN_SET_LABEL_FMT_H` (`0x00537B80`), `NFSU2_FN_SET_LABEL_FMT_SHOW`, `NFSU2_FN_UILABEL_SETSTRING` |
| texture / visibility | `NFSU2_FN_SET_TEXTURE*`; `NFSU2_FN_SHOW_ELEMENT` and `NFSU2_FN_HIDE_ELEMENT`, plus their `_BY_NAME` and `_BY_HASH` variants |
| position, colour, animation | `NFSU2_FN_FE_SET_CENTER`, `NFSU2_FN_FE_SET_COLOR`, `NFSU2_FN_SET_ANIM_BY_NAME`, `NFSU2_FN_SET_ANIM_H_NAME`, `NFSU2_FN_IS_ANIM_ONGOING` |
| geometry | `NFSU2_FN_GET_ELEM_RECT`, `NFSU2_FN_IS_POINT_IN_ELEM` |
| modal dialog | `NFSU2_FN_SHOW_DIALOG` and 13 typed wrappers |

- **Writing the same text is a no-op.** `NFSU2_FN_SET_LABEL_LANG` skips the
  dirty bit when the hash is unchanged (`0x0050C919`).
  `NFSU2_FN_UILABEL_SETSTRING` skips it when a text checksum is unchanged.
  To test a refresh, alternate two different strings.
- **Language-table edits do not refresh.** Rewriting a string in the language
  table marks nothing dirty.
- ⚠ **The formatted setter writes its NUL one byte early.**
  `NFSU2_FN_SET_LABEL_FMT` formats into `NFSU2_FE_SCRATCH` (1 KB) and sets
  `NFSU2_UIELEM_F_CUSTOM_TEXT` itself. Its terminator goes to
  `0x00864217 + [label+0x68]`, one byte below where it should.
- **The texture hash function is open.** The key at +0x24 is a hash of the
  texture name. The only witness found so far is upper-case, and cihash and
  cshash agree on those.
- **The canvas size can change.** The stock canvas is `NFSU2_FE_CANVAS_W` ×
  `NFSU2_FE_CANVAS_H`, centred on the origin. Widescreen patches rewrite the
  width floats at `0x00797D50` and `0x00797D58`, and patch the X store at
  `0x0051D655` inside `NFSU2_FN_FE_GET_CENTER`. Read the width at run time.

**Enumerating a screen.** `NFSU2_FN_VISIT_UI` is a `thiscall` on an
`FNGInfo`. It takes a two-dword visitor whose vtable[1] is a callback.

- It starts at +0x4C.
- It stops when the callback returns 0.
- It recurses into `UIContainer+0x64`.
- It follows +0x04 to the next sibling.

`NFSU2_FN_VISITOR_BY_HASH` is a stock visitor.

### How to verify

With the crib screen up, call
`NFSU2_FN_SET_LABEL_FMT_H("UI_CareerCrib.fng", 0x42ADB44C, "%d", 1)`. The
header changes on the next frame, with no re-show. A breakpoint at
`0x0054D0A3` (`test [ebp+0x1C],0x400000`) hits for that label.

## 5. The package format

**The section.** A screen is one BinSection, either `NFSU2_BIN_FNG_RAW` or
`NFSU2_BIN_FNG_COMPRESSED`.

- **The compressed body.** It is `{u32 cihash(name); JDLZ-or-HUFF block}`.
- **Load and unload.** `NFSU2_FN_LOAD_FNG_SECTION` and
  `NFSU2_FN_UNLOAD_FNG_SECTION` handle it. They are index 25 of
  `NFSU2_BINSECTION_LOAD_TABLE`.
- **How the loader is reached.** It has no direct caller.
  `NFSU2_FN_LOAD_BINSECTION` reaches it only through a fallback scan.
- **Padding.** A section magic of 0 is padding to skip, not a terminator.

```text
FEng (NFSU2_MAGIC_FENG)  PkHd   version >= 0x20000, 4 counts, name at body+0x28
  4CCs; high bit of      TypS   ResL{ RsNm names, RsRq 24-byte requests }
  4th char = container   ObjL{ Butn, FObj{ ObjD, Scrp, MsgR } }   PkgR   Targ
field stream: { char tag[2]; u16 size; u8 data[size] }   stride = size + 4
```

**Inside `ObjD`.**

- Every `ObjD` has `Ot` (type), `Oh` (name hash), `OP` and `SA`.
- `SA` is 84 bytes when `Ot` is 1 and 68 bytes when it is 2 or 5.
- Labels add a six-tag text group.
- **The tag set is counted, not decoded.**

**The parsers** are `NFSU2_FN_PARSE_RESL`, `NFSU2_FN_PARSE_OBJL`,
`NFSU2_FN_PARSE_TARG`, `NFSU2_FN_PARSE_PKGR` and `NFSU2_FN_PARSE_TYPS`.

**JDLZ**, as implemented by `NFSU2_FN_JDLZ_DECOMPRESS`:

```text
'JDLZ', u8 ver=2, +0x08 u32 usize, +0x0C u32 csize, +0x10 flagA, +0x11 flagB, tokens at +0x12
while remaining > 0:
  flagA&1: 2-byte match
      flagB&1: len = ((b0&0xF0)<<4 | b1) + 3,   dist = (b0&0x0F) + 1
      else:    dist = ((b0&0xE0)<<3 | b1) + 0x11, len = (b0&0x1F) + 3
      flagB >>= 1
  else: literal, written (and input advanced) only while output < usize
  flagA >>= 1; a flag that reaches 1 reloads as (next byte | 0x100)
```

Without the output bound, the loop emits `usize + 1` bytes.

**HUFF.** `NFSU2_FN_HUFF_DECOMPRESS` is **not decoded**. It is used by six
packages, all loading-screen or movie screens:

- `LS_BlankMovie`
- `LS_EAlogo`
- `LS_THXMovie`
- `PC_ContextHelp`
- `UI_OL_Disconnect_BG`
- `UI_Trailers`

**Where screens live.**

- **The menus.** `FRONTEND/FrontB.lzc` holds 137 packages.
- **Everything else.** Another 99 entries are spread over eight `GLOBAL/`
  bundles (`InGameCommon.lzc` 27, `GlobalB.lzc` 19, the four race-mode
  `InGame*.bun` 13 to 14 each, and others). 69 of those names do not appear
  in `FrontB`.
- **In-game screens are among them.** That includes every in-game dialog,
  pause, the HUDs, post-race and tuning.

**Memory.** `NFSU2_POOL_FENG` is created with 400 KB, but no allocation ever
selects pool index 2. Frontend objects are allocated through
`NFSU2_FN_CRT_MALLOC` or from Main Pool instead.

### How to verify

- Decompress `FrontB.lzc`. It goes from 1,750,771 to exactly 5,969,360 bytes.
  `GlobalB.lzc` gives 8,008,064 and `InGameCommon.lzc` 1,595,640.
- In every `0x30210` package, the stored hash equals cihash of the `PkHd`
  name. That holds for 230 of 230.

## 6. Hooking and extending

| target | mechanism | sees |
|---|---|---|
| screen vtable + `NFSU2_O_FNGVT_MESSAGE` | an `.rdata` dword | one screen, **after** BaseNotify's gates |
| `NFSU2_FN_BASE_NOTIFY` | 5-byte detour | every C++ delivery, before the gates. It misses the interpreted routes. |
| `NFSU2_FN_UI_PUMP` | 5-byte detour | every queued message, with its route |
| `NFSU2_SITE_PACKAGE_STARTUP` (`0x005557D4`) | `call rel32` swap | a built, not-yet-shown package: the place to clone widgets |
| `NFSU2_FN_LOAD_FNG_SECTION`, `NFSU2_FN_CREATE_FNGOBJECT`, `NFSU2_FN_FE_TICK` | detour | package load, controller creation, the per-frame tick |

**Rules for hooking.**

- **Chain, never replace.** At least one published mod patches
  `NFSU2_MAPSCREEN_VTABLE`+`NFSU2_O_MSVT_NOTIFY`, so read the current value
  first.
- **Patch the slot, not the function.** The null handler `0x0050D290` is
  `ret 0x10` and leaves EAX undefined. It serves five vtables, through the
  slots `0x0078F768`, `0x0078FE20`, `0x00790F80`, `0x007918B0` and
  `0x0079C950`.
- **One hook can cover the option-list screens.** Sixteen of them chain to a
  shared base handler, `0x00556020` (vtable `0x00795CDC`, base constructor
  `0x00552780`). That class's name is **open**.
- ⚠ **Do not replace `NFSU2_FN_FE_DEBUG_PRINT` (`0x0050D510`) with a
  logger.** It is `xor eax,eax; ret`:
  - It has 97 call sites still passing the developers' trace.
  - The same body is the "return 0" of **143 vtable slots**.
  - `NFSU2_FN_SEND_MSG_QUEUED` keeps the package name in ECX across the call
    (`0x0051CDF0` → `0x0051CE00` → `0x0051CE19`).

  Hook the call sites instead, or write a replacement that preserves ECX and
  returns 0.

**Adding a widget by cloning a donor:**

1. At `NFSU2_SITE_PACKAGE_STARTUP`, find the donor with
   `NFSU2_FN_FIND_ELEM_BY_HASH`.
2. Call the donor's vtable +0x04.
3. Set the clone's +0x10 (hash) and +0x2C (position).
4. Link it with `NFSU2_FN_LIST_ADD_AFTER`.
5. Call `NFSU2_FN_CONNECT_RESOURCES`.

The game does the same thing in `NFSU2_FN_CREATE_OPTION_ROWS`. Creating a
widget without a donor has not been demonstrated.

**Adding a screen.**

1. Call `NFSU2_FN_SET_FNG_INIT_HANDLER("MU_PostRaceConfirm.fng", factory)`.
   The factory returns a heap object whose first dword is a vtable, and slot
   +0x08 of that vtable is your handler.
2. Call `NFSU2_FN_SHOW_FNG_BY_NAME`.
3. A package with that name must be loadable, either as a loose override or
   as a bundle section.

**Open** until run.

### How to verify

- Count `.rdata` dwords equal to `0x0050D510`. You should get 143.
- Disassemble `0x0051CDF0`..`0x0051CE47` and watch ECX from entry to the
  push after the stub call.

## Open questions

- The meaning of the interpreter opcodes `Ri`, and of `Ru` and `Rt`.
- The exact size of the message namespace, and the roughly 140 unnamed ids.
- HUFF.
- The `RsRq` keys of `.tga` and `.ffn` resources. They are not cihash or
  cshash of the name.
- The reader of registry +0x14.
- Which caller passes arg3 = 3 to BaseNotify.
- Whether the texture key is cihash or cshash.
