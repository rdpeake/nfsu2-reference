# CLASSES - the C++ vtables of SPEED2.EXE

**GENERATED - do not edit.** A vtable is a run of `.rdata` dwords pointing at function starts; the constructor that installs it (`mov [this], OFFSET vtbl`) names its owner. Only classes whose identity is established are listed: the class names itself through its serialiser, its constructor or vtable carries the name, or two independent slots agree.

234 classes, 366 vtables. **Key methods** are the first named slots, header names (`NFSU2_FN_*`) first.

| vtable | class | slots | key methods |
|---|---|---|---|
| `0x007845E8` | `AdaptivePIDControllerBase` | 3 | `+0x08` ThrowTantrumAndExit |
| `0x0078463C` | `AdaptivePIDControllerComplicated` | 3 | - |
| `0x00784614` | `AdaptivePIDControllerSimple` | 3 | - |
| `0x00785660` | `AIAction` | 9 | `+0x08` ThrowTantrumAndExit |
| `0x007857E8` | `AIActionAccidentRecovery` | 9 | - |
| `0x00785858` | `AIActionAvoidAvoidable` | 9 | - |
| `0x00785950` | `AIActionAvoidAvoidableAsTraffic` | 9 | - |
| `0x00785728` | `AIActionBlock` | 9 | `+0x10` Return_1 |
| `0x007856B4` | `AIActionDraft` | 9 | `+0x08` nullsub_3 |
| `0x00785A18` | `AIActionDriveAtOffset` | 9 | `+0x10` Return_1 |
| `0x00785820` | `AIActionDriveTrafficLane` | 9 | - |
| `0x00785784` | `AIActionGetUnstuck` | 9 | - |
| `0x007858D4` | `AIActionHitWallDragRace` | 9 | - |
| `0x007857B4` | `AIActionIJustGotHit` | 9 | - |
| `0x0078588C` | `AIActionIJustGotHitDragRace` | 9 | - |
| `0x00785684` | `AIActionJustDrive` | 9 | - |
| `0x00785704` | `AIActionNudgeAvoidable` | 9 | `+0x08` nullsub_3 |
| `0x00785990` | `AIActionObeyTrafficIntersections` | 9 | - |
| `0x007856D8` | `AIActionPass` | 9 | - |
| `0x007859D4` | `AIActionPickRouteToAvoidAnimation` | 9 | - |
| `0x00785754` | `AIActionPullOver` | 9 | - |
| `0x00785A4C` | `AIActionRollingRoadblock` | 9 | `+0x10` Return_1 |
| `0x00785A84` | `AIActionRollingStart` | 9 | - |
| `0x0078591C` | `AIActionStopDriving` | 9 | - |
| `0x007852B0` | `AICarController` | 46 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x28` ThrowTantrumAndExit |
| `0x00784768` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x007847D0` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784830` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x007848A0` | `AIGoal` | 20 | `+0x0C` return1, `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784900` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784968` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784AF8` | `AIGoal` | 20 | `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784B58` | `AIGoalChaseCar` | 20 | `+0x24` StockCar::GetCarIndex, `+0x40` NFSU2_FN_FE_DEBUG_PRINT |
| `0x00784BA8` | `AIGoalChaseCar` | 20 | `+0x24` StockCar::GetCarIndex, `+0x40` NFSU2_FN_FE_DEBUG_PRINT, `+0x44` nullsub_3 |
| `0x00784BF8` | `AIGoalOffsetPursuit` | 20 | `+0x24` StockCar::GetCarIndex, `+0x44` nullsub_3 |
| `0x00784C48` | `AIGoalRollingRoadblock` | 20 | `+0x24` StockCar::GetCarIndex, `+0x44` nullsub_3 |
| `0x00784270` | `AIPlan` | 2 | - |
| `0x007FA858` | `Anim_CNFSAnimBank_SlotPool` | 36 | `+0x04` NFSU2_FN_EMITTER_LOAD, `+0x08` NFSU2_FN_LOAD_POINT_PACK, `+0x0C` NFSU2_FN_LOAD_SHAPES, `+0x40` NFSU2_FN_CARPART_LOAD |
| `0x0078A600` | `AudioStuff` | 4 | `+0x04` NFSU2_FN_MIXER_POOLS |
| `0x0079AC00` | `baseFngObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ThrowTantrumAndExit, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007A2144` | `BeltMover` | 8 | `+0x0C` NFSU2_FN_FE_DEBUG_PRINT |
| `0x0078A008` | `BLOWNENGINE` | 10 | `+0x10` nullsub_3 |
| `0x0079D8BC` | `BuyPerformancePartsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_BUYSCREEN_MSG, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` NFSU2_FN_BUILD_PERF_LIST |
| `0x007A2470` | `CarCollisionBody` | 35 | `+0x2C` CarCollisionBodySlotPoolEntry::5A9F10, `+0x44` nullsub_3, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x007A1FE0` | `CarCollisionBodySlotPoolEntryParentParent` | 34 | `+0x08` ThrowTantrumAndExit, `+0x44` nullsub_3, `+0x6C` NFSU2_FN_FE_DEBUG_PRINT, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x007843F0` | `CarController` | 26 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x0C` ThrowTantrumAndExit, `+0x10` nullsub_3 |
| `0x007A5CA8` | `CarController` | 26 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x0C` nullsub_3, `+0x24` NFSU2_FN_FE_DEBUG_PRINT |
| `0x007849C0` | `CarDriver` | 34 | `+0x04` ThrowTantrumAndExit, `+0x10` nullsub_3, `+0x14` nullsub_1_maybe_console_check_enabled?, `+0x80` NFSU2_FN_FE_DEBUG_PRINT |
| `0x007855D8` | `CarDriver` | 34 | `+0x04` nullsub_3, `+0x14` nullsub_1_maybe_console_check_enabled?, `+0x38` NFSU2_FN_SEAM_NORMAL_SINK, `+0x80` NFSU2_FN_FE_DEBUG_PRINT |
| `0x00795CF0` | `CareerCarLotFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_CARLOT_MSG, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00795D00` | `CareerCarSelectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CareerCarSelectFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00797548` | `CareerCribFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CareerCribFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00795D10` | `CareerWorldMapFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CareerWorldMapFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079770C` | `CarSelectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CarSelectFNGObject::MessageHandler |
| `0x0079BEA0` | `ChooseCustomHUDFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChooseCustomHUDFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079CD64` | `ChooseCustomizeCategoryFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChooseCustomizeCategoryFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079CDD0` | `ChoosePaintCategoryFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChoosePaintCategoryFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079CD80` | `ChoosePerformanceCategoryFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChoosePerformanceCategoryFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079AE30` | `ChoosePerformancePackageFNGObject` | 9 | `+0x04` UIProgressBar::4FF480, `+0x08` UIProgressBar::InitializeElements, `+0x10` UIProgressBar::526D90, `+0x14` UIProgressBar::526F80 |
| `0x0079D2D0` | `ChoosePerformancePackageFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_PKGSCREEN_MSG, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` NFSU2_FN_PKGSCREEN_UPDATE |
| `0x0079CA78` | `ChooseRimBrandFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChooseRimBrandFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079D8A0` | `ChooseSpinnerFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChooseSpinnerFNGObject::MessageHandler, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079CAB0` | `ChooseUniquePartFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_UNIQUE_PART_CONFIRM, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079CC34` | `ChooseVinylLayerFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChooseVinylLayerFNGObject::MessageHandler, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00790B38` | `ChyronIGFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ChyronIGFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790B98` | `ControllerOptionsRelated` | 16 | `+0x04` ThrowTantrumAndExit, `+0x3C` NFSU2_FN_FE_DEBUG_PRINT |
| `0x0079B2F8` | `ControllerOptionsRelated` | 16 | `+0x04` ThrowTantrumAndExit |
| `0x0079B338` | `ControllerOptionsRelated` | 16 | `+0x0C` ThrowTantrumAndExit |
| `0x007A0358` | `CRealCoreDrive` | 14 | `+0x04` Return_1, `+0x08` nullsub_1_maybe_console_check_enabled?, `+0x18` NFSU2_FN_RETURN0_POP5, `+0x34` NFSU2_FN_FE_DEBUG_PRINT |
| `0x007C30F8` | `CRealCoreDrive` | 14 | `+0x04` Return_1, `+0x08` nullsub_1_maybe_console_check_enabled?, `+0x0C` CreateFileAWrapper, `+0x34` NFSU2_FN_FE_DEBUG_PRINT |
| `0x0078FAC0` | `CreditsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CreditsFNGObject::MessageHandler |
| `0x00797564` | `CribRewardOptionsMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CribRewardOptionsMainFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079D978` | `CustomHUDOverlayFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079CAFC` | `CustomNeonMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` CustomNeonMainFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079C9A8` | `DateEntryFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DateEntryFNGObject::MessageHandler |
| `0x0079CA68` | `DebugCarCustomizeFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DebugCarCustomizeFNGObject::MessageHandler |
| `0x0078FAD0` | `DebugTestFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DebugTestFNGObject::MessageHandler |
| `0x0079CA94` | `DecalMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DecalMainFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079D890` | `DecalsOverlayFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DecalsOverlayFNGObject::MessageHandler |
| `0x00797D30` | `DeleteprofileFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DeleteprofileFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x007908B4` | `DemoESRBFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DemoESRBFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790774` | `DemoLegalFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DemoLegalFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790894` | `DemoPSAFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DemoPSAFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079C88C` | `DialogFNGObject` | 4 | `+0x00` DialogFNGObject::dtor, `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DialogFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079B614` | `Dim2` | 2 | - |
| `0x0079B620` | `Dim2` | 16 | `+0x04` NFSU2_FN_PERF_ROW_ACTION, `+0x0C` NFSU2_FN_PERF_ROW_PAINT, `+0x28` NFSU2_FN_PERF_ROW_GREY |
| `0x007BF4C0` | `Direct3DShaderValidatorCreate9` | 41 | - |
| `0x00791DB0` | `Disabled` | 17 | - |
| `0x00791E00` | `Disabled` | 16 | - |
| `0x007959C4` | `DiscErrorPCFngObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DiscErrorPCFngObject::MessageHandler |
| `0x00785518` | `DragController` | 46 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x28` Return_1 |
| `0x00785118` | `DragDriver` | 34 | `+0x48` nullsub_1_maybe_console_check_enabled?, `+0x7C` nullsub_3 |
| `0x007A2168` | `DynamicCollisionBody` | 35 | `+0x08` ThrowTantrumAndExit, `+0x44` nullsub_3, `+0x6C` NFSU2_FN_FE_DEBUG_PRINT, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x0079CB74` | `EATraxJukeboxFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` EATraxJukeboxFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00791838` | `EngageEventDialogFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` EngageEventDialogFNGObject::MessageHandler |
| `0x0078F824` | `EngageMessageDialogFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` EngageMessageDialogFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0078F988` | `EngageRaceDialogFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` EngageRaceDialogFNGObject::MessageHandler |
| `0x0078F978` | `EngageShopDialogFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` EngageShopDialogFNGObject::MessageHandler |
| `0x007846F0` | `FuturePoints` | 21 | `+0x04` ThrowTantrumAndExit |
| `0x00784A48` | `FuturePoints` | 21 | `+0x04` NFSU2_FN_FE_DEBUG_PRINT, `+0x08` NFSU2_FN_FNGOBJECT_CLONE_STUB |
| `0x00784AA0` | `FuturePoints` | 21 | `+0x04` return1 |
| `0x007954C0` | `GarageMainFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` GarageMainFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0078AC58` | `GB_NOS` | 17 | `+0x1C` nullsub_1_maybe_console_check_enabled? |
| `0x0079D758` | `GenericPartsBrowserFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` GenericPartsBrowserFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007A453C` | `HEADLIGHTS` | 3 | `+0x08` nullsub_1_maybe_console_check_enabled? |
| `0x007A4554` | `HEADLIGHTS` | 3 | `+0x08` nullsub_1_maybe_console_check_enabled? |
| `0x0079D674` | `ICEMAINFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ICEMAINFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079BA14` | `IcePartsOverlayFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` IcePartsOverlayFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079C0F4` | `IconScroller` | 9 | `+0x08` IconScroller::AddIconEntry, `+0x0C` IconScroller::50D980, `+0x10` IconScroller::52F7C0, `+0x14` IconScroller::SetSelectedIcon |
| `0x00795CBC` | `IconScroller_base` | 8 | `+0x0C` IconScroller::50D980 |
| `0x007974D4` | `IconScrollerFNGObject` | 7 | `+0x00` IconScrollerFNGObject::dtor, `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` IconScrollerFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079B4D8` | `IconScrollerIcon` | 2 | `+0x04` ThrowTantrumAndExit |
| `0x0079CB44` | `IGPlayMovieFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` IGPlayMovieFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00797F20` | `InGameWorldMapFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` InGameWorldMapFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079A9F0` | `InventoryCar` | 4 | `+0x04` ThrowTantrumAndExit |
| `0x0078BF88` | `LAMPPOST` | 22 | `+0x34` nullsub_1_maybe_console_check_enabled? |
| `0x00790758` | `LoadingTipsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LoadingTipsFNGObject::MessageHandler |
| `0x0079081C` | `LSBlankMovieFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSBlankMovieFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007907AC` | `LSChineseHealthFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSChineseHealthFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007908D4` | `LSDemoWarningFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` DemoESRBFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007907F4` | `LSEALogoFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSBlankMovieFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007907D8` | `LSIntroFMVFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSIntroFMVFNGObject::MessageHandler |
| `0x00797CF8` | `LSLangSelectFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSLangSelectFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x14` nullsub_1_maybe_console_check_enabled? |
| `0x0079084C` | `LSPSAMovieFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_PSA_MOVIE_MSG, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790914` | `LSSplashFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSSplashFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790868` | `LSTHXMovieFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` LSBlankMovieFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079CB64` | `MagazineBackFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MagazineBackFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079D830` | `MagazineRewardFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MagazineRewardFNGObject::MessageHandler |
| `0x0079CE04` | `MagazineSelectFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MagazineSelectFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` MagazineSelectFNGObject::SelectedIconChanged |
| `0x0079ACE8` | `MagazineViewFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MagazineViewFNGObject::MessageHandler |
| `0x00797510` | `MainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_MAIN_MENU_HANDLER, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00790784` | `MCBackgroundFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MCBackgroundFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00798308` | `MCBootupFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MCBootupFNGObject::MessageHandler, `+0x18` nullsub_3 |
| `0x00796474` | `MCListFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MCListFNGObject::MessageHandler |
| `0x0079B9D4` | `MCListFNGObject` | 2 | `+0x04` nullsub_3 |
| `0x00797DF4` | `MCMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` MCMainFNGObject::MessageHandler |
| `0x007A2538` | `MellowMover` | 8 | `+0x0C` TunedCar::GetCarNameHash, `+0x10` Return_1, `+0x18` NFSU2_FN_FE_DEBUG_PRINT |
| `0x0079C948` | `MenuAssetReputationFNGObject_DiscErrorFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_SEAM_NORMAL_SINK, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079CAE0` | `NeonPartsOverlayFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NeonPartsOverlayFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00794DBC` | `NEWSURL` | 2 | - |
| `0x0078FE18` | `OLAgeTooYoungFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x00795FA8` | `OLAgeVerifFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLAgeVerifFNGObject::MessageHandler |
| `0x00797A30` | `OLCarLotFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLCarLotFNGObject::MessageHandler |
| `0x00794F9C` | `OLChallengeFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLChallengeFNGObject::MessageHandler |
| `0x0078FE38` | `OLCreateUser2FNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLCreateUser2FNGObject::MessageHandler |
| `0x00790BD8` | `OLCreateUserFNGObject` | 16 | - |
| `0x00794688` | `OLCreateUserFNGObject` | 16 | - |
| `0x00794898` | `OLCreateUserFNGObject` | 16 | - |
| `0x007948D8` | `OLCreateUserFNGObject` | 16 | - |
| `0x00794918` | `OLCreateUserFNGObject` | 16 | - |
| `0x007949E0` | `OLCreateUserFNGObject` | 17 | - |
| `0x00794A28` | `OLCreateUserFNGObject` | 17 | - |
| `0x00794A70` | `OLCreateUserFNGObject` | 17 | - |
| `0x00795F94` | `OLCreateUserFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLCreateUserFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` nullsub_1_maybe_console_check_enabled? |
| `0x00794668` | `OLDisconnectBGFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLDisconnectBGFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0078FCE8` | `OLDisconnectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLDisconnectFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00795ED4` | `OLEALoginFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLEALoginFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00796248` | `OLEAMessengerFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLEAMessengerFNGObject::MessageHandler |
| `0x0079636C` | `OLFeedbackFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLFeedbackFNGObject::MessageHandler |
| `0x00791070` | `OLFiltersFNGObject` | 17 | - |
| `0x00791100` | `OLFiltersFNGObject` | 17 | - |
| `0x00791148` | `OLFiltersFNGObject` | 17 | - |
| `0x00791190` | `OLFiltersFNGObject` | 17 | - |
| `0x00794E90` | `OLFiltersFNGObject` | 17 | - |
| `0x00796200` | `OLFiltersFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLFiltersFNGObject::MessageHandler, `+0x10` nullsub_1_maybe_console_check_enabled? |
| `0x007946D0` | `OLForgotAccountNameFNGObject` | 16 | - |
| `0x00795EA8` | `OLForgotAccountNameFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLForgotAccountNameFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` nullsub_1_maybe_console_check_enabled? |
| `0x007962AC` | `OLFriendDialogueFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLFriendDialogueFNGObject::MessageHandler |
| `0x007960EC` | `OLGameRoomclientFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLGameRoomclientFNGObject::MessageHandler |
| `0x007960CC` | `OLGameRoomhostFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLGameRoomhostFNGObject::MessageHandler |
| `0x0078FD5C` | `OLISPConnectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLISPConnectFNGObject::MessageHandler |
| `0x00797908` | `OLMAINFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLMAINFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0078FC58` | `OLNewsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLNewsFNGObject::MessageHandler |
| `0x00794CD8` | `OLPassworFNGObject` | 16 | - |
| `0x00796014` | `OLPassworFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLPassworFNGObject::MessageHandler, `+0x10` nullsub_1_maybe_console_check_enabled? |
| `0x00794D94` | `OLPreRaceStartFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLPreRaceStartFNGObject::MessageHandler |
| `0x007979D8` | `OLRankingsFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLRankingsFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079011C` | `OLRankingsMonthlyFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLRankingsMonthlyFNGObject::MessageHandler |
| `0x00796128` | `OLRankingsOverallFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLRankingsOverallFNGObject::MessageHandler |
| `0x00790060` | `OLRankingsPersonalFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLRankingsPersonalFNGObject::MessageHandler |
| `0x00795EE8` | `OLSelectPersonaFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLSelectPersonaFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00795FBC` | `OLUseExistingFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLUseExistingFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00796410` | `OLViewCareerFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLViewCareerFNGObject::MessageHandler |
| `0x0079030C` | `OLViewCarFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLViewCarFNGObject::MessageHandler |
| `0x007982E0` | `OLViewTrackFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLViewTrackFNGObject::MessageHandler |
| `0x0078FD6C` | `OLWebOffer2FNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLWebOffer2FNGObject::MessageHandler |
| `0x0078FAE0` | `OLWebOfferFNGObject` | 19 | `+0x08` nullsub_3, `+0x1C` NFSU2_FN_FE_DEBUG_PRINT, `+0x30` nullsub_1_maybe_console_check_enabled? |
| `0x0078FB2C` | `OLWebOfferFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLWebOfferFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079635C` | `OLXFindResultsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLXFindResultsFNGObject::MessageHandler |
| `0x00796334` | `OLXMessageFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OLXMessageFNGObject::MessageHandler |
| `0x00795E28` | `OptionsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OptionsFNGObject::MessageHandler |
| `0x00797794` | `OptionsMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OptionsMainFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x007926A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007926E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792728` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792768` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007927A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007927E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792828` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792868` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007928A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007928E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792928` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792968` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007929A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007929E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792A28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792A68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792AA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792AE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792B28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792B68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792BA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792BE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792C28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792C68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792CA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792CE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792D28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792D68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792DA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792DE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792E28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792E68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792EA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792EE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792F28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792F68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792FA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00792FE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793028` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793068` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007930A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007930E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793128` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793168` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007931A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007931E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793228` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793268` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007932A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007932E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793328` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793368` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007933A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007933E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793428` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793468` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007934A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007934E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793528` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793568` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007935A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007935E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793628` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793668` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007936A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007936E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793728` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793768` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007937A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007937E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793828` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793868` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007938A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007938E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793928` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793968` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007939A8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x007939E8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793A28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793A68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793AA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793AE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793B28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793B68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793BA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793BE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793C28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793C68` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793CA8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793CE8` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00793D28` | `OptionsPCControllerFNGObject` | 16 | - |
| `0x00797DE4` | `OptionsPCControllerFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` OptionsPCControllerFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079D8EC` | `PaintFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PaintFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00797CB0` | `PauseFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PauseFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00796504` | `PauseOptionsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PauseOptionsFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00797CCC` | `PauseOptionsMainFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PauseOptionsMainFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00795E00` | `PCCustomizeOptionFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCCustomizeOptionFNGObject::MessageHandler |
| `0x0079C928` | `PCHelpBarFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCHelpBarFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00794FE8` | `PCLANFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCLANFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00796420` | `PCLANServerSelectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCLANServerSelectFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079602C` | `PCOLGameRoomFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_OL_GAMEROOM_MSG |
| `0x00795FD0` | `PCOLLobbyFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCOLLobbyFNGObject::MessageHandler |
| `0x00794F00` | `PCOLSEARCHFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PCOLSEARCHFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079CACC` | `PerformanceBrandSelectFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceBrandSelectFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079AC60` | `PerformanceDynoChartFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceDynoChartFNGObject::MessageHandler |
| `0x0079D30C` | `PerformanceDynoMAINFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceDynoMAINFNGObject::MessageHandler, `+0x10` NFSU2_FN_DYNO_PRESET_LABEL, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079CDF4` | `PerformanceDynoResultsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceDynoResultsFNGObject::MessageHandler |
| `0x0079D374` | `PerformanceTuningGraph` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceTuningGraph::MessageHandler |
| `0x0079D344` | `PerformanceTuningMaster` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceTuningMaster::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5, `+0x10` IconScrollerFNGObject::SelectedIconChanged |
| `0x0079D328` | `PerformanceTuningSetting` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceTuningSetting::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079D360` | `PerformanceTuningSlidersFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PerformanceTuningSlidersFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007A25E0` | `PhysicsMover` | 8 | `+0x0C` TunedCar::GetCarNameHash, `+0x10` Return_1 |
| `0x00797A70` | `PostRaceFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00797A8C` | `PostRaceResultsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceResultsFNGObject::MessageHandler |
| `0x007950D8` | `PostRaceRewardFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceRewardFNGObject::MessageHandler |
| `0x00799108` | `PostRaceStatsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceStatsFNGObject::MessageHandler, `+0x10` nullsub_1_maybe_console_check_enabled? |
| `0x00797B80` | `PostRaceTournResultsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceTournResultsFNGObject::MessageHandler |
| `0x00798390` | `PostRaceTournStandingsFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` PostRaceTournStandingsFNGObject::MessageHandler |
| `0x00797D14` | `ProfileManagerFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ProfileManagerFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00784EB0` | `PsychoDriver` | 34 | `+0x10` nullsub_3, `+0x14` nullsub_1_maybe_console_check_enabled? |
| `0x00798014` | `QRModeOptionsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` QRModeOptionsFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00797734` | `QRModeSelectFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` QRModeSelectFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x007974F0` | `QRTrackSelectFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` QRTrackSelectFNGObject::MessageHandler |
| `0x007964F4` | `QuickRaceCarSelectFNGObject` | 4 | `+0x08` QuickRaceCarSelectFNGObject::MessageHandler |
| `0x00785370` | `RaceCarController` | 46 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x28` Return_1 |
| `0x00785230` | `RealController` | 26 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x20` nullsub_3 |
| `0x00784FC8` | `RealDriver` | 34 | `+0x38` NFSU2_FN_SEAM_NORMAL_SINK, `+0x40` nullsub_3, `+0x48` nullsub_1_maybe_console_check_enabled?, `+0x80` NFSU2_FN_FE_DEBUG_PRINT |
| `0x0079055C` | `ReplayControlFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ReplayControlFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007975AC` | `RewardsSponsorFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` RewardsSponsorFNGObject::MessageHandler, `+0x10` NFSU2_FN_SPONSOR_SELECT, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x0079D874` | `RimsBrowserFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` RimsBrowserFNGObject::MessageHandler, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00802158` | `SAM_Blurb` | 6 | - |
| `0x007918A8` | `ShowcaseDPADFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x0078F998` | `ShowcasePreviewFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` ShowcasePreviewFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079B7F4` | `Slider_base_1` | 10 | `+0x14` nullsub_1_maybe_console_check_enabled? |
| `0x007A2698` | `Smokeable` | 37 | `+0x44` nullsub_3, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK, `+0x8C` NFSU2_FN_FE_DEBUG_PRINT, `+0x90` nullsub_1_maybe_console_check_enabled? |
| `0x00795D48` | `SMSMailboxFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` SMSMailboxFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079AD18` | `SponsorCar` | 4 | `+0x04` SponsorCar::GetCarIndex, `+0x08` SponsorCar::GetCarNameHash, `+0x0C` NFSU2_FN_SPONSORCAR_APPLY |
| `0x0079547C` | `SponsorIconScrollerIcon` | 2 | `+0x04` SponsorIconScrollerIcon::IconSelected |
| `0x00790624` | `SponsorPopupFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` SponsorPopupFNGObject::MessageHandler |
| `0x00797BB4` | `SponsorshipnewFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` SponsorshipnewFNGObject::MessageHandler, `+0x10` SponsorshipnewFNGObject::SelectedIconChanged, `+0x14` SponsorshipnewFNGObject::4C1530 |
| `0x0079752C` | `StartCareerFNGObject` | 7 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` StartCareerFNGObject::MessageHandler, `+0x10` IconScrollerFNGObject::SelectedIconChanged, `+0x18` IconScroller::AddIconEntryToScroller |
| `0x00795D20` | `StatusCareerFNGObject` | 2 | - |
| `0x00795D30` | `StatusCareerFNGObject` | 2 | - |
| `0x00797FA0` | `StatusCareerFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` StatusCareerFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00790F78` | `StatusDVDFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_SEAM_NORMAL_SINK, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x00795D38` | `StatusMasterFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` StatusMasterFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0078F760` | `StatusRegionFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` NFSU2_FN_SEAM_NORMAL_SINK, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x0079AADC` | `StockCar` | 4 | `+0x04` StockCar::GetCarIndex, `+0x08` StockCar::GetCarNameHash, `+0x0C` NFSU2_FN_STOCKCAR_APPLY |
| `0x00795CB4` | `SubScrollingThing` | 2 | - |
| `0x0078AFD0` | `THUNDERSTRM` | 18 | `+0x10` nullsub_3, `+0x1C` nullsub_1_maybe_console_check_enabled? |
| `0x0079AE54` | `ToLesser` | 9 | `+0x08` UIProgressBar::InitializeElements, `+0x10` UIProgressBar::526D90, `+0x14` UIProgressBar::526F80, `+0x1C` UIProgressBar::UpdateUIVertical |
| `0x00784680` | `TrackedController` | 26 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x20` nullsub_3, `+0x24` NFSU2_FN_FE_DEBUG_PRINT |
| `0x007851C8` | `TrackedController` | 26 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x10` nullsub_3, `+0x24` NFSU2_FN_FE_DEBUG_PRINT, `+0x28` ThrowTantrumAndExit |
| `0x007A22A8` | `TrackPolygonCollisionBody` | 34 | `+0x20` nullsub_3, `+0x38` nullsub_1_maybe_console_check_enabled?, `+0x64` NFSU2_FN_FE_DEBUG_PRINT, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x00785428` | `TrafficController` | 46 | `+0x04` nullsub_1_maybe_console_check_enabled?, `+0x58` nullsub_3, `+0x8C` Return_1, `+0x9C` [Return_1_Pop_2 |
| `0x0078456C` | `TrafficMover` | 8 | `+0x0C` NFSU2_FN_FE_DEBUG_PRINT, `+0x10` Return_1 |
| `0x007945C4` | `TrailersFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` TrailersFNGObject::MessageHandler |
| `0x0079B12C` | `TunedCar` | 4 | `+0x04` TunedCar::GetCarIndex, `+0x08` TunedCar::GetCarNameHash, `+0x0C` NFSU2_FN_APPLY_TUNING |
| `0x00790FC4` | `TwoPPressStartFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` TwoPPressStartFNGObject::MessageHandler |
| `0x007A2084` | `TwoWheelAckermanSteering` | 4 | - |
| `0x0079AA4C` | `UIData` | 2 | `+0x04` ThrowTantrumAndExit |
| `0x0079AB84` | `UIData` | 2 | `+0x00` unnamed_5047C0, `+0x04` UIElementVisitor::acceptElement__forInitFNGPackage_1 |
| `0x0079AB8C` | `UIData` | 2 | `+0x00` unnamed_5047C0, `+0x04` UIElementVisitor::acceptElement__forInitFNGPackage_2 |
| `0x0079BCD8` | `UIData` | 26 | `+0x0C` UIData::InitFNGPackage, `+0x10` UIData::UnloadFNGPackage, `+0x38` nullsub_3, `+0x44` UIData::StoreMousePosButtonsIntoArg |
| `0x0079AB9C` | `uielementvisitor_clearfngcache` | 2 | `+0x00` unnamed_5047C0, `+0x04` UIElementVisitor_ClearFNGCache::acceptElement |
| `0x0079AAFC` | `UIElementVisitor_FindByFieldC` | 2 | `+0x00` unnamed_5047C0, `+0x04` NFSU2_FN_UI_FIND_BY_KEY2 |
| `0x0079AAF4` | `UIElementVisitor_FindByHash` | 2 | `+0x00` unnamed_5047C0, `+0x04` NFSU2_FN_VISITOR_BY_HASH |
| `0x0079AAEC` | `UIElementVisitor_setElementsCurrentAnimationToInit` | 2 | `+0x00` unnamed_5047C0, `+0x04` UIElementVisitor::acceptElement__setElementsCurrentAnimationToInit |
| `0x0079AB94` | `uielementvisitor_unloadfngpackage` | 2 | `+0x00` unnamed_5047C0, `+0x04` UIElementVisitor::acceptElement::forUnloadFNGPackage |
| `0x0078F544` | `UIProgressBar` | 9 | `+0x04` UIProgressBar::4FF480, `+0x08` UIProgressBar::InitializeElements, `+0x0C` UIProgressBar::ShowOrHideElements, `+0x10` UIProgressBar::526D90 |
| `0x007A23A0` | `VirginSmokeable` | 34 | `+0x20` nullsub_3, `+0x38` nullsub_1_maybe_console_check_enabled?, `+0x64` NFSU2_FN_FE_DEBUG_PRINT, `+0x78` NFSU2_FN_SEAM_NORMAL_SINK |
| `0x0078F8E4` | `VirtualKeyboardFNGObject` | 4 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` VirtualKeyboardFNGObject::MessageHandler, `+0x0C` NFSU2_FN_RETURN0_POP5 |
| `0x007E8000` | `WAM_STOP_TRIGGER` | 821 | `+0x158` init_function_77B5E0, `+0x160` init_function_77B620_registerBinSectionHandler0, `+0x168` init_function_77B670, `+0x520` NFSU2_FN_CHEAT_CTOR_THUNK |
| `0x00795E4C` | `WheelOptionsFNGObject` | 5 | `+0x04` NFSU2_FN_FNGOBJECT_CLONE_STUB, `+0x08` WheelOptionsFNGObject::MessageHandler |
