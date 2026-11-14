# ADDRESSES - SPEED2.EXE lookup tables

**GENERATED from `nfsu2.h` - do not edit.** Every address is a virtual address in the binary with SHA-256 `f9dd86c054878ce6276beb07c1fd61874f7a1e4bf1f241b084c65b73e24168a7`; run `verify.py` against yours first.

Tags: **used** = read, written, called or hooked by working mod code; **observed** = seen in a running game; **static** = code reading only. 316 used, 177 observed, 1422 static.

Contents: [Functions](#functions), [Instruction sites](#instruction-sites), [Data](#data), [Strings](#strings), [String hashes](#string-hashes), [Structures](#structures).

## Functions

674 entries.

| address | name | tag | note |
|---|---|---|---|
| `0x00408FB0` | `NFSU2_FN_JUNCTION_QUEUE` | static | the waiting cars |
| `0x00409110` | `NFSU2_FN_JUNCTION_UPDATE` | static | per frame, slot[] |
| `0x0040D080` | `NFSU2_FN_FNGOBJECT_CLONE_STUB` | used | mov eax,[esp+4]; ret 4: the stub |
| `0x00410800` | `NFSU2_FN_JUNCTION_EDGE_DISTANCE` | static | a car to the crossing road's edge |
| `0x00410AE0` | `NFSU2_FN_JUNCTION_OTHER_POINT` | static | the other road's crossing point |
| `0x00415130` | `NFSU2_FN_ROAD_POINT_AHEAD` | static | road point a distance ahead along links; dead (type 7) links not followed |
| `0x00418620` | `NFSU2_FN_AI_FORK` | static | link forkRoad[] |
| `0x0041EC20` | `NFSU2_FN_AI_PATH_EXTEND` | static | offers each link to the goal object's vtable +0x44 |
| `0x0042A5E0` | `NFSU2_FN_RIVAL_PLACER` | static | parks one rival per pass ahead of the player; no barrier, region or stage test |
| `0x0042EDF0` | `NFSU2_FN_RIVAL_ROAM_STATE` | static | roaming-rival state machine; state 3 runs the placer |
| `0x0042FC60` | `NFSU2_FN_NIS_LINE_ANCHOR` | static | Nis_GetLineAnchor: start/finish line record, heading + 0x4000 |
| `0x004305D0` | `NFSU2_FN_INTRO_NIS_ARM` | static | arms the opening scene: [0x00827EE8] = 1 |
| `0x00431930` | `NFSU2_FN_NIS_KEY_ANCHOR` | static | TrackPos record by hash: the override key, else the NIS enter/exit hash; heading - 0x4000 |
| `0x00431990` | `NFSU2_FN_NIS_SCENE_MATRICES` | static | builds the three scene matrices from the anchor arguments |
| `0x00436840` | `NFSU2_FN_NIS_SELECT_SCENE` | static | picks a scene by category 0..4; case 4 can return the intro hash |
| `0x00437270` | `NFSU2_FN_NIS_SCENE_ANCHOR` | static | selects the category-4 scene and hands its anchor x,y to 0x005D5FD0 |
| `0x00438CA0` | `NFSU2_FN_WORLD_ANIM_MESSAGE` | static | world-anim message delivery; door control goes to instances keyed by marker hash |
| `0x0043B000` | `NFSU2_FN_NIS_SCENE_START` | static | scene start: descriptor +0x18 picks the anchor, matrices to inst +0x60/+0xA0/+0xE0 |
| `0x0043BD50` | `NFSU2_FN_DEBUG_BREAK` | static | int3; ret: called for an unknown chunk magic |
| `0x0043C0B0` | `NFSU2_FN_REGISTER_HANDLER` | static | registers a bin section handler in the map |
| `0x0043C100` | `NFSU2_FN_FIND_HANDLER` | static | FindBinSectionHandler |
| `0x0043D410` | `NFSU2_FN_POS_IN_AABB2D` | static | 2-D point-in-box test (X/Y only, no Z) |
| `0x0043D890` | `NFSU2_FN_POS_IN_POLYGON` | static | 2-D crossing-number point-in-convex-polygon test |
| `0x0043DB50` | `NFSU2_FN_CSHASH` | static | string hash function used for career names |
| `0x0043DBB0` | `NFSU2_FN_STRLEN_NULLCHECK` | static | strlen helper that tolerates a null pointer |
| `0x0043DCC0` | `NFSU2_FN_STRCMP_NOCASE` | static | what the registry, the level sorter and the pool selector all match on |
| `0x0043FEF0` | `NFSU2_FN_POOL_INTEGRITY` | static | walks both lists and asserts both guards |
| `0x00440090` | `NFSU2_FN_POOL_ADDBLOCK` | static | (id, block, size) |
| `0x00440330` | `NFSU2_FN_CREATE_POOL` | static | (id, block, size, name); NO bound check |
| `0x00440390` | `NFSU2_FN_POOL_ALLOC_TAGGED` | static | the tag & 7 site |
| `0x00440540` | `NFSU2_FN_POOL_FREE_PUBLIC` | static | hdr = p - 0x14 |
| `0x00440820` | `NFSU2_FN_POOL_ALLOC` | static | SomeAllocWrapper |
| `0x00440B40` | `NFSU2_FN_ALLOC_SLOTPOOL` | static | writes the header |
| `0x00440DF0` | `NFSU2_FN_CREATE_SLOTPOOL` | static | creates a fixed-size slot pool |
| `0x00447A30` | `NFSU2_FN_ICE_KEY_VECTOR` | static | a key's vector i (eye A, eye B, look A, look B) as x, y, z |
| `0x00448F50` | `NFSU2_FN_ICE_KEY_SPACE` | static | camera key to world: space 1 = world, 3 = scene matrix, 0/2 = car-relative |
| `0x0044A620` | `NFSU2_FN_ICE_REGISTER_GROUP` | static | registers a scene hash in a class (256 / 3000 / 100 slots) |
| `0x0044A6C0` | `NFSU2_FN_ICE_LOAD_GROUPS` | static | loads one ICE container: registers each group, links its tracks |
| `0x004580E0` | `NFSU2_FN_TRAX_PLAY_SHIM` | static | two-argument shim that plays a Trax track |
| `0x00458520` | `NFSU2_FN_AUDIO_PLAY_ID` | static | SoundEffectSystem:: PlaySound?; the demux |
| `0x004585A0` | `NFSU2_FN_AUDIO_MGR_CTOR` | static | audio manager constructor; object is 0xEC bytes |
| `0x004587A0` | `NFSU2_FN_MIX_BIND_ALL` | static | once per scene |
| `0x00459240` | `NFSU2_FN_CAR_AUDIO_INDEX` | static | switch mapping car type index to audio car index |
| `0x004678C0` | `NFSU2_FN_MIXER_POOLS` | static | creates the seven |
| `0x004690E0` | `NFSU2_FN_CAR_AUDIO_FOR` | static | makes Car+0x968, NFSU2_AUDIO_ENABLED only |
| `0x004691C0` | `NFSU2_FN_AUDIO_DEBUG_PRINT` | static | DebugPrint4691C0 |
| `0x0046B330` | `NFSU2_FN_AUDIO_POSMAPS` | static | reads Ambience and Volumes into the audio listener |
| `0x0046B6F0` | `NFSU2_FN_TRAX_PICK` | static | picks the next EA Trax track |
| `0x0046BAA0` | `NFSU2_FN_TRAX_WRITE_MASKS` | static | writes the jukebox selection masks |
| `0x00476BD0` | `NFSU2_FN_AI_ENGINE_PICK` | static | picks an engine sound for AI and traffic cars |
| `0x00479220` | `NFSU2_FN_TRAX_REBUILD_MASKS` | static | rebuilds selection masks from the choice array |
| `0x0047AF90` | `NFSU2_FN_TRAX_PLAY_INDEX` | static | thiscall(idx) on the music object: bounds-check, stop, play, retitle |
| `0x0047B080` | `NFSU2_FN_MUSIC_TICK` | static | branches on the manager's +0x90 |
| `0x0047B660` | `NFSU2_FN_MUS_OPEN` | static | opens the music (.mus) stream file |
| `0x0047C6D0` | `NFSU2_FN_REVERB_POSMAP` | static | reads Reverb: preset, else 9 in game, 0 in the frontend |
| `0x00483B40` | `NFSU2_FN_AUDIO_TICK` | static | the per-frame update |
| `0x004859B0` | `NFSU2_FN_AUDIO_SETUP` | static | pool + manager |
| `0x00485A50` | `NFSU2_FN_MPF_LOAD` | static | allocates filesize + 0x400 |
| `0x00486510` | `NFSU2_FN_EVENT_SYS_LOAD` | static | six .csi tables |
| `0x00486650` | `NFSU2_FN_FE_BANKS_LOAD` | static | the frontend banks |
| `0x00488BC0` | `NFSU2_FN_BSEARCH_U32` | static | (key, base, n, keyOffset, stride) |
| `0x00488F10` | `NFSU2_FN_SEAM_NORMALS_CAR` | static | parts with +0x84 |
| `0x00488FF0` | `NFSU2_FN_SEAM_NORMALS_APPLY` | static | per 0x134019 record |
| `0x00489200` | `NFSU2_FN_SEAM_NORMALS_MERGE` | static | 0x134018 by key |
| `0x004893A0` | `NFSU2_FN_LIGHT_CONTRIB` | static | <= 10 lights a call |
| `0x0048BC00` | `NFSU2_FN_EMITTER_DEF_BY_HASH` | static | links an emitter record to its definition by hash |
| `0x0048CD60` | `NFSU2_FN_FRAME_SCRATCH_INIT` | static | allocates the two per-frame scratch buffers from the CRT heap |
| `0x0048CF90` | `NFSU2_FN_STREAM_ENTRY_READ` | static | expands, hands over |
| `0x0048D100` | `NFSU2_FN_STREAM_READ_ENTRY` | static | queues the read |
| `0x0048D910` | `NFSU2_FN_GEOMETRY_LOAD` | static | links the body in |
| `0x0048DA00` | `NFSU2_FN_SOLID_FILE_LOADED` | static | list +0x78 / +0x0C |
| `0x0048E070` | `NFSU2_FN_LOAD_LIGHT_PACKS` | static | loads 0x80135000 / 0x80135100 / 0x135200 |
| `0x0048E3D0` | `NFSU2_FN_LIGHTS_NEAR` | static | one caller 0x0048ED60 |
| `0x00491C70` | `NFSU2_FN_EMITTER_LOAD` | static | chunk loader for emitter records 0x35020 and definitions 0x35021 |
| `0x00491D50` | `NFSU2_FN_EMITTER_UNLOAD` | static | the unload twin of the emitter chunk loader |
| `0x00493BB0` | `NFSU2_FN_PARSE_SOLID` | static | parses one 0x80134010 |
| `0x00494060` | `NFSU2_FN_LOAD_SOLID_LIST` | static | loads 0x80134000 |
| `0x00494380` | `NFSU2_FN_TPK_PARSE` | static | parses a texture pack; info stride 124 |
| `0x00494500` | `NFSU2_FN_TPK_STREAM_HEADER` | static | index, count |
| `0x00494A50` | `NFSU2_FN_TPK_FIXUP` | static | offsets -> pointers |
| `0x00494C10` | `NFSU2_FN_TPK_PACKED_LOADED` | static | (buffer, entry) |
| `0x00495240` | `NFSU2_FN_GET_CAR_COLLECTION` | static | returns profileData+0x3C0+player*0xAB4C, the car collection |
| `0x00495400` | `NFSU2_FN_SET_TEXTURE_BY_NAME` | static | sets a widget texture by screen and element name |
| `0x00495430` | `NFSU2_FN_SET_TEXTURE_BY_HASH` | static | sets a widget texture by screen and element hash |
| `0x00495460` | `NFSU2_FN_SET_LABEL_LANG_H` | static | (fng, elemHash, lang) |
| `0x00495490` | `NFSU2_FN_SET_LABEL_LANG_N` | static | (fng, elemName, lang) |
| `0x004954C0` | `NFSU2_FN_HIDE_BY_NAME` | static | hides a widget by screen name and element name |
| `0x004954E0` | `NFSU2_FN_HIDE_BY_HASH` | static | hides a widget by screen name and element hash |
| `0x00495500` | `NFSU2_FN_SHOW_BY_NAME` | static | shows a widget by screen name and element name |
| `0x00495520` | `NFSU2_FN_SHOW_BY_HASH` | static | shows a widget by screen name and element hash |
| `0x00495D30` | `NFSU2_FN_SPONSOR_SELECT` | static | sponsor select screen; icon = cshash("DECAL_ICON_<name>") |
| `0x00495F70` | `NFSU2_FN_COUNT_FREE_SLOTS` | static | >+0x78 unlocked, ->+0x74 unlocked AND empty |
| `0x00495FD0` | `NFSU2_FN_FIRST_FREE_SLOT` | static | first !locked !bought |
| `0x00496050` | `NFSU2_FN_BUY_CAR` | static | BuyCar(slotHash,stock), tail-jmps to the next |
| `0x004965F0` | `NFSU2_FN_CATEGORY_TO_SPRITE` | static | cat -> table index |
| `0x00496A40` | `NFSU2_FN_WORLDMAP_ICON_UPD` | static | the DATA_D_%d overlay site |
| `0x00499470` | `NFSU2_FN_SHOP_ENTER_ENTRY` | observed | calls OnShopEnter then loads the shop front end |
| `0x00499640` | `NFSU2_FN_SHOP_DIALOG_ACCEPT` | observed | the shop dialog accept arm: reads the active shop and calls shop enter; one caller |
| `0x004A90F0` | `NFSU2_FN_LSSPLASH_CTOR` | static | turns the sniffer ON |
| `0x004A92B0` | `NFSU2_FN_LSSPLASH_DTOR` | static | splash screen destructor; turns the cheat sniffer off |
| `0x004A9C40` | `NFSU2_FN_SAVE_DIR_NONEMPTY` | static | stdcall, ret 8 |
| `0x004A9E70` | `NFSU2_FN_REGION_MSG_UPDATE` | static | thiscall(widget, C), ret 4; 1 caller |
| `0x004AC460` | `NFSU2_FN_ICON_RECORD_UPD` | static | icon record update pass; applies the sponsor mark |
| `0x004AEDE0` | `NFSU2_FN_LAN_MENU_ENTRY` | static | sets LAN, then opens UI_PC_LAN_ServerSelect.fng |
| `0x004AFF40` | `NFSU2_FN_IS_IN_AVAIL_LIST` | static | membership test |
| `0x004B9690` | `NFSU2_FN_LOGIN_FLOW_NEXT` | static | ContinueToNextFNG |
| `0x004C53D0` | `NFSU2_FN_PSA_MOVIE_MSG` | static | LSPSAMovieFNGObject:: MessageHandler; reads +5 at 0x004C53F7 |
| `0x004CB7C0` | `NFSU2_FN_DESTROY_OPTION_ROWS` | static | destroys the runtime-created option rows |
| `0x004DBA50` | `NFSU2_FN_CREATE_OPTION_ROWS` | static | the engine's OWN runtime widget creation, from a template row |
| `0x004DF9C0` | `NFSU2_FN_CARLOT_BROWSE` | static | its only caller |
| `0x004E0160` | `NFSU2_FN_CARLOT_OWN_BROWSE` | static | the ONLY consumer of isLocked outside the two counters and the save |
| `0x004E22E0` | `NFSU2_FN_CARSELECT_BROWSE` | static | reads hasCarBought only |
| `0x004E3960` | `NFSU2_FN_LOGIN_FLOW_CTOR` | static | OL836370::ctor |
| `0x004E4320` | `NFSU2_FN_OL_GAMEROOM_CTOR` | static | online game room screen constructor; object ~0x11C4 bytes |
| `0x004E4A30` | `NFSU2_FN_OL_GAMEROOM_MSG` | static | online game room screen message handler |
| `0x004EC8C0` | `NFSU2_FN_MINIMAP_ICON_ADD` | static | create pass; NO +0x34 test |
| `0x004EC950` | `NFSU2_FN_MINIMAP_BUILD` | static | builds minimap icons; gates on races only |
| `0x004ED9E0` | `NFSU2_FN_CARLOT_MSG` | static | the car lot, one FNG |
| `0x004EFFD0` | `NFSU2_FN_CREATE_LOGIN_FLOW` | static | CreateOL836370 |
| `0x004F80E0` | `NFSU2_FN_OL_HUD_ROWS` | static | builds per-player online HUD rows, 0x58 bytes each |
| `0x004F92A0` | `NFSU2_FN_DROP_ICON_CACHE` | used | the other half of a refresh; the map/world icon list is CACHED |
| `0x004F98B0` | `NFSU2_FN_MAIN_MENU_HANDLER` | static | MainFNGObject message handler; online branch is unconditional |
| `0x004FE2B0` | `NFSU2_FN_RCMP_ALLOC` | static | allocates the "RCMP_Mem" track streaming arena |
| `0x004FE9F0` | `NFSU2_FN_ADD_TRAFFIC_CARS` | static | adds race traffic: count = s8 [track+0xEC+level*2+dir], capped at 16 |
| `0x004FF9D0` | `NFSU2_FN_GET_LABEL_TEXT` | static | (edx=hash)->char* |
| `0x004FFA80` | `NFSU2_FN_LANG_STRING` | used | GetLanguageString(hash) -> char*; miss gives error string |
| `0x004FFAE0` | `NFSU2_FN_UNLOAD_LANG_SECTION` | static | unloads a language section; unload table index 22 |
| `0x004FFC50` | `NFSU2_FN_FIND_ENGAGE_MARKER` | static | FindMarkerTypeD_E_F- WithHash: via 0x5D9C70 with mask 0xE000 |
| `0x004FFC90` | `NFSU2_FN_FIND_RACE_BY_HASH` | static | looks up a CareerRace by its name hash |
| `0x004FFDD0` | `NFSU2_FN_RACE_PRE_MOVIE` | observed | CareerRace +0x02 movie string, "" = none |
| `0x004FFDE0` | `NFSU2_FN_IS_TRIGGERED_BY_SHOP` | static | CareerRace::4FFDE0; triggerKind 4 vs a shop hash. ONE caller |
| `0x004FFE20` | `NFSU2_FN_FIND_SHOP_BY_HASH` | static | FindCareerShopByHash; table [0x8383F0], count [0x8383F4], stride 0xA0 |
| `0x004FFE60` | `NFSU2_FN_FIND_SHOP_FOR_MARKER` | static | (marker->hash) walks the 24 shops on +0x3C |
| `0x004FFF40` | `NFSU2_FN_FIND_PART_BRAND` | static | part brand row by hash (+0x40), or 0 |
| `0x005000A0` | `NFSU2_FN_FIND_BIN34A15_BY_PART` | static | purchase index -> part group |
| `0x005001E0` | `NFSU2_FN_SHOP_MARKER_WALK` | static | per-shop marker validation; skips shop type 6 |
| `0x00500250` | `NFSU2_FN_FIND_CAR_UNLOCK` | static | (carNameHash)->entry |
| `0x005002E0` | `NFSU2_FN_RACE_CATEGORY` | static | CareerRace::Category |
| `0x00500340` | `NFSU2_FN_SHOP_CATEGORY` | static | maps shop type to a map-icon category |
| `0x005003B0` | `NFSU2_FN_LOG_FIND_ENTRY` | static | finds a progression log entry by hash; 0 if absent |
| `0x00500460` | `NFSU2_FN_HAS_SHOP_BEEN_ENTERED` | static | Career::500460; log[hash].finished == 5 |
| `0x005004D0` | `NFSU2_FN_COUNT_REGULAR_WINS` | static | CountNumField0Set: counts regularWins |
| `0x00500520` | `NFSU2_FN_COUNT_URL_WINS` | static | CountNumField9CSet: counts urlWins |
| `0x005005A0` | `NFSU2_FN_COUNT_SPONSOR_WINS` | static | CareerStage:: CountNumField8CSet; counts sponsorWins |
| `0x005007A0` | `NFSU2_FN_ADD_OFFERED` | static | Career7148:: AddOffered; the counter bump is its only extra |
| `0x00500880` | `NFSU2_FN_COUNT_HIDDEN_OFFERED` | static | the counter pass D compares against the cap |
| `0x005009E0` | `NFSU2_FN_COUNT_SPONSORS` | static | per stage, not global |
| `0x00500B80` | `NFSU2_FN_LOG_FIND` | observed | Career::500B80; "is this hash finished": ==1 |
| `0x00500BD0` | `NFSU2_FN_SET_ACTIVE_CAR_SLOT` | static | Career::SetActiveCar BySlotHash: +0x873D = 1, +0x8740 = hash |
| `0x00500DE0` | `NFSU2_FN_MAPENTRY_CATEGORY` | static | MapEntry::Category |
| `0x00500EE0` | `NFSU2_FN_MAP_ENTRY_LIST` | static | Career::500EE0 |
| `0x005010C0` | `NFSU2_FN_GPS_PROJECT` | static | (+0x20/+0x24 -> HUD) |
| `0x005010E0` | `NFSU2_FN_GPS_CLEAR` | static | the five zero writes |
| `0x00501100` | `NFSU2_FN_GPS_GETSTATE` | static | GPS get-state; 46 callers |
| `0x005012F0` | `NFSU2_FN_STORE_SMS_DATAS` | static | sets base and count |
| `0x00501310` | `NFSU2_FN_GET_SMS_BY_HASH` | static | the save-load inverse |
| `0x005014F0` | `NFSU2_FN_SMS_WRITE_SAVE` | static | SmsMessageList:: WriteToSaveData |
| `0x005016A0` | `NFSU2_FN_OFFER_TICK` | static | per-frame countdown of an active offer's timer |
| `0x00501750` | `NFSU2_FN_UPGRADE_SLOT` | static | (row,level)->slot |
| `0x00501860` | `NFSU2_FN_UPGRADE_VISUALPTS` | static | (id,level) -> s16 visual rating points, not price |
| `0x00501920` | `NFSU2_FN_INIT_SLOT_UPGRADE` | used | fills the above |
| `0x00501D70` | `NFSU2_FN_GET_UPGRADE_ID_FOR_PART` | static | (slot, part) -> upgrade id |
| `0x005021C0` | `NFSU2_FN_PERF_CAT_TO_UPGRADE` | used | cat 0..9 -> 1..10 |
| `0x005022C0` | `NFSU2_FN_CAR_REGION_OK` | static | 2-entry blacklist |
| `0x005023B0` | `NFSU2_FN_CAR_UNLOCK_RACE` | static | returns the CareerRace* that unlocks a car |
| `0x00503680` | `NFSU2_FN_GET_CAREER_CAR` | static | finds a career car by its car slot hash |
| `0x00503880` | `NFSU2_FN_APPLY_VISUAL` | used | visual only, no dyno |
| `0x00503885` | `NFSU2_APPLY_VISUAL_CONT` | static | after the 5 bytes |
| `0x00503950` | `NFSU2_FN_COPY_TUNING_FROM` | observed | the COMMIT direction |
| `0x005039D0` | `NFSU2_FN_SPONSORCAR_APPLY` | static | never looks up a car |
| `0x00503A80` | `NFSU2_FN_STOCKCAR_APPLY` | static | never looks up a car |
| `0x00503B10` | `NFSU2_FN_CARPARTS_LOCATE` | observed | (slot,part,*bit) -> u32*, ecx = CC434* |
| `0x00503D50` | `NFSU2_FN_COSMETIC_INSTALL` | static | the cosmetic write |
| `0x00503DB0` | `NFSU2_FN_CARPARTS_ISOWNED` | observed | (cat,car)->bool |
| `0x00503E10` | `NFSU2_FN_SET_PERF_PART_OWNED` | used | sets the owned bit and files the part token; not an install |
| `0x00503E70` | `NFSU2_FN_CARPARTS_INIT` | static | zeroes every sub-array of the parts block |
| `0x00504830` | `NFSU2_FN_VISIT_CONTAINER` | static | visits the children of a container widget |
| `0x00504880` | `NFSU2_FN_VISIT_UI` | static | thiscall on FNGInfo |
| `0x005048D0` | `NFSU2_FN_VISITOR_BY_HASH` | static | visitor callback: matches widget hash at +0x10 |
| `0x005048F0` | `NFSU2_FN_UI_FIND_BY_KEY2` | static | visitor callback: matches second key at +0x0C |
| `0x005049A0` | `NFSU2_FN_PARSE_TYPS` | static | parses a package's TypS chunk |
| `0x005053B0` | `NFSU2_FN_LIST_ADD_AFTER` | static | List::AddAfter; what links a cloned widget in |
| `0x00505450` | `NFSU2_FN_CIHASH` | static | case-insensitive hash of screen, widget, message names |
| `0x0050B790` | `NFSU2_FN_CREATE_FNGOBJECT` | static | CreateFNGObject |
| `0x0050B840` | `NFSU2_FN_GET_FNGDATA` | static | GetFNGDataForHash |
| `0x0050B8E0` | `NFSU2_FN_SET_FNG_INIT_HANDLER` | static | (name, factory): claims a registry row |
| `0x0050C8E0` | `NFSU2_FN_GET_TOP_PACKAGE` | static | returns the topmost screen package |
| `0x0050C900` | `NFSU2_FN_SET_LABEL_LANG` | used | (UILabel*, langHash) |
| `0x0050C990` | `NFSU2_FN_SET_TEXTURE` | static | (UIElement*, texHash) |
| `0x0050CA00` | `NFSU2_FN_HIDE_ELEMENT` | static | hides a widget element |
| `0x0050CA50` | `NFSU2_FN_SHOW_ELEMENT` | static | and its children |
| `0x0050CE30` | `NFSU2_FN_FIND_TOP_PACKAGE` | static | (hashes[], n): skips the listed screens |
| `0x0050CF40` | `NFSU2_FN_SOUND_MATRIX_BUILD` | static | Initialize SoundBankIdMapping: the only writer |
| `0x0050D150` | `NFSU2_FN_PLAY_FE_SOUND` | static | plays a frontend sound from (event, widget) |
| `0x0050D290` | `NFSU2_FN_SEAM_NORMAL_SINK` | static | ret 0x10: no effect |
| `0x0050D2D0` | `NFSU2_FN_MAKE_CONTROL_MASK` | static | builds a screen's controller input mask |
| `0x0050D510` | `NFSU2_FN_FE_DEBUG_PRINT` | static | frontend debug print; stubbed to return 0 in retail |
| `0x0050E2E0` | `NFSU2_FN_GET_SHOP_SCREEN` | static | (CareerShop*)->name |
| `0x0050E320` | `NFSU2_FN_GET_MODE_SCREEN` | static | ()->name, from the mode; mode 6 -> "" |
| `0x0050F0D0` | `NFSU2_FN_GAME_MODE_MASK` | static | returns the game-mode mask passed to the part availability tests |
| `0x0050F270` | `NFSU2_FN_SELECTED_PART_REC` | observed | the row's record |
| `0x005125B0` | `NFSU2_FN_LOAD_LANG_SECTION` | static | index 22, the NFSU2_BIN_LANGUAGE table |
| `0x00512870` | `NFSU2_FN_SHOP_EXTRA_COND` | static | third clause of the should-show-shop test |
| `0x00512990` | `NFSU2_FN_FIND_SPONSOR_BY_HASH` | static | sponsor name hash -> sponsor row |
| `0x00512A70` | `NFSU2_FN_STORE_STAGE_SETTINGS` | static | binds 0x34A18; rewrites sponsors[5] hash -> pointer in place |
| `0x00512B50` | `NFSU2_FN_REPUTATION_AMOUNT` | static | computes per-race reputation from the winning margin |
| `0x00512C00` | `NFSU2_FN_LOAD_BIN_34A10` | static | binds the career tables of the first 0x80034A10 container |
| `0x00512F10` | `NFSU2_FN_LOG_FIND_OR_ADD` | static | Career::512F10 |
| `0x00512FF0` | `NFSU2_FN_REVEAL_SHOP` | static | appends the shop log entry and sets shopVisible |
| `0x005130A0` | `NFSU2_FN_STAGE_ALL_RACES` | static | the no-goal rule |
| `0x00513110` | `NFSU2_FN_SHOULD_SHOW_SHOP` | static | the three clauses |
| `0x00513390` | `NFSU2_FN_STAGE_ADD_RACE` | static | CareerStage add race; dispatches on raceRewardType 3/1/2 |
| `0x00513430` | `NFSU2_FN_ADD_REPUTATION` | static | CareerStage::Increase RacesFinishedAndAddRep |
| `0x00513490` | `NFSU2_FN_STAGE_REQ_DONE` | static | the 0x34A16 rule |
| `0x00513510` | `NFSU2_FN_IS_RACE_UNLOCK_COND_MET` | observed | unlock-condition test used by the URL-race offer pass |
| `0x00513C30` | `NFSU2_FN_GET_ACTIVE_CAR` | static | Career::GetCarFor- ActiveCareerCarSlot |
| `0x00513C50` | `NFSU2_FN_AVAIL_STOCK_CARS` | static | THE CAR-LOT HOOK, one caller, emits carIndex |
| `0x00514280` | `NFSU2_FN_GET_PART_COST` | static | Career::GetPartCost 21 callers; THE price path. Reads slot +0x02 |
| `0x005149C0` | `NFSU2_FN_SMS_GET_SUBJECT` | static | SmsMessage::GetSubject |
| `0x00514B00` | `NFSU2_FN_SMS_GET_BODY` | static | SmsMessage::GetBody |
| `0x00514CB0` | `NFSU2_FN_SMS_RECEIVED` | static | IsMessageAlreadyReceived |
| `0x00514E10` | `NFSU2_FN_ENGAGE_UNCOLLECTED` | static | SmsMessageList |
| `0x00514E80` | `NFSU2_FN_SMS_READ_SAVE` | static | SmsMessageList:: ReadFromSaveData |
| `0x00514FD0` | `NFSU2_FN_SHOP_PROX_COMMIT` | static | CareerC00::514FD0; staging -> ACTIVE |
| `0x00515360` | `NFSU2_FN_UPGRADE_AVAILABLE` | used | eax=id, edi=level, -> bool in al. NOT cdecl |
| `0x00515500` | `NFSU2_FN_VINYL_AVAIL` | static | ORs IsVinyl in |
| `0x005162D0` | `NFSU2_FN_FIND_CAR_WITH_FLAG` | static | the iterator, 23 users |
| `0x00516340` | `NFSU2_FN_IS_CAREER_SLOT` | static | tests whether a car record is a career car slot |
| `0x00516480` | `NFSU2_FN_CLEAR_CAREER_CARS` | static | the slot initialiser |
| `0x00516500` | `NFSU2_FN_LOAD_STOCK_CARS` | static | fills stockCars[48]; bound 0x189E0 = 46*0x890 |
| `0x00516620` | `NFSU2_FN_CARECAR_SAVE` | static | persists both bytes |
| `0x00516AC0` | `NFSU2_FN_APPLY_TUNING18` | static | visual + one preset |
| `0x00516B90` | `NFSU2_FN_INIT_FROM_STOCK` | static | TunedCar method initialising from stock values |
| `0x00516CA0` | `NFSU2_FN_APPLY_TUNING` | static | TunedCar::ApplyTuningToInstance; vtable slot +0x0C |
| `0x00517F80` | `NFSU2_FN_FIND_ELEM_BY_HASH` | static | FNGInfo::FindUIElement ByHash |
| `0x00518140` | `NFSU2_FN_CONNECT_RESOURCES` | static | connects a screen's widgets to their resources |
| `0x00518380` | `NFSU2_FN_PARSE_RESL` | static | ResL/RsNm/RsRq |
| `0x005184E0` | `NFSU2_FN_PARSE_TARG` | static | parses a package's Targ chunk |
| `0x0051AA20` | `NFSU2_FN_QUEUE_UI_MESSAGE` | static | queues a UI message for later delivery |
| `0x0051BB70` | `NFSU2_FN_FE_PACKAGE_TO_TOP` | used | SomethingUI::MoveEntry- ForFNGToTopAndReturnIt, thiscall(list, name) |
| `0x0051BCA0` | `NFSU2_FN_PACKAGE_ADD` | static | allocates the 0x54 record and appends it |
| `0x0051BD10` | `NFSU2_FN_FE_FIND_PACKAGE` | used | FindFNGInEntriesOf- SomethingUI, cdecl(name) -> entry; 97 callers |
| `0x0051BD30` | `NFSU2_FN_LOAD_FNG_SECTION` | static | loads an .fng section; load table index 25, no direct callers |
| `0x0051CBA0` | `NFSU2_FN_SWITCH_PACKAGES` | static | sends NFSU2_FEMSG_SWITCHED_AWAY |
| `0x0051CDF0` | `NFSU2_FN_SEND_MSG_QUEUED` | static | sends a UI message deferred, not on caller stack |
| `0x0051CF70` | `NFSU2_FN_SET_ANIM_BY_NAME` | used | (elem,"Fade_Out",1) |
| `0x0051CFE0` | `NFSU2_FN_SET_ANIM_BY_HASH` | static | starts a widget animation chosen by hash |
| `0x0051D040` | `NFSU2_FN_IS_ANIM_ONGOING` | static | tests whether a widget animation is still playing |
| `0x0051D070` | `NFSU2_FN_GET_ELEM_TOPLEFT` | static | gets a widget's top-left corner |
| `0x0051D170` | `NFSU2_FN_GET_ELEM_RIGHTBOT` | static | gets a widget's bottom-right corner |
| `0x0051D4D0` | `NFSU2_FN_FE_SET_CENTER` | static | sets a widget's center position (obj, x, y) |
| `0x0051D620` | `NFSU2_FN_FE_GET_CENTER` | static | reads a widget's center position |
| `0x0051D7F0` | `NFSU2_FN_FE_SET_COLOR` | static | sets a widget's color (obj, rgba) |
| `0x0051D9F0` | `NFSU2_FN_GET_ELEM_RECT` | static | gets a widget's bounding rectangle |
| `0x0051DE60` | `NFSU2_FN_PLAY_UI_SOUND` | static | plays a frontend UI sound |
| `0x0051FD10` | `NFSU2_FN_ROWS_RECOLOR` | used | IconScroller::51FD10 |
| `0x0051FF40` | `NFSU2_FN_ROWS_REPAINT` | used | thiscall(screen): runs every row's painter |
| `0x00520420` | `NFSU2_FN_SHOP_SET_MODE` | observed | (type, shop) |
| `0x00521340` | `NFSU2_FN_INSTALL_GROUP` | used | the group mirror |
| `0x005213D0` | `NFSU2_FN_INSTALL_ONE` | used | installs one part record; car NULL = the player's car |
| `0x00521B00` | `NFSU2_FN_BUY_PART` | used | price+cash+install |
| `0x00521B90` | `NFSU2_FN_PKG_ALL_INSTALLED` | static | true if every package member is installed |
| `0x005234C0` | `NFSU2_FN_CALC_VISUAL_REP` | static | derived, never stored |
| `0x00526C40` | `NFSU2_FN_DLG_PICK_TEMPLATE` | observed | NULL -> auto-size |
| `0x00527780` | `NFSU2_FN_FIND_RACE_FOR_MARKER` | static | the ENGAGE gate: returns a race only if it is in offered[] |
| `0x00527800` | `NFSU2_FN_QUERY_MARKER` | static | Career::QueryMarker; one choke point for marker queries |
| `0x00527D30` | `NFSU2_FN_REBUILD_OFFERED` | static | Career::527D30: rebuilds offered[] from the shipped rules; ⚠ overwrites any entry written there |
| `0x00528320` | `NFSU2_FN_SET_CURRENT_STAGE` | static | the only writer |
| `0x005284D0` | `NFSU2_FN_UNLOCK_NEXT_CAR_SLOT` | static | clears ONE isLocked |
| `0x00528560` | `NFSU2_FN_SHOPTYPE_DISPATCH` | static | Career::528560 |
| `0x00528980` | `NFSU2_FN_RECALC_ENGAGE` | static | recalculates engage marker state |
| `0x005289F0` | `NFSU2_FN_MONEY_AFTER_PART` | static | Career::HandleMoney- AfterPartBought -> the cosmetic owned bit |
| `0x00529410` | `NFSU2_FN_GPS_ISDEST` | static | fild + eps 0.001 |
| `0x00529480` | `NFSU2_FN_GPS_SETDEST` | static | GPS set-destination; copies a marker road point |
| `0x005295F0` | `NFSU2_FN_SMS_SEND` | static | SmsMessageList:: SendMessage(this, SmsData*) |
| `0x00529670` | `NFSU2_FN_SMS_SEND_FMT` | static | SmsMessageList:: SendMessageFormatted |
| `0x00529D60` | `NFSU2_FN_VISUAL_PART_AVAIL` | static | calls IsVisual AND IsVinyl |
| `0x00529E30` | `NFSU2_FN_PERF_PART_AVAIL` | static | performance-part availability check; calls IsPerf |
| `0x00529F70` | `NFSU2_FN_CAR_UNLOCKED_COLL` | static | its body, 3 callers |
| `0x0052A090` | `NFSU2_FN_PART_AVAILABLE` | used | perf list filter, 1 call site |
| `0x0052A110` | `NFSU2_FN_PERF_PART_AVAIL_B` | used | two IsPerf sites |
| `0x0052A1A0` | `NFSU2_FN_UPGRADE_AVAIL_UI` | static | cosmetic grey flag, 6 call sites |
| `0x0052B370` | `NFSU2_FN_PACKAGE_STARTUP` | static | package startup run after the object tree is built |
| `0x0052C7C0` | `NFSU2_FN_FNG_SCRIPT_RUN` | static | FNG script-binding interpreter; opcodes not decoded |
| `0x0052CDD0` | `NFSU2_FN_ADD_JOY_HANDLERS` | static | per-screen pad binding |
| `0x0052CEF0` | `NFSU2_FN_GET_FNGINFO` | static | name -> FNGInfo*, the gateway to every widget call below |
| `0x0052CF60` | `NFSU2_FN_IS_FNG_LOADED` | static | tests whether a named screen package is loaded |
| `0x0052D020` | `NFSU2_FN_IS_POINT_IN_ELEM` | static | tests whether a point lies inside a widget |
| `0x00530350` | `NFSU2_FN_IS_OWNED` | observed | [esp+4] = rec; the owned bit at CareerCar + 0x590. 8 call sites, ret 4 |
| `0x00530610` | `NFSU2_FN_PERF_ROW_GREY` | used | performance row greying callback (vtable +0x28) |
| `0x00532830` | `NFSU2_FN_INIT_ON_PROFILE_LOAD` | static | Career::InitOnProfileLoad; clears the gates on load |
| `0x00532A50` | `NFSU2_FN_MARKER_OBJECTIVE_GATE` | static | with an objective set, only its shop hash passes |
| `0x00532B10` | `NFSU2_FN_MARKER_PUBLISH` | static | Career::532B10; writes the STAGING fields |
| `0x00532C20` | `NFSU2_FN_RACE_ICON_GATE` | static | Career::532C20 |
| `0x00532C60` | `NFSU2_FN_STAGE_INCREMENT` | static | the only path that advances the career stage |
| `0x00532CF0` | `NFSU2_FN_SIGN_SPONSOR` | static | signs a sponsor; sole caller of the slot unlock path |
| `0x00532D80` | `NFSU2_FN_GPS_SET_FOR_RACE` | static | Career::532D80(hash); the ONLY caller of the two above; 4 call sites |
| `0x00533110` | `NFSU2_FN_ICON_VISIBLE` | static | the shared gate |
| `0x00533310` | `NFSU2_FN_CAREER_REFRESH` | used | Career::533310; what race end calls; rebuild + the icon drop |
| `0x005338C0` | `NFSU2_FN_SEND_UNLOCK_SMS` | static | sends an unlock SMS; announce only, 2 call sites |
| `0x00533A90` | `NFSU2_FN_OUTRUN_OFFER_MATCH` | static | CareerC00 method matching an outrun offer |
| `0x00533BE0` | `NFSU2_FN_OFFER_ACCEPT` | static | starts the timer |
| `0x00533D20` | `NFSU2_FN_OFFER_BUILD_REWARD` | static | the real +0x15..17 consumer; 2 call sites |
| `0x00534180` | `NFSU2_FN_IS_CAR_UNLOCKED` | static | the SELECT path; tests NFSU2_SHOW_ALL_CARS first |
| `0x005346F0` | `NFSU2_FN_PROFILE_CLEAR` | static | ProfileData::Clear |
| `0x00534850` | `NFSU2_FN_COUNT_AVAIL_CARS` | static | reads hasCarBought only |
| `0x005348E0` | `NFSU2_FN_CAR_INTO_SLOT_NEW` | static | fresh slot, no Init |
| `0x00534950` | `NFSU2_FN_CAR_INTO_SLOT_TRADE` | static | +CareerCar434::Init |
| `0x00535F40` | `NFSU2_FN_UILABEL_SETWCHAR` | static | UILabel method: sets a wide string |
| `0x00535FE0` | `NFSU2_FN_UILABEL_SETSTRING` | static | UILabel method: sets a char string |
| `0x005367E0` | `NFSU2_FN_UI_DELIVER_ELEMENT` | static | delivers a message to a UIElement, walking its +0x3C list |
| `0x005372E0` | `NFSU2_FN_UIDATA_CTOR` | static | UIData constructor |
| `0x00537580` | `NFSU2_FN_POP_PACKAGE` | static | THE pop; sends NFSU2_FEMSG_POPPED first |
| `0x00537750` | `NFSU2_FN_CLOSE_PACKAGE` | static | unlink then pop |
| `0x005377A0` | `NFSU2_FN_UIDATA_SHOW_FNG` | static | UIData method that shows a screen package |
| `0x00537950` | `NFSU2_FN_SET_CONTROL_MASK` | static | sets a screen's controller input mask |
| `0x00537980` | `NFSU2_FN_SHOW_FNG` | static | ShowFNG, cdecl 3 |
| `0x00537A10` | `NFSU2_FN_FIND_LABEL_BY_HASH` | static | gates on type == 2 |
| `0x00537AB0` | `NFSU2_FN_SET_LABEL_WCHAR` | static | sets a label's text from a wide string |
| `0x00537B30` | `NFSU2_FN_SET_LABEL_FMT` | observed | (UILabel*, fmt, ...) |
| `0x00537B80` | `NFSU2_FN_SET_LABEL_FMT_H` | used | (fng, elemHash, fmt, ...): the general one |
| `0x00537BE0` | `NFSU2_FN_SET_LABEL_FMT_SHOW` | used | SetNullableUILabel- FormattedStringAndMake- Visible (label, fmt, ...) |
| `0x00537C00` | `NFSU2_FN_SET_ANIM_H_NAME` | used | (fng, hash, name, b) |
| `0x00537D40` | `NFSU2_FN_IS_SCRIPT_RUNNING` | static | tests whether a widget script is running |
| `0x00538C00` | `NFSU2_FN_PKG_TAIL` | used | thiscall(pkg or 0); 20 callers |
| `0x0053B5E0` | `NFSU2_FN_PKG_ALL_OWNED` | static | true if every package member is owned |
| `0x0053B690` | `NFSU2_FN_DIM_PKG` | used | UI_ChoosePerformance- Package.fng -> 0 |
| `0x0053B6C0` | `NFSU2_FN_UNDIM_PKG` | used | undims the package screen; sets FNG bytes to 0xFF |
| `0x0053B6F0` | `NFSU2_FN_PKG_REPAINT` | used | thiscall(entry): the scroller at +0x4C, then +0x7B = 1 |
| `0x0053B710` | `NFSU2_FN_DIM_BUY` | used | UI_BuyPerformance- Parts.fng -> 0 |
| `0x0053B740` | `NFSU2_FN_UNDIM_BUY` | used | undims the buy screen; sets FNG bytes to 0xFF |
| `0x0053B7B0` | `NFSU2_FN_PKG_MEMBER_PAINT` | used | package member row paint callback (thiscall, row) |
| `0x0053B870` | `NFSU2_FN_PERF_ROW_PAINT` | used | performance row paint callback (thiscall, row) |
| `0x0053B960` | `NFSU2_FN_PERF_SHOP_BRAND_ICON` | static | perf shop brand icon; a missing texture gets NFSU2_TEX_DECAL_FALLBACK |
| `0x0053F000` | `NFSU2_FN_ADD_RANDOM_ENCOUNTER_CARS` | static | adds the roaming rival racers: cdecl(count), takes no position |
| `0x005404A0` | `NFSU2_FN_WORLD_LOAD_SPAWN` | observed | 8 callers; the only runtime reader of the three fields above |
| `0x00540780` | `NFSU2_FN_WORLD_LOAD_SPAWN_B` | observed | 1 caller; the clone |
| `0x00540A60` | `NFSU2_FN_DLG_DISMISS` | used | dismisses a dialog, including buttonless printf ones |
| `0x005410E0` | `NFSU2_FN_SET_PENDING_RACE` | static | Career::5410E0; +0x8738 = race, log f6 = 2 |
| `0x00541160` | `NFSU2_FN_ON_RACE_ACCEPTED` | static | Career::541160; same stamp, flag left at 0 |
| `0x00541320` | `NFSU2_FN_ON_OUTRUN_FINISH` | static | handler run when an outrun race finishes |
| `0x00541420` | `NFSU2_FN_ON_RACE_FINISHED` | static | Career::DoPostRaceThings; marks race finished, advances stage |
| `0x00541540` | `NFSU2_FN_BUY_CAR_INTO_SLOT` | static | Career::541540(slot, stockCarHash); the other +0x873D writer |
| `0x00541FC0` | `NFSU2_FN_UI_PUMP` | static | frontend message pump; drains the UI queue, 5 call sites |
| `0x00542390` | `NFSU2_FN_NUKE_ALL_SCREENS` | static | closes every open frontend screen |
| `0x005425A0` | `NFSU2_FN_UNLOAD_FNG_SECTION` | static | index 25 of the unload table |
| `0x00549760` | `NFSU2_FN_DYNO_PRESET_LABEL` | static | 0 callers, vtable |
| `0x0054AF80` | `NFSU2_FN_DDAY_RESUME_NODE` | observed | queues the DDay intro race and loads the world |
| `0x0054CAF0` | `NFSU2_FN_ON_SHOP_ENTER` | static | (Career*,CareerShop*) __thiscall, ONE caller |
| `0x0054E5B0` | `NFSU2_FN_HANDLE_TEXTBOX` | static | text box message handler |
| `0x0054FE50` | `NFSU2_FN_BUY_PACKAGE` | used | thiscall(self,group): the package CHARGE; 2 sites |
| `0x00551580` | `NFSU2_FN_PARSE_PKGR` | static | parses a package's PkgR chunk |
| `0x00552C80` | `NFSU2_FN_RETURN_TO_WORLD` | static | shop exit; tears the shop UI down, 6 callers |
| `0x005545D0` | `NFSU2_FN_FEOBJECT_CLONE` | static | allocates 0x5C and copy-constructs via 0x00554300 |
| `0x005554A0` | `NFSU2_FN_PARSE_OBJL` | static | ObjL/FObj/ObjD/Scrp/ MsgR/Butn |
| `0x00555D00` | `NFSU2_FN_ADD_FNG` | static | UIData::AddFNGToUIObject, pushes a screen; thiscall |
| `0x00555E80` | `NFSU2_FN_SHOW_FNG_BY_NAME` | static | AddFngToUIObject_1: cdecl(name, mask), one call opens a screen |
| `0x00555F10` | `NFSU2_FN_SHOW_FNG_OVER` | static | AddFngToUIObjectWrapper show over an anchor |
| `0x00558020` | `NFSU2_FN_SHOW_DIALOG` | static | shows a dialog; 13 typed wrappers; reply comes as message |
| `0x005582A0` | `NFSU2_FN_DLG_BUTTONLESS` | used | printf, auto-sized |
| `0x00558390` | `NFSU2_FN_DLG_TEXT_1BTN` | used | ShowStandardFormatted- ErrorDialog (parent, fng, fmt, argp) |
| `0x00558430` | `NFSU2_FN_DLG_LANG_1BTN` | used | (parent,fng,hash,..) |
| `0x00558680` | `NFSU2_FN_DLG_TEXT_2BTN` | used | two-button escapable formatted text dialog |
| `0x00558790` | `NFSU2_FN_DLG_LANG_2BTN` | static | 9 fixed args; the text hash is arg 9 |
| `0x00559F80` | `NFSU2_FN_PKG_ROW_ACTION` | used | the package mirror, ret 0x14 |
| `0x0055A230` | `NFSU2_FN_PERF_ROW_ACTION` | used | vtable +0x04, ret 8 |
| `0x0055B5C0` | `NFSU2_FN_BASE_NOTIFY` | static | FNGObject::BaseNotify; every screen handler chains here |
| `0x0055DBD0` | `NFSU2_FN_UI_HANDLE_KEY` | static | sole caller is the window procedure |
| `0x0055DC20` | `NFSU2_FN_SEND_MSG_THIS` | static | the thiscall twin |
| `0x0055DC50` | `NFSU2_FN_SEND_MSG_ALL` | static | up to 32 packages |
| `0x0055DDA0` | `NFSU2_FN_SEND_MSG_TO_FNG` | static | cdecl(msg, fngName), 208 callers, synchronous |
| `0x0055DDE0` | `NFSU2_FN_BROADCAST_MSG` | static | cdecl 2 -> the broadcast below |
| `0x00561720` | `NFSU2_FN_UNIQUE_PART_CONFIRM` | static | where the visual branch GRANTS |
| `0x00561D10` | `NFSU2_FN_PKGSCREEN_MSG` | used | ChoosePerformance- PackageFNGObject::Message- Handler, ret 0x10 |
| `0x005620D0` | `NFSU2_FN_PKGSCREEN_UPDATE` | used | the highlight updater: price, savings, cash labels |
| `0x00562530` | `NFSU2_FN_PKGSCREEN_REFRESH` | used | thiscall(screen), the list refresh; 6 callers |
| `0x00562790` | `NFSU2_FN_BUILD_PERF_LIST` | static | the runtime list builder, 129 instrs |
| `0x005663B0` | `NFSU2_FN_FE_TICK` | static | the per-frame FE tick that consumes the dirty bits |
| `0x00569EE0` | `NFSU2_FN_BUYSCREEN_MSG` | used | BuyPerformanceParts- FNGObject::MessageHandler, ret 0x10 |
| `0x00570A30` | `NFSU2_FN_GET_GAME_REGION` | static | returns the game region; picks the unlock column |
| `0x00570A70` | `NFSU2_FN_RETURN0_POP5` | static | [Return_0_Pop_5 |
| `0x00570D70` | `NFSU2_FN_LOAD_BINSECTION` | static | LoadBinSection |
| `0x00571070` | `NFSU2_FN_ARM_ONESHOT` | static | cdecl(fn, arg): arms the one-shot callback slot, last writer wins |
| `0x005710A0` | `NFSU2_FN_VISUAL_APPLY` | static | clear bit 0x10 per member |
| `0x005710E0` | `NFSU2_FN_VISUAL_REMOVE` | static | visual layer: removes a group member's visual |
| `0x00571160` | `NFSU2_FN_GROUP_APPLY` | observed | both registry arm + visuals |
| `0x00573700` | `NFSU2_FN_JDLZ_DECOMPRESS` | static | decompresses JDLZ-compressed .lzc containers |
| `0x00573840` | `NFSU2_FN_HUFF_EXPAND` | static | (EAX src, dst) |
| `0x005744C0` | `NFSU2_FN_HUFF_DECOMPRESS` | static | the alternate codec |
| `0x00574630` | `NFSU2_FN_IS_COMPRESSED` | static | is the buffer a codec tag with its version byte |
| `0x00574670` | `NFSU2_FN_DECOMPRESS` | static | (src, dst) -> size; dispatches on the codec tag |
| `0x005746E0` | `NFSU2_FN_TREE_NODE_HOLDS` | static | strict box test |
| `0x00574730` | `NFSU2_FN_TREE_DESCEND` | static | the recursive walk |
| `0x005747E0` | `NFSU2_FN_TREE_QUERY` | static | thiscall(point) -> leaf node |
| `0x00575620` | `NFSU2_FN_CRT_MALLOC` | static | operator new: jmp to CRT malloc; 1,595 call sites, CRT heap |
| `0x00575630` | `NFSU2_FN_CRT_FREE` | static | operator delete: jmp to CRT free; 1,214 call sites |
| `0x00575770` | `NFSU2_FN_CHEAT_INIT` | static | ctor AND table builder |
| `0x00575FD0` | `NFSU2_FN_CHEAT_RESET_LATCH` | static | no-op on this table |
| `0x00576000` | `NFSU2_FN_CHEAT_TRIGGERED` | static | (this, type, data) |
| `0x00576050` | `NFSU2_FN_CHEAT_UNDO_GROUP` | static | returns at once on 0 |
| `0x00576090` | `NFSU2_FN_CHEAT_EXTRA_MONEY` | static | [0x86512C]+[0x865130] |
| `0x005760A0` | `NFSU2_FN_CHEAT_APPLY_CAREER` | static | DoCareerCheat(data) |
| `0x00577A80` | `NFSU2_FN_GF_SET_PENDING` | static | (block,fn,name) |
| `0x00577AB0` | `NFSU2_FN_WALK_CHUNKS` | static | unnamed_577AB0 |
| `0x00577B10` | `NFSU2_FN_UNLOAD_BINSECTION` | static | UnloadBinSection |
| `0x00577C70` | `NFSU2_FN_LOAD_CHUNK_BUFFER` | static | (&buf, &size, ...): walks a loaded bundle buffer |
| `0x00577DE0` | `NFSU2_FN_RESSLOT_FINISH` | static | finished read: decompress if tagged, then load the chunks |
| `0x00577F00` | `NFSU2_GFSTEP_SERVICE_NIS` | static | self-reinstalling |
| `0x00578060` | `NFSU2_FN_BARRIER_REBUILD` | observed | logic + visual, and ARMS the registry record |
| `0x005782F0` | `NFSU2_GFSTEP_BEGIN_RACING` | static | only writer of GAMEFLOW_STATE 6 |
| `0x00578320` | `NFSU2_FN_GF_ARM_UNLOAD_FE` | static | arms the unload-frontend step (0x00581A20) |
| `0x00578350` | `NFSU2_GFSTEP_WAIT_FE` | static | step "Delay wait for Frontend"; its wait is dead |
| `0x00579C90` | `NFSU2_FN_CHEAT_ENABLE` | static | turns the cheat keystroke sniffer on (gate = 1) |
| `0x00579CA0` | `NFSU2_FN_CHEAT_DISABLE` | static | turns the cheat keystroke sniffer off (gate = 0) |
| `0x00579CB0` | `NFSU2_FN_CHEAT_MATCHED` | static | CheatMatched(index) |
| `0x00579D30` | `NFSU2_FN_CHEAT_CAR_BY_CHEAT` | static | (5,3) then carIndex 0x1B or 0x15 |
| `0x00579D60` | `NFSU2_FN_CHEAT_IS_REGMEBABY` | static | hardwired (5,3) |
| `0x00579D70` | `NFSU2_FN_CHEAT_IS_SPONSOR` | static | tests whether a cheat is of type 6 (sponsor car) |
| `0x00579D80` | `NFSU2_FN_CHEAT_IS_VISUAL` | static | tests whether a cheat is of type 1 (visuals) |
| `0x00579D90` | `NFSU2_FN_CHEAT_IS_PERF` | static | tests whether a cheat is of type 2 (performance) |
| `0x00579DA0` | `NFSU2_FN_CHEAT_IS_VINYL` | static | tests whether a cheat is of type 7 (sponsor vinyl) |
| `0x0057B8B0` | `NFSU2_FN_CHEAT_CHECK` | static | CheatCheck(key) |
| `0x0057CEF0` | `NFSU2_FN_CREATE_RESSLOT` | static | creates a file read slot (name, a, flags, b, c) |
| `0x0057DC60` | `NFSU2_FN_REGION_LOADER` | static | RegionLoader::LoadHandler, names itself in the gameflow block |
| `0x0057ED10` | `NFSU2_FN_SETUP_POOLS` | static | ??SetupPools: Online first, then Audio |
| `0x0057EF60` | `NFSU2_FN_SERVICE_ONESHOT` | static | per-frame resource service; fires the one-shot slot first |
| `0x0057F210` | `NFSU2_FN_GF_ENTER_REGION` | static | writes state 4 (LOADING_REGION) and builds the RaceCoordinator |
| `0x0057F2D0` | `NFSU2_FN_TRACK_LOADER` | static | TrackLoader::LoadHandler; sets state 5, holds the free-roam test |
| `0x0057FB40` | `NFSU2_FN_LOAD_GLOBALB` | static | loads the GLOBALB bundle; pushes the .LZC and .BUN names |
| `0x0057FF10` | `NFSU2_GFSTEP_LOAD_FE_P1` | static | LoadingFrontEnd |
| `0x00580090` | `NFSU2_GFSTEP_ENTER_FE` | static | EndGameFlowLoadingFE |
| `0x00580E00` | `NFSU2_FN_MAIN` | used | main(); opens push 1; push "speed2.exe"; 1 caller |
| `0x00580EE0` | `NFSU2_GFSTEP_LOAD_REGION` | static | gameflow step LoadingRegion; thunk to 0x0057F210 |
| `0x00580EF0` | `NFSU2_FN_GF_UNLOAD_REGION` | static | the only writer of state 8 (UNLOADING_REGION) |
| `0x00581020` | `NFSU2_FN_GF_ARM_LOAD_REGION` | static | arms the LoadingRegion step (0x00580EE0) |
| `0x005811C0` | `NFSU2_FN_GAME_LOOP` | static | main game loop |
| `0x00581580` | `NFSU2_FN_GF_ENTER_TRACK` | static | writes gameflow state 5 (LOADING_TRACK) |
| `0x005815C0` | `NFSU2_FN_GF_UNLOAD_TRACK` | static | the only writer of state 7 (UNLOADING_TRACK) |
| `0x005817D0` | `NFSU2_GFSTEP_UNLOAD_TRACK` | static | gameflow step: unload the track |
| `0x00581820` | `NFSU2_GFSTEP_SWITCH_TRACK` | static | gameflow step: switch the track |
| `0x005819C0` | `NFSU2_FN_GF_ARM_UNLOAD_TRK` | static | arms the unload-track step (0x005817D0) |
| `0x005819F0` | `NFSU2_FN_GF_ARM_SWITCH_TRK` | static | arms the switch-track step (0x00581820) |
| `0x00581A20` | `NFSU2_GFSTEP_UNLOAD_FE` | static | UnloadingFrontEnd |
| `0x00588630` | `NFSU2_FN_CONNECT_TO_SERVER` | static | ??ConnectToEAServer |
| `0x00598F10` | `NFSU2_FN_PHYS_CREATE_POOLS` | static | 1 caller 0x0057A650 |
| `0x00599610` | `NFSU2_FN_PART_IS_INSTALLED` | observed | tests installed[idx] != 0; 20 call sites |
| `0x00599630` | `NFSU2_FN_PART_GROUP_COMPLETE` | static | every sub-record of a (category, level) is on |
| `0x00599680` | `NFSU2_FN_PART_INSTALL_BY_ID` | static | (parts,idx,on,force) |
| `0x005996B0` | `NFSU2_FN_PART_LEGAL` | static | false if two parts that conflict are both on |
| `0x005997E0` | `NFSU2_FN_SPEC_APPLY_PARTS` | static | spec layer above recompute; reads the flag[10] words |
| `0x0059AE40` | `NFSU2_FN_DYNO_RANGE_FIND` | static | finds the highest-level installed range row; NULL = locked |
| `0x0059AEE0` | `NFSU2_FN_DYNO_READ` | static | converts a dyno byte to a signed fraction |
| `0x0059AF80` | `NFSU2_FN_DYNO_WRITE` | static | converts a signed fraction to a dyno byte |
| `0x0059AFE0` | `NFSU2_FN_DYNO_RESET` | static | TunedCar360::59AFE0 |
| `0x0059B080` | `NFSU2_FN_DYNO_IS_TUNABLE` | static | guard: is this slider unlocked by an installed part |
| `0x0059B200` | `NFSU2_FN_DYNO_FIELD` | static | > &tuned[field] |
| `0x0059B358` | `NFSU2_DYNO_FIELD_JUMPTABLE` | static | 25-entry jump table mapping dyno index to spec field |
| `0x005A1750` | `NFSU2_FN_LOAD_SHAPES` | static | loader of the 0x80034020 shape container |
| `0x005A1860` | `NFSU2_FN_UNLOAD_SHAPES` | static | unlinks |
| `0x005A18C0` | `NFSU2_FN_FIND_SHAPE` | static | (key, const float *offset) -> the first head with that key |
| `0x005A1920` | `NFSU2_FN_FREE_SHAPE` | static | frees a heap-made hull |
| `0x005A1970` | `NFSU2_FN_SHAPE_VERTEX` | static | (i, out) minus the offset |
| `0x005A19F0` | `NFSU2_FN_SHAPE_BOUNDS` | static | box over every vertex |
| `0x005A6320` | `NFSU2_FN_PART_INSTALL_BY_REC` | static | the conflict-aware install; 8 call sites |
| `0x005A64A0` | `NFSU2_FN_CATEGORY_ACCUM` | static | step 2's per-index accumulator |
| `0x005A6580` | `NFSU2_FN_PART_CATEGORY_LEVEL` | static | sums contributes[] over levels 1..3 |
| `0x005A6B50` | `NFSU2_FN_APPLY_WEIGHT` | static | applies upgrade category 0 (weight) to the spec |
| `0x005A6BD0` | `NFSU2_FN_APPLY_TRANSMISSION` | static | applies category 1 (transmission) to the spec |
| `0x005A6D00` | `NFSU2_FN_APPLY_ENGINE` | static | applies category 3 (engine) to the spec |
| `0x005A6E30` | `NFSU2_FN_APPLY_TURBO` | static | applies category 4 to the spec |
| `0x005A6FA0` | `NFSU2_FN_APPLY_SUSPENSION` | static | applies category 5 (suspension) to the spec |
| `0x005A7140` | `NFSU2_FN_APPLY_BRAKES` | static | applies category 6 (brakes) to the spec |
| `0x005A71C0` | `NFSU2_FN_APPLY_ECU` | static | applies category 7 (ECU) to the spec |
| `0x005A7360` | `NFSU2_FN_APPLY_TYRES` | static | applies category 8 (tyres) to the spec |
| `0x005A74A0` | `NFSU2_FN_APPLY_AERO` | static | applies category 9 (aero) to the spec |
| `0x005A8B70` | `NFSU2_FN_SMOKEABLE_NUMBER` | static | record -> bit index |
| `0x005A8BD0` | `NFSU2_FN_UNLOAD_PROPS` | static | 0x34026 / 0x34027 |
| `0x005AC4F0` | `NFSU2_FN_SPEC_RECOMPUTE` | observed | rebuilds tuned spec from base spec and parts block |
| `0x005AD8F0` | `NFSU2_FN_VIRGIN_SMOKEABLE_CTOR` | static | (record, def) |
| `0x005AE520` | `NFSU2_FN_BODY_BOUNDS` | static | a body's bounds and radius from the vertices |
| `0x005AEC20` | `NFSU2_FN_CAR_BODY_CTOR` | static | car collision body: its _CV shape, else a box |
| `0x005AFBA0` | `NFSU2_FN_SHAPE_SUPPORT` | static | GJK support, type 1 |
| `0x005B0C30` | `NFSU2_FN_PROPS_ACTIVATE` | static | per chunk |
| `0x005B0E30` | `NFSU2_FN_LOAD_PROP_DEFS` | static | loader of 0x34026 / 0x34027 |
| `0x005B1390` | `NFSU2_FN_SMOKEABLE_WAKE` | static | on the first hit |
| `0x005B1540` | `NFSU2_FN_PROP_BODY_CTOR` | static | Smokeable ctor: FindShape(def +0x80, body +0x1F0) |
| `0x005B2980` | `NFSU2_FN_DYNO_RANGE` | static | returns a slider's range row; 13 callers |
| `0x005B3240` | `NFSU2_FN_SMOKEABLE_CTOR` | static | the moving prop |
| `0x005B3390` | `NFSU2_FN_GJK_DISTANCE` | static | switches on +0x10 |
| `0x005B3E40` | `NFSU2_FN_DYNO_GET` | static | reads a dyno parameter |
| `0x005B3EE0` | `NFSU2_FN_DYNO_APPLY` | static | the store SET makes |
| `0x005B4220` | `NFSU2_FN_SMOKEABLES_RESET` | static | zeroes the bits |
| `0x005B4670` | `NFSU2_FN_DYNO_SET` | static | writes the BYTE and the spec field |
| `0x005B4780` | `NFSU2_FN_SPEC_RECOMPUTE_B` | static | spec layer above the recompute |
| `0x005B4DC0` | `NFSU2_FN_SPEC_REFRESH_INNER` | static | wrapper around the spec refresh |
| `0x005B4FC0` | `NFSU2_FN_VEH_REFRESH` | used | public refresh entry point of the menu car instance |
| `0x005B5330` | `NFSU2_FN_SPEC_GET_LAZY` | static | gates on the dirty byte at T+0x04 |
| `0x005CC280` | `NFSU2_FN_PARSE_MESH` | static | parses one 0x80134100 |
| `0x005CCD60` | `NFSU2_FN_MAIN_WNDPROC` | static | main window procedure; its WM_CHAR feeds cheat input |
| `0x005D2CC0` | `NFSU2_FN_CORNERS` | static | computes collision box corner points |
| `0x005D2E60` | `NFSU2_FN_BARRIER_TEST` | static | reads barrier.solid |
| `0x005D3920` | `NFSU2_FN_NARROWPHASE` | static | collision narrowphase test |
| `0x005D3C10` | `NFSU2_FN_TILE_ID_TO_SLOT` | static | maps a tile id to its tile manager slot |
| `0x005D3DE0` | `NFSU2_FN_NBH_NAME_FOR_HASH` | static | GetNeighbourhoodName ForHash -> {char*, hash} |
| `0x005D4D50` | `NFSU2_FN_SEGMENT_TEST` | static | barrier logic: segment test against a barrier |
| `0x005D4F60` | `NFSU2_FN_SEGMENT_ADMITS` | static | (segment, track id) |
| `0x005D4FE0` | `NFSU2_FN_BARRIER_CLEAR` | observed | barrier logic: clears a barrier's solid state |
| `0x005D5010` | `NFSU2_FN_BARRIER_APPLY` | observed | (PathsData, name, flag) |
| `0x005D5090` | `NFSU2_FN_SEGMENT_SPLINE` | static | builds +0xA8 |
| `0x005D52C0` | `NFSU2_FN_SEGMENT_LAY_DISTANCE` | static | +0x74..+0x84 and the points' raceDist |
| `0x005D5630` | `NFSU2_FN_PATHS_INIT` | static | Paths fix-up: segment pointBase and link pointers |
| `0x005D6430` | `NFSU2_FN_DESC_ACCESSOR` | static | returns the scenery descriptor for an index |
| `0x005D77F0` | `NFSU2_FN_TINT_POSMAPS` | static | reads the tints, blended by the day/night weight |
| `0x005D7F10` | `NFSU2_FN_INSTANCE_BUILD` | static | builds a collision instance from a record |
| `0x005D80F0` | `NFSU2_FN_REGISTER` | observed | retains a record POINTER |
| `0x005D8140` | `NFSU2_FN_COLL_PARSE` | observed | parses collision data when a section loads |
| `0x005D8250` | `NFSU2_FN_COLL_UNPARSE` | static | frees collision data when a section unloads |
| `0x005D8350` | `NFSU2_FN_ARM_INIT` | static | arm = (i == 0) for all 126 |
| `0x005D8860` | `NFSU2_FN_PRUNE_INCREMENTAL` | static | incremental link prune; stamps the pruned links |
| `0x005D95F0` | `NFSU2_FN_CLEAR_LINKFLAG` | static | clears node flag bit 8 (has-link) |
| `0x005D9650` | `NFSU2_FN_NODEFLAG_RESET` | static | (this, enable) |
| `0x005D9710` | `NFSU2_FN_BARRIERS_TO_GRAPH` | static | the ONLY reader |
| `0x005D98C0` | `NFSU2_FN_GRAPH_RESET` | static | working = pristine |
| `0x005D9A90` | `NFSU2_FN_PATHS_READ` | static | reads a Paths container in place |
| `0x005D9BF0` | `NFSU2_FN_MARKER_AT_POS_TYPE` | observed | linear scan of one marker type at a position |
| `0x005D9C70` | `NFSU2_FN_FIRST_MARKER_OF_TYPE_AT` | static | finds first marker of the masked types at a position |
| `0x005DAA40` | `NFSU2_FN_STREAM_COMMIT` | static | commits a completed async read |
| `0x005DACB0` | `NFSU2_FN_SET_WANTED_SECTIONS` | static | (list, n, slot): sets one slot's wanted sections |
| `0x005DB0E0` | `NFSU2_FN_DESC_NOTIFY` | static | push flags into the instance |
| `0x005DB2E0` | `NFSU2_FN_LOAD_BARRIER_GROUPS` | used | LoadBinSection34108 |
| `0x005DB340` | `NFSU2_FN_GROUP_LOOKUP` | static | finds a barrier group by name |
| `0x005DB900` | `NFSU2_FN_HORIZON_FOG_POSMAP` | static | reads Horizon Fog Visibility into every type-6 glare source |
| `0x005DBF60` | `NFSU2_FN_LOAD_POINT_PACK` | static | loads 0x80036000 |
| `0x005DD7E0` | `NFSU2_FN_ROAD_RACE_DIST` | static | race distances on the roads the race area reaches |
| `0x005DE1C0` | `NFSU2_FN_ROAD_TABLE` | static | walks the roads into the manager table by roadId |
| `0x005DE5C0` | `NFSU2_FN_MARK_LINKED_NODES` | static | sets node flag bit 8 on nodes that have links |
| `0x005DE8D0` | `NFSU2_FN_DISABLE_ORPHANS` | static | clears enable bit 6 on nodes left without links |
| `0x005DEB80` | `NFSU2_FN_LOAD_ROAD_GRAPH` | static | loads the road graph: roads, links, junctions |
| `0x005DF0B0` | `NFSU2_FN_STREAM_RELEASE` | static | the unload mirror |
| `0x005DF8A0` | `NFSU2_FN_LOAD_SCENERY` | used | loads 0x80034100 and 0x34107 |
| `0x005E03B0` | `NFSU2_FN_TRIGGERS_AT` | static | the car's section |
| `0x005E0D30` | `NFSU2_FN_BROADPHASE` | static | collision broadphase candidate search |
| `0x005E1027` | `NFSU2_GATE_BROADPHASE` | static | obj[0]==0 -> accept |
| `0x005E15F0` | `NFSU2_FN_GRAPH_CARRY_BACK` | static | kills links whose only continuation is dead; recursion cap 100 |
| `0x005E1CA0` | `NFSU2_FN_GRAPH_ROAD_WALK` | static | closure walk from a link along the road; returns 1 when a solid barrier is met first |
| `0x005E1E80` | `NFSU2_FN_PROP_B` | static | bool(), converge |
| `0x005E2130` | `NFSU2_FN_PROP_C` | static | bool(), converge |
| `0x005E23D0` | `NFSU2_FN_PROP_A` | static | bool(), converge |
| `0x005E2750` | `NFSU2_FN_PROP_FINISH` | static | once, after A/B/C |
| `0x005E27D0` | `NFSU2_FN_PRUNE_RADIUS` | static | pass 1, distance |
| `0x005E2BD0` | `NFSU2_FN_LINK_SORT` | static | void __cdecl(void) |
| `0x005E41A0` | `NFSU2_FN_GRAPH_RACE_AREA` | static | race area: segment boxes + 150; sets road flags 6, 7, 9 |
| `0x005E48B0` | `NFSU2_FN_ROUTE_LAY_SEGMENTS` | static | every route segment |
| `0x005E5110` | `NFSU2_FN_WANTED_SECTIONS` | static | the always-wanted sections: X0/Y0/Z0, the track list, extras |
| `0x005E5890` | `NFSU2_FN_GATHER` | static | gathers nearby collision objects for a query |
| `0x005E6980` | `NFSU2_FN_COLL_POST_LOAD` | static | re-attaches waiting query contexts; no stage-dependent fixup |
| `0x005E72E0` | `NFSU2_FN_GROUND_PROBE` | static | ground height: float thiscall(CollQuery*, pos[3], *surf, n[3], *found); pos z is a ceiling |
| `0x005E75C9` | `NFSU2_GATE_GROUNDRAY` | static | byte-identical |
| `0x005E81C0` | `NFSU2_FN_LOAD_COLL_SECTION` | used | LoadBinSection80034130 _3412F |
| `0x005E8660` | `NFSU2_FN_UNLOAD_COLL_SECTION` | static | unload function of the collision bin section |
| `0x005E9E80` | `NFSU2_FN_GRAPH_BUILD` | static | EXACTLY ONE CALLER |
| `0x005E9F7B` | `NFSU2_CALLSITE_BARRIER_PASS` | static | 5-byte E8, the snapshot detour point |
| `0x005EA280` | `NFSU2_FN_WORLD_SET_TIMESCALE` | static | World::SetTimeScale(scale, seconds, onExpire, arg), thiscall |
| `0x005EA320` | `NFSU2_FN_WORLD_SIM_BLOCKED` | static | pause predicate |
| `0x005EA360` | `NFSU2_FN_WORLD_SCALED_DT` | static | per-frame consumer |
| `0x005EAF30` | `NFSU2_FN_MARKER_LEAVE` | static | C::5EAF30(marker) |
| `0x005EAFB0` | `NFSU2_FN_MARKER_ENTER` | static | C::5EAFB0(&result) |
| `0x005EB040` | `NFSU2_FN_MARKER_PROXIMITY_TICK` | static | C::5EB040; per frame over [0x008900B4][n] |
| `0x005EB5D0` | `NFSU2_FN_START_GRID_LOAD` | static | cdecl(n, grid[]): reads the n starting-position records and probes their ground |
| `0x005EFAC0` | `NFSU2_FN_NET_QUANTIZERS` | static | Network89CF48::Init Quantizers; names the whole per-car state vector |
| `0x005EFE30` | `NFSU2_FN_CREATE_ONLINE_POOL` | static | creates the online memory pool (push 0x34800) |
| `0x005F0930` | `NFSU2_FN_POSMAP_WALK8` | static | quadtree walk, u8 nodes |
| `0x005F0A30` | `NFSU2_FN_POSMAP_WALK16` | static | quadtree walk, u16 nodes |
| `0x005F0B40` | `NFSU2_FN_POSPARAM_FLOAT` | static | GetFloat(i): field i of the record, or 0 |
| `0x005F0B80` | `NFSU2_FN_POSPARAM_INT` | static | GetInt(i): field i of the record, or 0 |
| `0x005F0C10` | `NFSU2_FN_POSPARAM_SMOOTH_BIND` | static | smoothed bind: allocates the blend buffer |
| `0x005F0C50` | `NFSU2_FN_VIEW_SAMPLE_POS` | static | (view) -> the camera x, y the visual maps sample at |
| `0x005F0D00` | `NFSU2_FN_WORLD_CARINST_CTOR` | static | 0 callers, static |
| `0x005F41E0` | `NFSU2_FN_RC_POST_DEFERRED` | static | thiscall(msg, arg): queue for GameLoop's next drain |
| `0x005F49F0` | `NFSU2_FN_CAR_SIT_ON_GROUND` | static | 4 wheel probes: z, pitch, roll |
| `0x005F5010` | `NFSU2_FN_CAR_SEAT` | static | sit + push the matrix |
| `0x005F52C0` | `NFSU2_FN_CAR_PLACE_FULL` | static | thiscall(Car*, pos[3], float speed, u16 heading) |
| `0x005F5580` | `NFSU2_FN_CAR_TRIGGERS` | static | switches on event |
| `0x005F6CD0` | `NFSU2_FN_CAR_RESEAT_ON_TILE` | static | re-seats the car when the collision tile under it appears or goes |
| `0x005FA3B0` | `NFSU2_FN_POSMAP_PARSE` | static | parses one 0x8003B601; drops a child whose size mismatches |
| `0x005FA4E0` | `NFSU2_FN_POSMAP_SAMPLE` | static | (x, y) -> the record of the leaf containing it |
| `0x005FA540` | `NFSU2_FN_POSPARAM_UPDATE` | static | base update (x, y): points at the sampled record |
| `0x005FA570` | `NFSU2_FN_POSPARAM_BLEND` | static | buf = t*new + (1-t)*buf per field |
| `0x005FA660` | `NFSU2_FN_POSPARAM_SMOOTH_UPDATE` | static | smoothed update (x, y, blendDist) |
| `0x005FBD60` | `NFSU2_FN_CAR_PLACE` | static | thiscall(Car*, pos[3], float speed, int heading16, char timerFlag) |
| `0x005FBE00` | `NFSU2_FN_ZONE_HANDLER` | static | (car, marker): type 3 relocates to the marker, any other type asks for a reset |
| `0x005FBED0` | `NFSU2_FN_CAR_PLACE_ON_ROAD` | static | on a road-graph point |
| `0x005FFE70` | `NFSU2_FN_WORLD_RESET_CLOCK` | static | restore 1.0f, clear |
| `0x006009A0` | `NFSU2_FN_CAR_FORCED_RESET` | static | type-4 marker under the car, else road point, else the 4-position ring |
| `0x00600EE2` | `NFSU2_FN_TELEPORT_PLAYER` | static | caller not traced |
| `0x00600FA0` | `NFSU2_FN_RC_DRAIN` | static | drains the RaceCoordinator message queue |
| `0x00601020` | `NFSU2_FN_RC_POST_SYNC` | static | thiscall(msg, arg): queue and drain now unless already draining |
| `0x00601070` | `NFSU2_FN_RC_CTOR` | static | RaceCoordinator constructor, 1 caller (gameflow state 4) |
| `0x006065B0` | `NFSU2_FN_RACERS_PLACE` | static | places each racer on its start-grid slot |
| `0x0060A680` | `NFSU2_FN_RC_ON_TRACK_LOADED` | static | RaceCoordinator method run in TrackLoader phase 6; builds session |
| `0x0060B780` | `NFSU2_FN_POSPARAM_CTOR` | static | parameter object constructor (name), 0x1C bytes |
| `0x0060B7E0` | `NFSU2_FN_POSPARAM_SMOOTH_CTOR` | static | smoothed parameter object constructor, 0x30 bytes |
| `0x0060B810` | `NFSU2_FN_LOAD_POSMAPS` | static | loads 0x8003B600 and binds the parameter objects by hash |
| `0x0060BAC0` | `NFSU2_FN_UNLOAD_POSMAPS` | static | unloads 0x8003B600 |
| `0x0060FA80` | `NFSU2_FN_DAY_NIGHT_WEIGHT` | static | day/night weight w |
| `0x00610130` | `NFSU2_FN_FIND_CAR_TYPE_BY_NAMEHASH` | static | finds CarType by name hash (+0xD0); NULL if absent |
| `0x00610180` | `NFSU2_FN_GEOMETRY_EXISTS` | static | Car::DoesItsGeometryFileExist; car-lot filter |
| `0x006102F0` | `NFSU2_FN_GET_PART_AT_SLOT` | static | returns the fitted part at a slot: (this, slot) |
| `0x00610310` | `NFSU2_FN_CAR_TYPE_SHAPE` | static | car shape key: cshash(type + "_CV") |
| `0x006136B0` | `NFSU2_FN_WIND_POSMAP` | static | reads Wind: f1 degrees -> the wind vector |
| `0x00614300` | `NFSU2_FN_FOG_POSMAPS` | static | reads the fog maps into NFSU2_FOG_BLOCK |
| `0x0061B460` | `NFSU2_FN_CARPART_UNLOAD` | static | unloads the CarPartDB container |
| `0x0061BA80` | `NFSU2_FN_CARPART_FIND` | used | (db, carNameHash, type, hash, ?, prev) |
| `0x0061C320` | `NFSU2_FN_CAR_KIT_SHAPE` | static | car shape key: the body kit "CV" attribute, else type + "_CV" |
| `0x0061E380` | `NFSU2_FN_RAIN_POSMAP` | static | reads Rain: f0 when f1 passes a cosine duty test, else 0 |
| `0x00636BE0` | `NFSU2_FN_CARPART_LOAD` | used | loads the CarPartDB container (0x80034602) |
| `0x00638190` | `NFSU2_FN_CARRENDERINFO_CTOR` | static | 4 LODs x 0x7E slots |
| `0x00639CE0` | `NFSU2_FN_MENUCAR_REFRESH` | static | MenuCarInstance refresh; 18 callers |
| `0x0063BD30` | `NFSU2_TEXT_LIB_D3DX9_BEGIN` | static | library range start: D3DX9 ("D3DX_VERSION") |
| `0x006D5610` | `NFSU2_TEXT_LIB_D3DX9_END` | static | library range end (exclusive): D3DX9 ("D3DX_VERSION") |
| `0x006D5610` | `NFSU2_TEXT_LIB_DINPUT_DATA_BEGIN` | static | library range start: DirectInput data formats (data, not code) |
| `0x006D7100` | `NFSU2_TEXT_LIB_DINPUT_DATA_END` | used | library range end (exclusive): DirectInput data formats (data, not code) |
| `0x006D7100` | `NFSU2_TEXT_LIB_EAGL_BEGIN` | used | library range start: EAGL graphics library |
| `0x006D7110` | `NFSU2_FN_NEW_DROPS_POOL_ID` | static | (size, poolId) -> malloc(size): the pool id is ignored |
| `0x006E2350` | `NFSU2_TEXT_LIB_EAGL_END` | static | library range end (exclusive): EAGL graphics library |
| `0x006F4F00` | `NFSU2_TEXT_LIB_REALGRAPH_BEGIN` | static | library range start: RealGraph (shpcreate.cpp) |
| `0x006F5400` | `NFSU2_TEXT_LIB_REALCORE_BEGIN` | static | library range start: RealCore file system (big_vfs.cpp) |
| `0x006F5400` | `NFSU2_TEXT_LIB_REALGRAPH_END` | static | library range end (exclusive): RealGraph (shpcreate.cpp) |
| `0x006FC01E` | `NFSU2_FN_SAVE_SET_ROOT_THUNK` | static | ecx = *ecx; jmp |
| `0x006FCCFE` | `NFSU2_FN_SAVE_SET_ROOT` | static | strncpy(this+0x174, path, 0x104), ret 4 |
| `0x006FE500` | `NFSU2_TEXT_LIB_REALCORE_END` | static | library range end (exclusive): RealCore file system (big_vfs.cpp) |
| `0x006FFCB6` | `NFSU2_TEXT_LIB_VP6_BEGIN` | static | library range start: On2 VP6 video decoder |
| `0x00715ED9` | `NFSU2_TEXT_LIB_VP6_END` | static | library range end (exclusive): On2 VP6 video decoder |
| `0x0071FE8A` | `NFSU2_TEXT_LIB_EA_SND_BEGIN` | static | library range start: EA audio library (SNDAUTHOR) |
| `0x00735800` | `NFSU2_FN_MIX_BIND` | static | (ctlObj, record) |
| `0x00735880` | `NFSU2_FN_MIX_APPLY` | static | applies a mix scene; negative return rebinds and retries |
| `0x007359E0` | `NFSU2_TEXT_LIB_EA_SND_END` | static | library range end (exclusive): EA audio library (SNDAUTHOR) |
| `0x007359E0` | `NFSU2_TEXT_LIB_EA_SPCH_BEGIN` | static | library range start: EA speech library (SPCHAUTHOR) |
| `0x00738E20` | `NFSU2_TEXT_LIB_EA_SPCH_END` | static | library range end (exclusive): EA speech library (SPCHAUTHOR) |
| `0x00738E20` | `NFSU2_TEXT_LIB_PATHFINDER_BEGIN` | static | library range start: EA Pathfinder music engine |
| `0x00739030` | `NFSU2_FN_STREAM_STOP` | static | audio library stream stop |
| `0x007399E0` | `NFSU2_FN_STREAM_PLAY` | static | audio library stream play; id = slot<<8 \| index |
| `0x0073D5A0` | `NFSU2_TEXT_LIB_GMUTIL_BEGIN` | static | library range start: EA GmUtil online SDK |
| `0x0073D5A0` | `NFSU2_TEXT_LIB_PATHFINDER_END` | static | library range end (exclusive): EA Pathfinder music engine |
| `0x00743140` | `NFSU2_FN_ADDR_TO_DOTTED` | static | host address stays a string; inet_addr is never imported |
| `0x00743680` | `NFSU2_FN_TRANSPORT_FACTORY` | static | flags pick the class |
| `0x00743AA0` | `NFSU2_FN_LAN_COLLECT_REPLIES` | static | into the 2 KB text buffer |
| `0x0074A0B0` | `NFSU2_TEXT_LIB_GMUTIL_NET_BEGIN` | static | GmUtil sub-range: UDP/TAPI transport |
| `0x0074A1A0` | `NFSU2_FN_START_OL_THREAD` | static | starts the online timer thread |
| `0x0074A220` | `NFSU2_FN_CREATE_SOCKET` | static | CreateNonBlocking Socket: the only socket factory |
| `0x0074A5C0` | `NFSU2_FN_NET_SEND` | static | non-blocking send/sendto wrapper |
| `0x0074A6D0` | `NFSU2_FN_NET_RECV` | static | non-blocking recv/recvfrom wrapper |
| `0x0074BA50` | `NFSU2_FN_OL_THREAD` | static | online thread body: Sleep(50) timer firing socket callbacks |
| `0x0074FAA0` | `NFSU2_FN_LAN_DISCOVER_REPLY` | static | handles replies to the LAN discovery broadcast |
| `0x00750160` | `NFSU2_FN_LAN_DISCOVER` | static | the 384-byte 'gEA' broadcast |
| `0x00755230` | `NFSU2_TEXT_LIB_GMUTIL_RC4_BEGIN` | static | GmUtil sub-range: RC4 variant |
| `0x00755500` | `NFSU2_TEXT_LIB_GMUTIL_HTTP_BEGIN` | static | GmUtil sub-range: HTTP/TLS |
| `0x0075A600` | `NFSU2_TEXT_LIB_GMUTIL_END` | static | library range end (exclusive): EA GmUtil online SDK |
| `0x0075A600` | `NFSU2_TEXT_LIB_MD5_BEGIN` | static | library range start: MD5 |
| `0x0075B01C` | `NFSU2_TEXT_LIB_MD5_END` | static | library range end (exclusive): MD5 |
| `0x0075B070` | `NFSU2_TEXT_LIB_SHA1_BEGIN` | static | library range start: SHA-1 |
| `0x0075B420` | `NFSU2_TEXT_LIB_SHA1_END` | static | library range end (exclusive): SHA-1 |
| `0x0075BBFA` | `NFSU2_TEXT_LIB_WS2_THUNKS_BEGIN` | static | library range start: Winsock import thunks |
| `0x0075BC7E` | `NFSU2_TEXT_LIB_CRT_BEGIN` | static | library range start: MSVC C runtime |
| `0x0075BC7E` | `NFSU2_TEXT_LIB_WS2_THUNKS_END` | static | library range end (exclusive): Winsock import thunks |
| `0x0076EDA3` | `NFSU2_TEXT_LIB_CRT_END` | static | library range end (exclusive): MSVC C runtime |
| `0x0076EDA3` | `NFSU2_TEXT_LIB_ZLIB_BEGIN` | static | library range start: zlib 1.1.4 |
| `0x00770D16` | `NFSU2_TEXT_LIB_IMP_THUNKS_BEGIN` | static | library range start: import thunks (dsound/ddraw/tapi/netapi) |
| `0x00770D16` | `NFSU2_TEXT_LIB_ZLIB_END` | static | library range end (exclusive): zlib 1.1.4 |
| `0x00770D5E` | `NFSU2_TEXT_LIB_IMP_THUNKS_END` | static | library range end (exclusive): import thunks (dsound/ddraw/tapi/netapi) |
| `0x00771158` | `NFSU2_TEXT_LIB_EH_FUNCLETS_BEGIN` | static | library range start: MSVC exception-handling funclets |
| `0x0077A700` | `NFSU2_TEXT_LIB_EH_FUNCLETS_END` | static | library range end (exclusive): MSVC exception-handling funclets |
| `0x0077DCA0` | `NFSU2_FN_CHEAT_CTOR_THUNK` | static | static-init (.CRT$XC) thunk that constructs the cheat input |
| `0x007821D0` | `NFSU2_FN_CHEAT_DTOR_THUNK` | static | restores the vtable |

## Instruction sites

64 entries.

| address | name | tag | note |
|---|---|---|---|
| `0x004404FB` | `NFSU2_SITE_ALLOC_GUARD_SET` | static | the ONLY stamp |
| `0x00440B72` | `NFSU2_SITE_SLOTPOOL_NAME` | static | the ONLY name store |
| `0x0047AF95` | `NFSU2_SITE_TRAX_BOUND` | static | cmp ebp,0x1B: the 27-track bound |
| `0x004A2F5A` | `NFSU2_SITE_START_SERVER` | static | call site that starts the LAN dedicated server |
| `0x004A9251` | `NFSU2_SITE_CHEAT_SNIFF_ON` | static | call Enable, ctor |
| `0x004A92E0` | `NFSU2_SITE_CHEAT_SNIFF_OFF` | static | call Disable, dtor |
| `0x004AEE1A` | `NFSU2_SITE_SET_MODE_LAN` | static | mov [0x850078],0x200 |
| `0x004CFFE5` | `NFSU2_SITE_PICK_LOCAL` | static | the cmp against NFSU2_GAMEMODE_LAN |
| `0x004F98DF` | `NFSU2_SITE_SET_MODE_ONLINE` | static | mov [0x850078],8 |
| `0x0050B79C` | `NFSU2_SITE_FNGREG_BASE_A` | static | mov esi,0x7F7DCC |
| `0x0050B7CF` | `NFSU2_SITE_FNGREG_NULL_CHECK` | static | cmp [esi],0: the NULL-factory refusal |
| `0x0050B7D8` | `NFSU2_SITE_FNGREG_END_A` | static | cmp esi,0x7F917C |
| `0x0050B8EB` | `NFSU2_SITE_FNGREG_BASE_B` | static | mov esi,0x7F7DC8 |
| `0x0050B906` | `NFSU2_SITE_FNGREG_END_B` | static | cmp esi,0x7F9178 |
| `0x0052049F` | `NFSU2_SITE_SHOP_CRASH` | observed | mov edx,[eax], eax=0 |
| `0x005557D4` | `NFSU2_SITE_PACKAGE_STARTUP` | static | call site of startup: tree built, not yet shown |
| `0x0055DC12` | `NFSU2_SITE_CHEAT_CHECK_CALL` | static | call CheatCheck |
| `0x0055DC3C` | `NFSU2_SITE_MSG_DISPATCH_B` | static | the second site |
| `0x0055DDC1` | `NFSU2_SITE_MSG_DISPATCH_A` | static | push fngInfo/0/0/msg |
| `0x0057578E` | `NFSU2_SITE_CHEAT_ONCE_GUARD` | static | test al,1 on the InitCheats once-guard bit |
| `0x005757B6` | `NFSU2_SITE_CHEAT_ONCE_SET` | static | or ds:0x866634,1 |
| `0x00575F56` | `NFSU2_SITE_CHEAT_TABLE_BASE` | static | mov [esi+0xC],table |
| `0x00575F5D` | `NFSU2_SITE_CHEAT_TABLE_COUNT` | static | mov [esi+0x10],0x14 |
| `0x00575F92` | `NFSU2_SITE_CHEAT_REGION_GATE` | static | cmp _gameRegion,ebx |
| `0x00575F9A` | `NFSU2_SITE_CHEAT_BESTBUY_OFF` | static | mov [ebp+0x32],bl |
| `0x00577AD3` | `NFSU2_SITE_UNKNOWN_CHUNK_LOAD` | static | bundle load: no handler claims the chunk -> debug break |
| `0x00577BFA` | `NFSU2_SITE_UNKNOWN_CHUNK_UNLOAD` | static | bundle unload: no handler claims the chunk -> debug break |
| `0x005782C0` | `NFSU2_SITE_REBUILD_CAREER` | static | caller 2: stage transition |
| `0x0057A5F6` | `NFSU2_SITE_TRACKNAME_L4RG` | static | code site comparing the track name to "L4RG" |
| `0x0057A689` | `NFSU2_SITE_REBUILD_TRACK` | static | caller 1: track load |
| `0x0057A6E2` | `NFSU2_SITE_SOLID_READ_RACE` | static | 2nd solid reader, RACE only |
| `0x0057A725` | `NFSU2_SITE_GRAPH_PREBUILD` | static | loads track id, 16 bytes before the AI/GPS graph build |
| `0x0057A72B` | `NFSU2_SITE_GRAPH_BUILD` | static | the only call to 0x5E9E80 |
| `0x0057B94A` | `NFSU2_SITE_CHEAT_MATCH_CALL` | static | call CheatMatched |
| `0x0057F3F8` | `NFSU2_SITE_FREEROAM_TEST` | static | free roam test: trackId % 1000 == 0 (mov ecx,1000; idiv) |
| `0x0057FB4B` | `NFSU2_SITE_GLOBALB_LZC_IMM` | used | imm32 of the push |
| `0x0057FB67` | `NFSU2_SITE_GLOBALB_BUN_IMM` | used | imm32 of the push |
| `0x005814A8` | `NFSU2_SITE_AUDIO_TICK_LOOP` | static | audio tick call inside GameLoop |
| `0x005818EE` | `NFSU2_SITE_SWITCH_UNLOAD` | static | SwitchTrack's unconditional call into state 7, before the name test |
| `0x0058194A` | `NFSU2_SITE_SWITCH_NAMECMP` | static | SwitchTrack's name compare: same name -> 5, different -> 8 -> 4 |
| `0x0059B206` | `NFSU2_SITE_DYNO_IDX_BOUND` | static | cmp ecx,0x18 bounds-checking the dyno index |
| `0x005A71F5` | `NFSU2_SITE_SPEEDLIMIT_ZERO` | static | the ONLY writer |
| `0x005AC53D` | `NFSU2_SITE_LEVELS_ZEROED` | static | rep stos that zeroes the ten category levels |
| `0x005AC55B` | `NFSU2_SITE_APPLY_TURBO` | static | category 2, inline |
| `0x005AC662` | `NFSU2_SITE_INERTIA_DERIVED` | static | the tensor rebuild |
| `0x005B2A3A` | `NFSU2_SITE_DYNO_INVERTED` | static | where 3, 7 and 9 land |
| `0x005B46A9` | `NFSU2_SITE_DYNO_SET_WRITE` | static | call FN_DYNO_APPLY, unconditional |
| `0x005B46DC` | `NFSU2_SITE_DYNO_GEARLOOP_INIT` | static | mov edi,0xA starting the gear-ratio sibling loop |
| `0x005B46E1` | `NFSU2_SITE_DYNO_GEARLOOP_TOP` | static | head of the gear-ratio sibling loop |
| `0x005B46E4` | `NFSU2_SITE_DYNO_SET_GUARD` | static | call IS_TUNABLE: gates SIBLINGS 10..15, and runs AFTER the write |
| `0x005B470C` | `NFSU2_SITE_DYNO_GEARLOOP_NEXT` | static | inc edi; cmp 0xF |
| `0x005CCDDE` | `NFSU2_SITE_AUDIO_TICK_WNDPROC` | static | second audio tick, from the window proc during blocking |
| `0x005CCF55` | `NFSU2_SITE_WNDPROC_WM_CHAR` | static | call UIHandleKey |
| `0x005D2BBA` | `NFSU2_SITE_PER_FRAME` | used | per-frame mov eax,[D3D9 device]; main-thread hook point |
| `0x005D2BBF` | `NFSU2_SITE_PER_FRAME_NEXT` | static | the next instruction |
| `0x005D80F0` | `NFSU2_SITE_COLL_REGISTER` | observed | == NFSU2_FN_REGISTER |
| `0x005DEF7E` | `NFSU2_SITE_X290_STORE_GAME1` | static | store to a +0x290 field, inside function 0x005DEF40 |
| `0x005F29AD` | `NFSU2_SITE_X290_STORE_GAME2` | static | store to a +0x290 field, inside function 0x005F1FD0 |
| `0x00631F2E` | `NFSU2_SITE_X290_STORE_GAME3` | static | store to a +0x290 field, inside function 0x00631E20 |
| `0x00631F94` | `NFSU2_SITE_X290_STORE_GAME4` | static | second +0x290 store inside function 0x00631E20 |
| `0x0070226C` | `NFSU2_SITE_X290_STORE_LIB1` | static | store to a +0x290 field, in CRT/library code |
| `0x007022FD` | `NFSU2_SITE_X290_STORE_LIB2` | static | second +0x290 store in CRT/library code |
| `0x00703AE0` | `NFSU2_SITE_X290_STORE_LIB3` | static | third +0x290 store in CRT/library code |
| `0x0074A881` | `NFSU2_SITE_SELECT_CALL` | static | the one select() |

## Data

321 entries.

| address | name | tag | note |
|---|---|---|---|
| `0x00783D08` | `NFSU2_RIVAL_PLACE_DIST` | static | f32[3] 250.0, 50.0, 500.0 |
| `0x00783D38` | `NFSU2_RIVAL_PLACE_PERIOD` | static | f32 5.0 s |
| `0x007842A0` | `NFSU2_F32_MINUS_ONE` | static | the shared -1.0f literal, 130 refs. READ ONLY; the FORCE sentinel |
| `0x0079602C` | `NFSU2_VTABLE_OL_GAMEROOM` | static | PCOLGameRoomFNGObject |
| `0x00796420` | `NFSU2_VTABLE_LAN_BROWSER` | static | PCLANServerSelect FNGObject |
| `0x007977F0` | `NFSU2_VTABLE_LOGIN_FLOW` | static | vtable of the online login-flow screen sequencer |
| `0x00797F20` | `NFSU2_MAPSCREEN_VTABLE` | static | vtable of the world-map screen (GameWorldMapScreen) |
| `0x0079AB60` | `NFSU2_VTABLE_UIMESSAGE` | static | vtable of the UI message object |
| `0x0079AC00` | `NFSU2_VTABLE_BASEFNGOBJECT` | static | vtable of the base screen controller class |
| `0x0079B12C` | `NFSU2_VTABLE_TUNEDCAR` | static | career/tuned/online |
| `0x0079B15C` | `NFSU2_VTABLE_FEPACKAGE` | static | SomethingUIImpl |
| `0x0079B5C4` | `NFSU2_VT_PKG_MEMBER_PAINT` | used | slot +0x0C -> NFSU2_FN_PKG_MEMBER_PAINT |
| `0x0079B610` | `NFSU2_VT_PKG_ROW_ACTION` | used | slot +0x04 -> NFSU2_FN_PKG_ROW_ACTION |
| `0x0079B624` | `NFSU2_VT_PART_ROW_ACTION` | used | slot +0x04 -> NFSU2_FN_PERF_ROW_ACTION |
| `0x0079B62C` | `NFSU2_VT_PART_ROW_PAINT` | used | slot +0x0C -> NFSU2_FN_PERF_ROW_PAINT |
| `0x0079B648` | `NFSU2_VT_PART_ROW_GREY` | used | slot +0x28 -> NFSU2_FN_PERF_ROW_GREY |
| `0x0079B8E0` | `NFSU2_VTABLE_FEOBJECT_A` | static | slot +0x04 is Clone |
| `0x0079B910` | `NFSU2_VTABLE_FE_PACKAGE_LIST` | static | vtable of the loaded-package list |
| `0x0079BAE4` | `NFSU2_VTABLE_FEOBJECT_B` | static | and the same here |
| `0x0079BCD8` | `NFSU2_VTABLE_UIDATA` | static | vtable of the UIData frontend object |
| `0x0079C1B8` | `NFSU2_CHEAT_STR_AD_BESTBUY` | static | the only literal the region gate hashes |
| `0x0079D2D8` | `NFSU2_VT_PKGSCREEN_MSG` | used | slot +0x08 -> NFSU2_FN_PKGSCREEN_MSG |
| `0x0079D2E0` | `NFSU2_VT_PKGSCREEN_UPDATE` | used | slot +0x10 -> NFSU2_FN_PKGSCREEN_UPDATE |
| `0x0079D8C4` | `NFSU2_VT_BUYSCREEN_MSG` | used | slot +0x08 -> NFSU2_FN_BUYSCREEN_MSG |
| `0x0079DC54` | `NFSU2_ARENA_SIZE_KB` | used | u32[3], {60000,43000,36000} |
| `0x007A0604` | `NFSU2_CHEAT_INPUT_VTABLE` | static | vtable of the keystroke-ring cheat input object |
| `0x007A1A84` | `NFSU2_PERF_CLASS_THRESHOLDS` | static | f32[4] 0/273/401/500: the performance class 0..3 bounds |
| `0x007A464C` | `NFSU2_GRAPH_LOOKAHEAD` | static | f32 200.0: how far the closure walk looks |
| `0x007A54F8` | `NFSU2_TIMESCALE_DUR_8S` | static | stock timescale duration, float 8.0 seconds |
| `0x007A54FC` | `NFSU2_TIMESCALE_DUR_2S` | static | stock timescale duration preset: 2.0 seconds (float) |
| `0x007A5500` | `NFSU2_TIMESCALE_SLOW` | static | stock slow-motion scale, float 0.333 |
| `0x007A5504` | `NFSU2_TIMESCALE_DUR_4S` | static | stock timescale duration preset: 4.0 seconds (float) |
| `0x007A5508` | `NFSU2_TIMESCALE_FAST` | static | stock fast scale, float 2.0 |
| `0x007A6398` | `NFSU2_VT_POSPARAM` | static | vtable, parameter object (no blending) |
| `0x007A653C` | `NFSU2_VT_POSPARAM_SMOOTH` | static | vtable, smoothed parameter object |
| `0x007EC840` | `NFSU2_AUDIO_POOL_ID` | static | what tag & 7 resolves against |
| `0x007ECAA8` | `NFSU2_AI_ENGINE_POOL_A` | static | ends on 0xFFFFFFFF |
| `0x007ECAE4` | `NFSU2_AI_ENGINE_POOL_B` | static | second AI engine sound record pool |
| `0x007ECB14` | `NFSU2_AI_ENGINE_POOL_C` | static | third AI engine sound record pool |
| `0x007ECD08` | `NFSU2_MUS_PATH_PTR` | static | > "PFData/ MusicSFX.mus" |
| `0x007ECD10` | `NFSU2_MPF_PATH_PTR` | static | pointer to "PFData/MusicSFX.mpf" path string |
| `0x007ECD80` | `NFSU2_TRAX_ENTRIES` | static | traxEntries, 27 x 0x10 |
| `0x007ECF30` | `NFSU2_TRAX_ENTRIES_END` | static | end of the EA Trax entry table (exclusive) |
| `0x007ED0DC` | `NFSU2_MIX_SCENES` | static | mix scene record table, ten {name, id} records |
| `0x007ED138` | `NFSU2_MIX_SCENE_BASE` | static | the SndBase record |
| `0x007ED148` | `NFSU2_AUDIO_FILE_TABLE` | static | src2: 58 entries, six .csi then 12 directories then 40 bank names |
| `0x007ED230` | `NFSU2_AUDIO_FILE_TABLE_END` | static | the 0xFFFFFFFF |
| `0x007EDE4C` | `NFSU2_MIXMAP_TABLE` | static | table of the four .mxb mixmaps |
| `0x007F0DE0` | `NFSU2_ENGINE_TABLE` | static | engine sound records; 43 x 0x4C bytes |
| `0x007F1AA8` | `NFSU2_ENGINE_DECEL_TABLE` | static | deceleration grain set records; 37 x 0x34 bytes |
| `0x007F2230` | `NFSU2_AUDIO_CAR_TABLE` | static | 12 bytes per (car, upgrade level) |
| `0x007F2860` | `NFSU2_GEAR_TABLE` | static | gear sound records; 18 x 0x60 bytes |
| `0x007F3338` | `NFSU2_TURBO_TABLE` | static | turbo sound records; 15 x 0x18 bytes |
| `0x007F4348` | `NFSU2_ICON_SPRITE_NAMES` | static | table of 15 map-icon sprite name strings |
| `0x007F66A0` | `NFSU2_SAVE_LEAF_PTR` | used | char* save leaf; 1 reader, 0x004A9C80 |
| `0x007F7DC8` | `NFSU2_FNG_REGISTRY` | static | fngdata, 180 x 0x1C |
| `0x007F9178` | `NFSU2_FENGPOOL_INDEX` | static | FEng pool id (reads 2); aliases the registry end address |
| `0x007F9178` | `NFSU2_FNG_REGISTRY_END` | static | EXCLUSIVE, and it is live data |
| `0x007F917C` | `NFSU2_FENGPOOL_SIZE` | static | FEng pool size in bytes; reads 400,000 |
| `0x007F9438` | `NFSU2_FE_SOUND_EVENTS` | static | 25 rows, UNREAD |
| `0x007F9500` | `NFSU2_FE_SOUND_WIDGETS` | static | 27 rows, UNREAD |
| `0x007FA1B0` | `NFSU2_CUSTOMIZE_SCREENS` | static | const char*[19] |
| `0x007FA1C8` | `NFSU2_PKG_FNG_NAME` | used | char* -> "UI_Choose- PerformancePackage.fng" |
| `0x007FA1CC` | `NFSU2_BUY_FNG_NAME` | observed | char* -> "UI_Buy- PerformanceParts.fng" |
| `0x007FA238` | `NFSU2_VISUAL_REP_BANDS` | static | {rating,points}[11] |
| `0x007FA288` | `NFSU2_VISUAL_REP_CAP` | static | maximum star rating (10) |
| `0x007FA28C` | `NFSU2_VISUAL_REP_MAXPTS` | static | 5000; >= this returns the cap without banding |
| `0x007FA290` | `NFSU2_VISUAL_REP_FORCE` | static | f32; off only while == NFSU2_F32_MINUS_ONE. NOTHING writes it |
| `0x007FA858` | `NFSU2_BINSECTION_LOAD_TABLE` | static | static fallback table of 36 bin section loaders |
| `0x007FA8E8` | `NFSU2_BINSECTION_UNLOAD_TABLE` | static | the parallel table |
| `0x007FA9C8` | `NFSU2_CARS_BUDGET_KB_2` | used | the second copy |
| `0x007FA9D4` | `NFSU2_CARS_BUDGET_KB` | used | u32[3], {11000,9000,16000} |
| `0x007FA9E0` | `NFSU2_GAMEFLOW_STATE_NAMES` | used | 10 x char*, to 0x0079FFD4 |
| `0x007FAAA8` | `NFSU2_AUDIO_ENABLED` | static | sizes the pool and gates the demux |
| `0x007FB960` | `NFSU2_CHEAT_TABLE` | static | nfsu2_cheat[20] |
| `0x007FBD70` | `NFSU2_CHEAT_TABLE_END` | static | end of the cheat table (exclusive); no slack after it |
| `0x007FBDBC` | `NFSU2_EA_HOSTNAME` | static | the one matchmaking host; the note above quotes it |
| `0x007FBDDC` | `NFSU2_LOCAL_ADDRESS` | static | char[16], WRITABLE |
| `0x007FBDFC` | `NFSU2_PORT_RACE_SESSION` | used | u16 race session port, value 3658 |
| `0x007FBE00` | `NFSU2_PORT_EA_LOBBY` | static | someOLNetworkPort, a u16: 20920 |
| `0x007FBE04` | `NFSU2_PORT_LOCAL_LOBBY` | static | someLANNetworkPort, a u16: 9900 |
| `0x007FC808` | `NFSU2_PROP_CLASS_NAMES` | static | char *[19]: the prop class names, CHAIR .. GARBAGE_BAG |
| `0x00800DFC` | `NFSU2_TILE_GRID_WIDTH` | used | tile grid width in tiles; runtime value, read it live |
| `0x00800E00` | `NFSU2_NAME_GATE_TABLE` | used | stride 8, 3 entries |
| `0x00802170` | `NFSU2_RC_STATE_NAMES` | static | 9 x char*, RCSTATE_NONE .. TUTORIAL |
| `0x008021CC` | `NFSU2_RELOCATE_SPEED` | static | f32 8.0: the type-3 relocate speed and the forced-reset speed cap |
| `0x0080222C` | `NFSU2_RACE_RESULT_CODES` | static | index 12 is the online disconnect |
| `0x00802DE8` | `NFSU2_CAR_SLOT_ID_NAMES` | used | table of the 170 car slot id names |
| `0x0082802C` | `NFSU2_POOL_SELECTOR_TABLE` | static | u32[8], indexed by tag & 7 at 0x004403C1 |
| `0x00828050` | `NFSU2_BINSECTION_BUCKETS` | static | 64 chained buckets |
| `0x00828154` | `NFSU2_POOLS_BY_ID` | static | the second index: pointers to the records |
| `0x00828218` | `NFSU2_POOLS` | used | memory pool record array base; stride 0x58 |
| `0x00828218` | `NFSU2_POOL_MAIN` | used | pool record for "Main Pool" |
| `0x008282C8` | `NFSU2_POOL_FENG` | used | "FEngMemoryPool" |
| `0x00828320` | `NFSU2_POOL_ONLINE` | used | pool record for "Online" |
| `0x00828378` | `NFSU2_POOL_CARS` | used | pool record for "Cars" |
| `0x008283D0` | `NFSU2_POOL_LANGUAGE` | used | "LanguageMemoryPool" |
| `0x00828428` | `NFSU2_POOL_AUDIO` | used | "Audio Memory Pool" |
| `0x008284D8` | `NFSU2_POOLS_END` | static | end of the pool record array (exclusive) |
| `0x00828649` | `NFSU2_ICE_NEGATE_Y` | static | u8: non-zero negates the y of every camera key vector |
| `0x0082A5A0` | `NFSU2_AI_ENGINE_RESIDENT` | static | the six resident AI engine sound records |
| `0x0082AF34` | `NFSU2_AUDIO_SLOTPOOLS` | static | handles of the seven mixer slot pools |
| `0x0082AFD4` | `NFSU2_MUSIC_OVERRIDE` | static | track override; anything but -1 freezes auto-advance |
| `0x0082B884` | `NFSU2_AUDIO_MANAGER` | static | soundEffectSystem? |
| `0x0082B974` | `NFSU2_AUDIO_MUSIC_MANAGER` | static | the music/stream object; +0x17C is the stream handle |
| `0x0082BC4C` | `NFSU2_AUDIO_DEBUG_ENABLE` | static | audio debug-log flag; zero in retail, nonzero logs mixer |
| `0x0082BEA0` | `NFSU2_POSPARAM_VOLUMES` | static | Volumes parameter: 0..-12, only L4RB |
| `0x0082C5E8` | `NFSU2_POSPARAM_REVERB` | static | Reverb parameter: preset, unused, level |
| `0x0082C6D4` | `NFSU2_AUDIO_POOL_BLOCK` | static | block pointer of the Audio Memory Pool |
| `0x0082C6D8` | `NFSU2_AUDIO_POOL_SIZE` | static | the computed size |
| `0x0082C710` | `NFSU2_POSPARAM_AMBIENCE` | static | Ambience parameter: ambience id 0..20 |
| `0x0082CB3C` | `NFSU2_AI_ENGINE_CURSOR` | static | cursor into the AI engine sound picks |
| `0x0082CC24` | `NFSU2_FRAME_SCRATCH_A` | static | pointer to scratch buffer A |
| `0x0082CC28` | `NFSU2_FRAME_SCRATCH_B` | static | pointer to scratch buffer B |
| `0x0082DA54` | `NFSU2_FRAME_SCRATCH_SIZE` | static | size of each scratch buffer, 0x64000 stock |
| `0x0082DB0C` | `NFSU2_TEXTURE_PACK_POOL` | static | pool of texture pack items, one per pack |
| `0x0082DBC8` | `NFSU2_GEOMETRY_LOADER` | used | the object itself |
| `0x00830D08` | `NFSU2_EMITTER_DEF_LIST` | static | emitter definition list head |
| `0x00830D14` | `NFSU2_LIGHT_PACKS` | static | loaded light packs |
| `0x00830D1C` | `NFSU2_GEOMETRY_LIST_HEAD` | used | self-terminating, like the group list |
| `0x00830D20` | `NFSU2_GEOMETRY_LIST_TAIL` | used | tail of the global geometry chunk list |
| `0x0083579C` | `NFSU2_TEXTURE_LOADER` | used | the object itself |
| `0x00836324` | `NFSU2_RESUME_FLAG` | static | read only by the crib MessageHandler |
| `0x00836370` | `NFSU2_LOGIN_FLOW` | static | ol836370: a POINTER |
| `0x00836498` | `NFSU2_SAVE_DEVICE_ANCHOR` | used | struct836498; 138 refs |
| `0x008364D4` | `NFSU2_ICON_LIST_OBJECT` | used | map/world icon list object (cached) |
| `0x00837B90` | `NFSU2_PART_PRICE_TABLE` | used | bin34A15_C; +0x08 price |
| `0x00837D30` | `NFSU2_SLOT_TO_UPGRADE` | used | car slot id -> upgrade gate id; u32[170] in BSS |
| `0x00837FE0` | `NFSU2_SOUND_MATRIX` | static | soundIdBanks, 26 x 27 |
| `0x0083829E` | `NFSU2_SOUND_MATRIX_END` | static | exclusive, 702 bytes |
| `0x008383B4` | `NFSU2_DLG_SUPPRESS_FLAG` | used | u8 flag that suppresses dialogs |
| `0x008383C0` | `NFSU2_LANG_ANCHOR` | used | the table's statics |
| `0x008383C8` | `NFSU2_CHEAT_CAREER_NEVER` | static | the DoCareerCheat(0) arm; unreachable in retail |
| `0x008383D0` | `NFSU2_LANG_COUNT` | used | 3925 for English |
| `0x008383D4` | `NFSU2_LANG_BLOB` | used | the string blob |
| `0x008383D8` | `NFSU2_LANG_ENTRIES` | used | u32 hash,u32 text* |
| `0x008383E0` | `NFSU2_CAREER_RACES` | used | pointer to the career race table |
| `0x008383E4` | `NFSU2_CAREER_RACE_COUNT` | used | numCareerRaces, 224 |
| `0x008383F0` | `NFSU2_CAREER_SHOPS` | used | pointer to the career shop table |
| `0x008383F4` | `NFSU2_CAREER_SHOP_COUNT` | used | numCareerShops, 24 |
| `0x008383F8` | `NFSU2_PART_DATA` | used | bin34A15, 30 groups |
| `0x008383FC` | `NFSU2_PART_DATA_COUNT` | used | number of part groups in the part data table (30) |
| `0x00838400` | `NFSU2_PART_BRANDS` | used | bin34A14, 35 rows |
| `0x00838404` | `NFSU2_PART_BRAND_COUNT` | used | 35, stride 0x44 |
| `0x00838408` | `NFSU2_SHOWCASE_RECORD_COUNT` | used | number of showcase records (stride 0x40) |
| `0x0083840C` | `NFSU2_SHOWCASE_RECORDS` | used | bin34A16, stride 0x40 |
| `0x00838410` | `NFSU2_SPONSOR_COUNT` | used | numCareerSponsors |
| `0x00838414` | `NFSU2_SPONSORS` | used | careerSponsors |
| `0x00838418` | `NFSU2_STAGE_SETTINGS_COUNT` | static | stage settings row count, size / 0x50 |
| `0x0083841C` | `NFSU2_STAGE_SETTINGS_TABLE` | static | stage settings rows, a pointer into bin 0x34A18 |
| `0x00838420` | `NFSU2_SHOWCASE_OFFER_COUNT` | used | number of showcase offers (28) |
| `0x00838424` | `NFSU2_SHOWCASE_OFFERS` | used | showcase offer table: 28 rows, stride 0x18 |
| `0x00838428` | `NFSU2_STRING_POOL` | used | careerStringPool |
| `0x0083842C` | `NFSU2_STRING_POOL_SIZE` | static | size in bytes of the career string pool (10492) |
| `0x00838438` | `NFSU2_CAR_UNLOCKS` | used | carUnlockEntries |
| `0x0083843C` | `NFSU2_CAR_UNLOCK_COUNT` | used | numCarUnlockEntries |
| `0x00838441` | `NFSU2_SHOW_ALL_HIDDEN_SHOPS` | observed | tested AFTER the stage-0 clause, so it does NOT override it |
| `0x00838450` | `NFSU2_SMS_COUNT` | static | number of SMS records in the message table |
| `0x00838454` | `NFSU2_SMS_BASE` | static | base pointer of the SMS record table |
| `0x00838458` | `NFSU2_UNIQUES_SHOP_CACHE` | static | CareerShop*, lazy |
| `0x0083845C` | `NFSU2_UPGRADE_UNLOCKS` | used | 86 rows, stride 0x28 |
| `0x00838460` | `NFSU2_UPGRADE_UNLOCK_COUNT` | used | number of upgrade unlock rows (86) |
| `0x00838464` | `NFSU2_UNLOCK_ALL_THINGS` | used | ignores unlock+region |
| `0x00838470` | `NFSU2_TRAFFIC_CARS_BUYABLE` | observed | u8; lets carType 2 into stockCars[] |
| `0x008384A4` | `NFSU2_FENGPOOL_ARENA` | static | written once, read by no instruction |
| `0x008384B0` | `NFSU2_LEVEL_SORTER_POOL` | static | pLevelSorterSlotPool |
| `0x008384C4` | `NFSU2_UI_DATA` | used | pointer to the UI data block |
| `0x008384C8` | `NFSU2_PENDING_SCREEN_NAME` | static | pointer to the name of the next screen to load |
| `0x0083855B` | `NFSU2_PERF_ROW_LOCKED` | used | u8; the row action sets it (0x0055A240) and ignores accept while set |
| `0x0083855D` | `NFSU2_PKG_ROW_LOCKED` | used | u8 bBrowsingIndividualParts: parts screen open over the package screen |
| `0x00838590` | `NFSU2_GPS_MANAGER` | used | GPS manager object |
| `0x00838974` | `NFSU2_DLG_CURRENT` | used | u32, 0 = none up |
| `0x0083898C` | `NFSU2_CAR_CUSTOMIZE_MODE` | used | currentCarCustomizeMode; 0 shop, 1 garage |
| `0x00838990` | `NFSU2_CUSTOMIZE_CATEGORY` | static | current shop category, 0..6; not the customize mode |
| `0x008389AC` | `NFSU2_PENDING_SHOP_CAR` | static | the unchecked store |
| `0x008392C0` | `NFSU2_MENUCAR_FRONTEND` | used | the frontend one |
| `0x0083A540` | `NFSU2_DYNO_SESSION_PTR` | static | VALID ONLY DURING a dyno session |
| `0x0083A63C` | `NFSU2_DYNO_PRESET_INDEX` | static | current dyno preset index, 0..4 |
| `0x0083A9D0` | `NFSU2_PROFILE_DATA` | used | global profile data structure |
| `0x0083AA58` | `NFSU2_TRAX_SHUFFLE` | static | == NFSU2_PROFILE_DATA + 0x88; copied into the music object's +0x98 |
| `0x0083ACB8` | `NFSU2_TRAX_CONFIG` | static | 27 x 0x08, and it is NFSU2_PROFILE_DATA + 0x2E8 |
| `0x0083AD90` | `NFSU2_CAR_COLLECTION` | used | car collection object (the this pointer) |
| `0x00840ED8` | `NFSU2_CARECAR_ISLOCKED_0` | used | careerCars[0]+0x7F4; slot i is + i*0x7F8 |
| `0x00842EBC` | `NFSU2_CARECAR_COUNT_ABS` | used | = collection+0x812C |
| `0x008458DC` | `NFSU2_CAR_COLLECTION_P2` | used | player 1; the literal appears at 0x005348A7 |
| `0x00850078` | `NFSU2_GAME_MODE_BITS` | used | current game mode, one bit at a time; compare with == |
| `0x008500C7` | `NFSU2_LAN_IS_HOST` | used | 1 host, 0 join |
| `0x0085AD40` | `NFSU2_CAREER` | used | struct Career, one instance, size 0x8A0C |
| `0x0085B340` | `NFSU2_ENGAGE_MARKERS` | used | career + 0x0600 |
| `0x0085B540` | `NFSU2_MONEY_MARKERS` | used | career + 0x0800 |
| `0x00860A60` | `NFSU2_SMS_LIST_OBJECT` | used | the `this` the game passes at 0x005289BE |
| `0x00861E74` | `NFSU2_PLAYER_CASH` | used | career + 0x7134 |
| `0x00861F08` | `NFSU2_OFFERED` | used | career + 0x71C8: THE list |
| `0x00862018` | `NFSU2_STAGE0_SETTINGS_OBJ` | used | career + 0x72D8 = &stage[0]; the `this` for IncrementStageIfFinished |
| `0x00862118` | `NFSU2_STAGE_SETTINGS` | used | stage[n].settings, step 0x104: a POINTER each |
| `0x00862838` | `NFSU2_CURRENT_STAGE` | used | career + 0x7AF8. Also selects BARRIERS_CAREER%d |
| `0x0086283C` | `NFSU2_LOG_COUNT` | used | career + 0x7AFC |
| `0x00862840` | `NFSU2_LOG` | used | career + 0x7B00 |
| `0x00863444` | `NFSU2_SHOP_PROX_MARKER` | used | == Career+0x8704 |
| `0x00863448` | `NFSU2_PROX_ACTIVE_RACE` | used | Career+0x8708: committed CareerRace* an accept starts |
| `0x0086344C` | `NFSU2_SHOP_PROX_SHOP` | used | == Career+0x870C |
| `0x0086345C` | `NFSU2_PROX_STAGE_RACE` | used | Career+0x871C: staged CareerRace* of the proximity state |
| `0x00863484` | `NFSU2_CAREER_POS_VALID` | used | career + 0x8744 |
| `0x00863490` | `NFSU2_CAREER_CARPOS` | used | career + 0x8750 |
| `0x008634A0` | `NFSU2_CAREER_CARANGLE` | used | career + 0x8760 |
| `0x008634A8` | `NFSU2_MONEY_ID_COLLECTED` | used | u8[256] collected flags, indexed by money marker id |
| `0x00863661` | `NFSU2_STAGE_ANNOUNCE_LATCH` | used | set by IncrementCurrentStage |
| `0x008637B0` | `NFSU2_FE_PACKAGE_LIST` | used | SomethingUI, the loaded-package list |
| `0x008637B8` | `NFSU2_FE_PACKAGE_LIST_TAIL` | static | tail of the loaded frontend package list |
| `0x008638C0` | `NFSU2_CAR_RATING_STRUCT` | used | working structure for the current car's star rating |
| `0x008638E0` | `NFSU2_CAR_RATING` | used | COMMITTED (also F8) |
| `0x008638E4` | `NFSU2_CAR_RATING_PREVIEW` | used | on-screen (also FC) |
| `0x008641F4` | `NFSU2_CAREER_TABLES_BOUND` | static | once-flag: set when the career tables are bound, never cleared |
| `0x00864218` | `NFSU2_FE_SCRATCH` | static | the 1 KB vsprintf buffer |
| `0x00864F24` | `NFSU2_GAME_REGION` | used | _gameRegion; picks which car-unlock column |
| `0x00864F58` | `NFSU2_ONESHOT_FN` | static | one-shot callback: void __cdecl fn(arg), cleared before it runs |
| `0x00864F5C` | `NFSU2_ONESHOT_ARG` | static | one-shot callback argument |
| `0x0086512C` | `NFSU2_CHEAT_MONEY_200` | static | extra-money cheat string "regmybank" |
| `0x00865130` | `NFSU2_CHEAT_MONEY_1000` | static | extra-money cheat string "ordermebaby" |
| `0x0086515C` | `NFSU2_GAMEFLOW_LOADDESC` | used | object a gameflow state handler runs on; +0x08/+0x0C = load |
| `0x00865198` | `NFSU2_FRAME_TIME` | static | frameTimeSecondsFor?? |
| `0x00865480` | `NFSU2_GF_BLOCK` | static | containing block |
| `0x00865484` | `NFSU2_GF_PENDING` | used | pending gameflow handler pointer; write it last to fire |
| `0x00865488` | `NFSU2_GF_ARG` | used | argument slot passed to the pending gameflow handler |
| `0x0086548C` | `NFSU2_GF_NAME` | static | a debug string slot |
| `0x00865490` | `NFSU2_GF_POST_DRAIN_HOOK` | static | free, never written |
| `0x008654A4` | `NFSU2_GAMEFLOW_STATE` | used | current gameflow state, 0-9; 6 = RACING |
| `0x00865930` | `NFSU2_CHEAT_INPUT` | static | the one instance |
| `0x00865934` | `NFSU2_CHEAT_GATE_BYTE` | static | == screen + 0x04 |
| `0x00866634` | `NFSU2_CHEATS_INITIALISED` | static | bit 0 is InitCheats' once-guard |
| `0x0086AD78` | `NFSU2_SMOKEABLE_BITS` | static | 4096 bits |
| `0x0086B0C8` | `NFSU2_CAR_NAME_TABLE` | used | car-name table base; 46 entries of {id, name ptr} |
| `0x0086B23C` | `NFSU2_CAR_NAME_TABLE_END` | static | end of the car-name table |
| `0x0086B2E0` | `NFSU2_PHYS_POOL_RIGIDBODY` | static | rigid body pool pointer; N+0x20 instances |
| `0x0086B2E4` | `NFSU2_PHYS_POOL_STEERING` | static | steering pool pointer; N instances |
| `0x0086B2E8` | `NFSU2_PHYS_POOL_WHEEL` | static | wheel pool pointer; N*4 instances (per wheel) |
| `0x0086B2EC` | `NFSU2_PHYS_POOL_ENGINE` | static | engine pool pointer; N instances |
| `0x0086B2F0` | `NFSU2_PHYS_POOL_DRIVETRAIN` | static | drivetrain pool pointer; N instances |
| `0x0086B2F4` | `NFSU2_PHYS_POOL_AERO` | static | aerodynamics pool pointer; N instances |
| `0x0086B2F8` | `NFSU2_PHYS_POOL_SUSPENSION` | static | suspension pool pointer; N*4 instances (per wheel) |
| `0x0086B2FC` | `NFSU2_PHYS_POOL_MELLOVATOR` | static | Mellovator pool pointer; N instances |
| `0x0086B300` | `NFSU2_PHYS_POOL_MELLOWMOVER` | static | MellowMover pool pointer; N instances |
| `0x0086B304` | `NFSU2_PHYS_POOL_NULLMOVER` | static | NullMover pool pointer; N instances |
| `0x0086B340` | `NFSU2_DYNO_RANGE_TABLE` | static | dyno range table base; bin 0x34A1A rows |
| `0x0086B344` | `NFSU2_DYNO_RANGE_COUNT` | static | numBin34A1A; 62 |
| `0x0086B4C0` | `NFSU2_PROP_CHUNKS` | static | list, by first |
| `0x0086B598` | `NFSU2_SHAPE_LIST` | static | every loaded head |
| `0x0086B5A8` | `NFSU2_PROP_DEFS_LIST` | static | list of 0x34026 |
| `0x00870974` | `NFSU2_D3D9_DEVICE` | used | _IDirect3DDevice9ptr |
| `0x00870988` | `NFSU2_APP_ACTIVE` | used | u32 WM_ACTIVATEAPP wParam; 0 parks the message pump in GetMessageA |
| `0x00883DAC` | `NFSU2_TRACK_INFO` | used | track info record; +0x8A s16 is the track id |
| `0x00883DB0` | `NFSU2_LINK_BASE` | used | AI/GPS graph link array base pointer |
| `0x00883DB4` | `NFSU2_LINK_COUNT_WORKING` | used | post-prune, 3245 typical |
| `0x00883DB8` | `NFSU2_LINK_COUNT_PRISTINE` | used | 3289, loaders only |
| `0x00883DF0` | `NFSU2_DESC_BASE` | used | zero-copy into the chunk |
| `0x00883DF4` | `NFSU2_DESC_COUNT` | used | number of scenery descriptors (6431) |
| `0x00883E80` | `NFSU2_ZONE_LISTS` | static | list head of the 0x34153 records |
| `0x00883E90` | `NFSU2_ZONE_GROUP_LISTS` | static | list head of the 0x34155 records |
| `0x00883E98` | `NFSU2_TRACK_SECTION_LISTS` | static | list head of the 0x34154 records |
| `0x00883EC0` | `NFSU2_SCENERY_SECTIONS` | used | by desc->sectionIdx |
| `0x0088A2AC` | `NFSU2_COLL_HANDLER_ENTRY` | static | binSectionHandlerMagic MapEntry80034130 |
| `0x0088A2C0` | `NFSU2_POSPARAM_HORIZON_FOG` | static | Horizon Fog Visibility parameter (smoothed pair) |
| `0x0088A320` | `NFSU2_GRAPH_MANAGER` | used | AI/GPS graph object base |
| `0x0088A334` | `NFSU2_GRAPH_NODES` | used | graph node pointer array, 2048 slots; only ever read |
| `0x0088EA08` | `NFSU2_POSPARAM_SUNRISE_TINT` | static | Sunrise Screen Tint parameter, 7 floats (smoothed pair) |
| `0x0088EB00` | `NFSU2_TRACK_STREAMER` | used | track streamer object |
| `0x0088F19C` | `NFSU2_RCMP_ARENA_PTR` | used | holds the START |
| `0x0088F210` | `NFSU2_POSPARAM_NIGHT_TINT` | static | Night Screen Tint parameter, 7 floats (smoothed pair) |
| `0x0088F234` | `NFSU2_PLAYER_POS` | used | the player position global; agrees with the car walk |
| `0x0088F298` | `NFSU2_PATHS_DATA` | static | struct base, size 0x4A0 |
| `0x0088F2B0` | `NFSU2_TRACK_LENGTH` | used | float T, per track |
| `0x0088F2BE` | `NFSU2_PROP_GATE` | used | picks which loop |
| `0x0088F2C0` | `NFSU2_PATHS_ROUTE_ID` | static | PathsData + 0x28: the route definition id, the %d of BARRIERS_%d |
| `0x0088F730` | `NFSU2_BARRIER_COUNT` | used | == PathsData+0x498 |
| `0x0088F734` | `NFSU2_BARRIER_BASE` | used | == PathsData+0x49C |
| `0x0088F760` | `NFSU2_GROUP_LIST_HEAD` | used | the list's own terminator |
| `0x0088F764` | `NFSU2_GROUP_LIST_TAIL` | used | tail pointer of the barrier group list |
| `0x0088F768` | `NFSU2_COLL_MANAGER` | used | collision manager object base |
| `0x0088F770` | `NFSU2_COLL_SECTIONS` | used | manager+0x08, [0x208] |
| `0x0088FF90` | `NFSU2_REGISTRY_COUNT` | used | == manager+0x828, 126 |
| `0x0088FF94` | `NFSU2_REGISTRY_BASE` | used | == manager+0x82C |
| `0x0088FFA0` | `NFSU2_POINT_PACKS` | static | loaded point packs |
| `0x00890080` | `NFSU2_WORLD` | used | pointer to the World object |
| `0x00890084` | `NFSU2_WORLD_FREEZE` | static | nonzero holds the world sim each frame; untested |
| `0x00890088` | `NFSU2_WORLD_STEP` | static | nonzero runs one sim frame despite FREEZE, then cleared; untested |
| `0x008900AC` | `NFSU2_LIVE_CAR_SINGLETON` | static | >[+0x04] is the live car; +0x60/64/68 position, +0x40C heading |
| `0x008900B4` | `NFSU2_MARKERPROC_ARRAY` | used | marker-processing objects, one per local player (2) |
| `0x008900BC` | `NFSU2_MARKERPROC_COUNT` | static | number of marker-processing objects |
| `0x008900CE` | `NFSU2_HOTPOS_REQUEST` | used | hot-position request byte; driving it misbehaves |
| `0x008900D8` | `NFSU2_RACECOORD` | static | RaceCoordinator*; first dword is its state 0..8 |
| `0x008900DC` | `NFSU2_RC_NODE_POOL` | static | SlotPool* of 8 x 0x10 RaceCoordinator message nodes, fixed size |
| `0x00890120` | `NFSU2_SERVERDLL_START` | used | _serverdll_StartServer |
| `0x00890124` | `NFSU2_SERVERDLL_STOP` | used | cached StopServer proc from server.dll |
| `0x00890128` | `NFSU2_SERVERDLL_RUNNING` | used | cached IsServerRunning proc from server.dll |
| `0x00890140` | `NFSU2_HOTPOS_DEST` | static | hot-position destination; moving cars this way misbehaves |
| `0x00890160` | `NFSU2_WORLD_CAR_INSTANCES` | used | in-world car instance array base; 22 x 0x940 |
| `0x008901B0` | `NFSU2_PLAYER_TUNED_SPEC` | static | = 0x00890160 + 0x20 + 0x30 |
| `0x0089CF48` | `NFSU2_NETWORK_SINGLETON` | static | the network singleton object |
| `0x0089E7A0` | `NFSU2_RACE_PARAMETERS` | used | race parameters; first dword is the track id |
| `0x0089E7B0` | `NFSU2_RACE_TYPE` | used | current race type; 0 = free roam |
| `0x0089E7F8` | `NFSU2_RACE_CATCHUP` | static | catch-up switch, RaceParameters+0x58; 1 in career |
| `0x0089E814` | `NFSU2_PHYS_POOL_N` | static | instance count |
| `0x0089E838` | `NFSU2_POSPARAM_LIST` | static | list head of the registered parameter objects |
| `0x0089E844` | `NFSU2_POSMAP_GROUPS` | static | list head of the loaded maps (nfsu2_posmap_group) |
| `0x0089E850` | `NFSU2_FOG_BLOCK` | static | fog parameters: start, density, colour |
| `0x008A1CB0` | `NFSU2_CAR_PART_POOL` | used | part name string pool pointer (bin 0x34606) |
| `0x008A1CB4` | `NFSU2_CAR_PART_POOL_SIZE` | used | its byte length |
| `0x008A1CB8` | `NFSU2_CAR_PART_OWNERS` | used | part owner hash array pointer (bin 0x3460B) |
| `0x008A1CBC` | `NFSU2_CAR_PART_N_OWNERS` | used | number of part owners: 75 |
| `0x008A1CC0` | `NFSU2_CAR_PART_TABLE` | used | car part records base; 12167 x 14 bytes (bin 0x34604) |
| `0x008A1CC4` | `NFSU2_CAR_PART_NAMES` | used | part name record array pointer (bin 0x3460A) |
| `0x008A1CCC` | `NFSU2_CARTYPE_ARRAY_PTR` | used | > CarTypeInfo[46] |
| `0x008A1D70` | `NFSU2_FOG_OVERRIDE` | static | non-zero: constant fog replaces the maps |
| `0x008A1E30` | `NFSU2_POSPARAM_RAIN_FOG` | static | Night Raining Fog parameter, 8 floats (smoothed pair) |
| `0x008A1E90` | `NFSU2_POSPARAM_NORMAL_FOG` | static | Normal Fog parameter, 8 floats (smoothed pair) |
| `0x008A1F28` | `NFSU2_POSPARAM_RAIN` | static | Rain parameter: intensity, duty |
| `0x008A2B68` | `NFSU2_CAR_PART_DB` | used | the list head the loader links into, 0x636FB4 |
| `0x008A3180` | `NFSU2_POSPARAM_WIND` | static | Wind parameter: f1 = direction in degrees |
| `0x008A31F0` | `NFSU2_POSPARAM_NIGHT_FOG` | static | Night Normal Fog parameter, 8 floats (smoothed pair) |
| `0x008A3250` | `NFSU2_POSPARAM_FOG_BLEND` | static | Fog Blend Distance parameter (pair, 0x1C apart) |
| `0x008F5000` | `NFSU2_SECTION_ORPHAN_RELOC` | static | fifth PE section: mapped RW, unreferenced by code |

## Strings

21 entries.

| address | name | tag | note |
|---|---|---|---|
| `0x00783FE5` | `NFSU2_STR_EMPTY` | used | emptyString, "" |
| `0x00789AF4` | `NFSU2_STR_PLAYWHEN_IG` | static | "IG" play-when string (in-game tracks) |
| `0x00789BD8` | `NFSU2_STR_PLAYWHEN_FE` | static | "FE" play-when string (frontend tracks) |
| `0x0078E8F4` | `NFSU2_STR_SAVE_LEAF` | used | "NFS Underground 2" |
| `0x0078F21C` | `NFSU2_STR_UNHIGHLIGHT` | used | string "UnHighlight" |
| `0x0078F744` | `NFSU2_STR_MONEY_FMT` | used | "%$d": '$' is the grouping flag: 1500 -> "1,500" |
| `0x0078FA24` | `NFSU2_STR_DLG_SMALL` | used | "GenericDialog_- SMALL.fng" |
| `0x0078FEB8` | `NFSU2_STR_DIM` | used | string "Dim" |
| `0x00790CEC` | `NFSU2_STR_UNDIM` | used | string "UnDim" |
| `0x00798C88` | `NFSU2_STR_ONLINE_PLAYER_FMT` | static | format string for ONLINE_PLAYER_%d element names |
| `0x0079AFE0` | `NFSU2_STR_DDAY_EVENT_B` | static | "DDAY_EVENT_B" |
| `0x0079AFF0` | `NFSU2_STR_DDAY_EVENT_A` | static | "DDAY_EVENT_A" |
| `0x0079B5F8` | `NFSU2_STR_PURCHASED` | used | "Purchased", the grey row's FNG colour |
| `0x0079D2EC` | `NFSU2_STR_DIM2` | used | string "Dim2" |
| `0x0079D7D8` | `NFSU2_STR_UNDIM2` | used | string "UnDim2" |
| `0x007A0780` | `NFSU2_STR_PLAYER_BARRIERS` | static | "PLAYER_BARRIERS_%d" |
| `0x007A0794` | `NFSU2_STR_BARRIERS` | static | barrier group-name format string "BARRIERS_%d" |
| `0x007A0D24` | `NFSU2_STR_GLOBALB_BUN` | used | "GLOBAL\GLOBALB.BUN" |
| `0x007A0D38` | `NFSU2_STR_GLOBALB_LZC` | used | "GLOBAL\GLOBALB.LZC" |
| `0x007A11B4` | `NFSU2_STR_RACE_MSG_NAMES` | static | MSG_<R\|U>_<SC\|CS\|BI> _<NAME>, in the clear |
| `0x007D28AC` | `NFSU2_STR_GMUTIL` | static | the SDK's own tag; its wire format is $TAG=value with 4-char tags |

## String hashes

47 entries.

| value | name | tag | note |
|---|---|---|---|
| `0x0000061C` | `NFSU2_LABEL_NO` | used | string hash of the "NO" button label |
| `0x0000F770` | `NFSU2_LABEL_YES` | used | cshash "YES", a 2-button dialog's label |
| `0x001C8929` | `NFSU2_HASH_POSMAP_RAIN` | static | map hash "Rain" |
| `0x001D5D4F` | `NFSU2_HASH_TRIGGER_TREE` | static | cshash TREE |
| `0x001F69B1` | `NFSU2_HASH_POSMAP_WIND` | static | map hash "Wind" |
| `0x00865598` | `NFSU2_INTRO_NIS_HASH` | static | cshash("CareerNis1") 0x346D604C, stored at static init |
| `0x0380B632` | `NFSU2_HASH_PKG_PRICE` | used | package price label |
| `0x09F00F07` | `NFSU2_MSG_PERF_BUY` | static | the purchase confirm |
| `0x0C407210` | `NFSU2_MSG_UI_ACCEPT` | used | the accept message |
| `0x1DA6ACA4` | `NFSU2_HASH_POSMAP_NORMAL_FOG` | static | map hash "Normal Fog" |
| `0x272EBEBA` | `NFSU2_LABEL_CAR_LOT_MUST_BUY` | observed | the refusal string |
| `0x2C0E485A` | `NFSU2_FEMSG_BACK_TO_MAIN` | static | handled by BaseNotify itself |
| `0x2D6C6D87` | `NFSU2_HASH_POSMAP_SUNRISE_TINT` | static | map hash "Sunrise Screen Tint" |
| `0x3B055833` | `NFSU2_HASH_POSMAP_AMBIENCE` | static | map hash "Ambience" |
| `0x47FF4E7C` | `NFSU2_HASH_FNG_ROOT` | used | the element hash the screens animate; 299 sites |
| `0x51123592` | `NFSU2_MSG_PERF_INSTALL` | static | the install confirm |
| `0x54F62E8B` | `NFSU2_HASH_POSMAP_FOG_BLEND` | static | map hash "Fog Blend Distance" |
| `0x55446B8F` | `NFSU2_HASH_CRIB_1` | static | career shop index 18 |
| `0x5AE1D9E5` | `NFSU2_LABEL_TUNING_CIRCUIT` | static | label hash for 'Tuning Circuit' |
| `0x5B4967F0` | `NFSU2_LABEL_TUNING_DRAG` | static | label hash for 'Tuning Drag' |
| `0x5ECA113D` | `NFSU2_FEMSG_SWITCHED_AWAY` | static | sent by NFSU2_FN_SWITCH_PACKAGES |
| `0x72F66B23` | `NFSU2_HASH_TRIGGER_PILLAR` | static | cshash PILLAR |
| `0x79B2E325` | `NFSU2_HASH_POSMAP_REVERB` | static | map hash "Reverb" |
| `0x7A52D316` | `NFSU2_HASH_POSMAP_UNNAMED` | static | map hash, name unknown; empty in every world |
| `0x7FC8D0D0` | `NFSU2_HASH_SHOP_CC_MEGALOW` | used | cshash CC_MEGALOW; its shop+0x38 is the 20% package discount |
| `0x990538AC` | `NFSU2_HASH_POSMAP_HORIZON_FOG` | static | map hash "Horizon Fog Visibility" |
| `0xA4C02484` | `NFSU2_LABEL_DISCOUNT_NA` | used | cshash DISCOUNT_NOT_APPLICABLE |
| `0xAFF712DE` | `NFSU2_HASH_POSMAP_NIGHT_FOG` | static | map hash "Night Normal Fog" |
| `0xB4623F67` | `NFSU2_MSG_UI_CANCEL` | used | the cancel message |
| `0xB84A37FA` | `NFSU2_HASH_PKG_INSTALLED` | static | string hash of the "package already installed" prompt |
| `0xBE8693E1` | `NFSU2_HASH_PKG_SAVINGS` | used | package savings label; only NFSU2_FN_PKGSCREEN_- UPDATE uses it |
| `0xC01A6F63` | `NFSU2_LABEL_STRING_ERROR` | used | DEFAULT_STRING_ERROR, the fallback both readers use |
| `0xC476882B` | `NFSU2_LABEL_TUNING_DRIFT` | static | label hash for 'Tuning Drift' |
| `0xCA169C60` | `NFSU2_LABEL_TUNING_STREET_X` | static | label hash for 'Tuning Street X' |
| `0xCC76DEE5` | `NFSU2_LABEL_TUNING_URL` | static | label hash for 'Tuning URL' |
| `0xD05FC3A3` | `NFSU2_FEMSG_ITEM_SELECTED` | static | the generic list selection |
| `0xD105AF5D` | `NFSU2_HASH_POSMAP_RAIN_FOG` | static | map hash "Night Raining Fog" |
| `0xD1AC60BE` | `NFSU2_LABEL_NOT_ENOUGH_MONEY` | used | cshash CUSTOMIZE_NOT_ENOUGH_MONEY |
| `0xD9CA113D` | `NFSU2_FEMSG_POPPED` | static | "you are being popped", sent by NFSU2_FN_POP_PACKAGE |
| `0xDA15D7E5` | `NFSU2_HASH_PART_INSTALLED` | static | CUSTOMIZE_CONFIRM_PART_- ALREADY_INSTALLED |
| `0xDD60E402` | `NFSU2_HASH_DDAY_EVENT_A` | used | hash of DDAY_EVENT_A, the first DDay intro race |
| `0xDD60E403` | `NFSU2_HASH_DDAY_EVENT_B` | used | hash of DDAY_EVENT_B, the stage 0 goal race |
| `0xEB3A688A` | `NFSU2_HASH_CASH_LABEL` | used | the shop cash label |
| `0xEC17E618` | `NFSU2_HASH_CC_CAR_LOT_1` | static | career shop index 10 |
| `0xEFB65DB8` | `NFSU2_HASH_POSMAP_NIGHT_TINT` | static | map hash "Night Screen Tint" |
| `0xF40A48EF` | `NFSU2_HASH_TRIGGER_LAMPPOST` | static | cshash LAMPPOST |
| `0xFA9F8DAA` | `NFSU2_HASH_POSMAP_VOLUMES` | static | map hash "Volumes" |

## Structures

| struct | size | tag | note |
|---|---|---|---|
| `nfsu2_barrier` | `0x24` | static | routing barrier: a 2-D segment the AI/GPS graph prune tests (0x3414D) |
| `nfsu2_barrier_desc` | `0x8` | static | visual barrier descriptor, bin 0x34107; 6431 rows, zero-copy |
| `nfsu2_scenery_instance` | `0x40` | static | scenery instance: AABB, mesh info index, copied descriptor flags |
| `nfsu2_scenery_info` | `0x44` | static | scenery mesh info, bin 0x34102: name and three LOD solids |
| `nfsu2_coll_object` | `0x20` | static | collision object, bin 0x34134: a vertical wall panel A->B |
| `nfsu2_registry_rec` | `0x20` | static | collision registry record, bin 0x3412F; index 0 is NONE |
| `nfsu2_coll_section` | `0x6C` | static | per-tile collision section; pointers into the streamed buffer |
| `nfsu2_coll_instance` | `0x80` | static | live collision instance, pool of 1024; built lazily per object |
| `nfsu2_group_rec` | `0x38` | static | named barrier group, bin 0x34108: descriptor ids it hides/shows |
| `nfsu2_graph_link` | `0x20` | static | road-graph link, bin 0x34122; link[0] is a prune sort key |
| `nfsu2_ice_track_hdr` | `0x20` | static | ICE camera track head (0x20), then keyCount x nfsu2_ice_key |
| `nfsu2_ice_key` | `0x88` | static | ICE camera key (0x88) |
| `nfsu2_race_trigger` | `0x8` | static | what makes a race appear: a trigger kind and the trigger's hash |
| `nfsu2_career_race` | `0x88` | used | career event record, bin 0x34A11; 224 rows of 0x88 |
| `nfsu2_career_shop` | `0xA0` | used | career shop record, bin 0x34A12; 24 rows of 0xA0 |
| `nfsu2_showcase_record` | `0x40` | used | showcase record, bin 0x34A16: 30 photo/DVD rows of 0x40 |
| `nfsu2_showcase_offer` | `0x18` | used | showcase offer, bin 0x34A1B: when each showcase is offered |
| `nfsu2_career_sponsor` | `0x10` | used | sponsor record, bin 0x34A19; 0x10 bytes |
| `nfsu2_car_unlock` | `0xC` | observed | car unlock row: the race that unlocks a car, per region |
| `nfsu2_money_marker_cfg` | `0xC` | observed | money pickup config: amount, availability condition and id |
| `nfsu2_career_stage` | `0x104` | used | career stage record, 0x104 bytes; 8 inline in the career |
| `nfsu2_log_entry` | `0x8` | used | progression log entry, {hash, finished}; 384 slots |
| `nfsu2_part_record` | `0x5C` | used | performance part record (bin34A15_C), 0x5C bytes |
| `nfsu2_part_group` | `0x17C` | used | performance part group (bin34A15): one category and level |
| `nfsu2_part_brand` | `0x44` | static | part brand, bin 0x34A14 (0x44) |
| `nfsu2_perf_part_option` | `0x50` | used | shop part row or package member row (stat widget + record) |
| `nfsu2_perf_package_option` | `0x50` | used | package screen option; parts and stock options end at +0x4C |
| `nfsu2_stage_settings` | `0x50` | used | per-stage settings, bin 0x34A18: the stage's goal race |
| `nfsu2_marker` | `0x54` | used | world marker record; variable size, stride at +0x42 |
| `nfsu2_binsection_handler` | `0xC` | static | bin-section load/unload handler: {magic, load, unload} |
| `nfsu2_binsection_map_entry` | `0x10` | static | bin-section handler map entry; swapping load/unload reloads |
| `nfsu2_chunk_hdr` | `0x8` | static | bundle chunk header {id, size}; NFSU2_CHUNK_NESTED = container |
| `nfsu2_shape_head` | `0x58` | static | collision shape head 0x39200: a convex hull, found by key |
| `nfsu2_shape_vert` | `0x30` | static | collision shape vertex 0x39201, with its hull neighbour list |
| `nfsu2_stream_row` | `0x50` | observed | L4R?.BUN 0x34110 row: one section's chunk chain in STREAML4R?.BUN |
| `nfsu2_tile_list_hdr` | `0x8` | static | L4R?.BUN 0x34151 head: grid width, tile count; u16 numbers follow |
| `nfsu2_zone_poly_hdr` | `0x24` | static | L4R?.BUN 0x34152 zone polygon head; nPts {x, y} follow |
| `nfsu2_zone_list` | `0xA4` | static | L4R?.BUN 0x34153: the sections drawn in one zone |
| `nfsu2_track_sections` | `0x20` | static | L4R?.BUN 0x34154: extra sections loaded for one track |
| `nfsu2_zone_group` | `0x4C` | static | L4R?.BUN 0x34155: named zone group, loaded together |
| `nfsu2_posmap_head` | `0x24` | static | position map head, chunk 0x3B602 (0x24) |
| `nfsu2_posmap_node8` | `0x4` | static | quadtree node, u8: child[0] == 0 is a leaf of record child[1] |
| `nfsu2_posmap_node16` | `0x8` | static | quadtree node, u16: child[0] == 0 is a leaf of record child[1] |
| `nfsu2_posmap_group` | `0x28` | static | runtime record of one loaded map (0x28) |
| `nfsu2_scenery_section_hdr` | `0x3C` | static | scenery section header 0x34101 (ALIGNED16); counts set at load |
| `nfsu2_scenery_node` | `0x24` | static | scenery box-tree node 0x34104, five children |
| `nfsu2_scenery_link` | `0x4` | static | 0x34105: barrier descriptor -> scenery instance |
| `nfsu2_precull_block` | `0x80` | static | 0x34106 precull bitset, 1024 bits |
| `nfsu2_coll_tile_hdr` | `0x30` | static | collision tile file header 0x34131 (ALIGNED16) |
| `nfsu2_coll_entry` | `0x4` | static | collision cell entry 0x34136 {object, sub-cell mask} |
| `nfsu2_coll_cell` | `0x4` | static | collision grid cell 0x34137 {first, count} |
| `nfsu2_hash_ref` | `0x8` | static | {hash, 0} pair: solid, texture and light-material lists |
| `nfsu2_solid_list_hdr` | `0x90` | static | solid list header 0x134002: version, count, source path |
| `nfsu2_solid_hdr` | `0xA4` | static | solid header 0x134011 (ALIGNED16); name follows to chunk end |
| `nfsu2_solid_marker` | `0x50` | static | solid position marker 0x13401A (ALIGNED16) |
| `nfsu2_seam_head` | `0xC` | static | 0x134017 head: the seam tables of a car part |
| `nfsu2_seam_normal` | `0x8` | static | 0x134018 record: a seam normal, by key |
| `nfsu2_seam_vertex` | `0xC` | static | 0x134019 record: a vertex given the summed seam normals |
| `nfsu2_mesh_info` | `0x3C` | static | mesh info 0x134900 (ALIGNED16): flags, groups, counts |
| `nfsu2_shading_group` | `0x3C` | static | mesh shading group 0x134B02: one draw call |
| `nfsu2_vertex24` | `0x18` | static | 24-byte vertex: position, colour, uv |
| `nfsu2_vertex36` | `0x24` | static | 36-byte vertex: position, normal, colour, uv |
| `nfsu2_tpk_hdr` | `0x7C` | static | texture pack header 0x33310001: name, path, path hash |
| `nfsu2_tpk_texture` | `0x7C` | static | texture record 0x33310004: name, hash, data, size, format |
| `nfsu2_tpk_extra` | `0x20` | static | texture extra record 0x33310005, partial: FourCC |
| `nfsu2_tpk_packed` | `0x18` | static | 0x33310003: a pack whose textures are stored compressed |
| `nfsu2_light_pack_hdr` | `0x20` | static | light pack head 0x135001, ALIGNED16 |
| `nfsu2_flare_pack_hdr` | `0x60` | static | flare pack head 0x135101, ALIGNED16 |
| `nfsu2_point_pack_hdr` | `0x20` | static | point-record pack head 0x36001, ALIGNED16 |
| `nfsu2_light` | `0x60` | static | light record 0x135003: position, radius, colour, strength |
| `nfsu2_flare` | `0x30` | static | flare record 0x135102, partial: hash, colour, position |
| `nfsu2_emitter_hdr` | `0x10` | observed | emitter chunk 0x35020 head {row, loaded, 6, count} |
| `nfsu2_emitter` | `0xD0` | observed | emitter record 0x35020: definition hash, group, basis, position |
| `nfsu2_point36` | `0x20` | static | pass-by trigger 0x36003: a sound sphere, not collision |
| `nfsu2_spatial_tree_hdr` | `0x10` | static | box-tree head of 0x135002 / 0x36002, nodes follow |
| `nfsu2_spatial_node` | `0x30` | static | box-tree node of 0x135002 / 0x36002 |
| `nfsu2_prop_chunk_hdr` | `0x10` | static | placed-prop chunk head 0x34027; nfsu2_prop records follow |
| `nfsu2_prop` | `0x70` | static | placed prop (smokeable) record 0x34027 |
| `nfsu2_prop_def` | `0x100` | static | prop definition 0x34026 |
| `nfsu2_road_hdr` | `0x8C` | static | road graph road header 0x34121; nPoints road points follow |
| `nfsu2_road_point` | `0x38` | static | road graph point: position, height, widths, links, lanes |
| `nfsu2_road_junction_slot` | `0x10` | static | one of 16 slots of a road junction, bin 0x34123 |
| `nfsu2_road_junction` | `0x114` | static | road junction, bin 0x34123; selected by road point roadBits 19..24 |
| `nfsu2_course_point` | `0x18` | static | race course point 0x34148 |
| `nfsu2_path_link` | `0x8` | static | segment link slot |
| `nfsu2_path_segment` | `0xDC` | static | race course segment 0x34149: points, links, layout, track list |
| `nfsu2_route_def` | `0x110` | observed | route definition 0x3414C: a track's control points |
| `nfsu2_track_pos` | `0x30` | observed | start grid / line record 0x34146: key, index, position, heading |
| `nfsu2_sms_data` | `0x14` | static | SMS table record 0x34A17 (GLOBALB.BUN) |
| `nfsu2_track_row` | `0x128` | static | track table row 0x34201 (GLOBALB.BUN): name, world, id, map |
| `nfsu2_ui_element` | `0x5C` | static | frontend widget node, 0x5C bytes, one per visual element |
| `nfsu2_fng_info` | `0x98` | static | live screen instance: the element tree and its owner |
| `nfsu2_fng_data` | `0x1C` | static | screen registry row, keyed by .fng filename; 180 rows |
| `nfsu2_ui_data` | `0x18` | static | frontend singleton; +0x10 heads the circular screen stack |
| `nfsu2_level_sorter_entry` | `0x1C` | static | screen-stack entry: a package name and its placement |
| `nfsu2_fe_package` | `0x54` | used | loaded frontend package; points into the decompressed blob |
| `nfsu2_cheat` | `0x34` | observed | cheat table row: pure data, a match only sets a latch byte |
| `nfsu2_cheat_input` | `0x3C` | static | cheat keystroke ring plus the cheat table's base and count |
| `nfsu2_alloc_hdr` | `0x14` | static | allocation header; every live block is on a pool list |
| `nfsu2_pool_chunk` | `0x10` | static | one region of a memory pool, allocated by CRT malloc |
| `nfsu2_pool_free_block` | `0x10` | observed | free-block header of a memory pool |
| `nfsu2_trax_entry` | `0x10` | static | EA Trax table row; 27 rows of pointers in .rdata |
| `nfsu2_trax_config` | `0x8` | static | jukebox per-track choice; rebuild the masks after writing |
| `nfsu2_car_parts` | `0x94` | observed | installed-parts block, 0x94 bytes: input to the perf recompute |
| `nfsu2_dyno_range` | `0x18` | observed | dyno tuning range row, bin 0x34A1A; a missing row locks a slider |
