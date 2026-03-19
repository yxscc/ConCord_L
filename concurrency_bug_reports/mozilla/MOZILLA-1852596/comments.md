# Comments for MOZILLA-1852596

## Comment 0 by twsmith@mozilla.com
*2023-09-11T18:05:52Z*

Found with m-c 20230910-e91d17272859 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

Triggered while visiting: berkeley.edu

Unfortunately the results are not consistent.

```
WARNING: ThreadSanitizer: data race (pid=87805)
  Write of size 4 at 0x7b7800014d78 by main thread:
    #0 gfxPlatformFontList::StartCmapLoadingFromFamily(unsigned int) gecko/gfx/thebes/gfxPlatformFontList.cpp:1318:28 (libxul.so+0x51e8dca) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #1 gfxFontGroup::FindFallbackFaceForChar(mozilla::fontlist::Family*, unsigned int, unsigned int, eFontPresentation) gecko/gfx/thebes/gfxTextRun.cpp:2946:10 (libxul.so+0x520762a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #2 gfxFontGroup::FindFallbackFaceForChar(gfxFontGroup::FamilyFace const&, unsigned int, unsigned int, eFontPresentation) gecko/gfx/thebes/gfxTextRun.cpp:2963:12 (libxul.so+0x52077df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #3 gfxFontGroup::FindFontForChar(unsigned int, unsigned int, unsigned int, mozilla::intl::Script, gfxFont*, FontMatchType*) gecko/gfx/thebes/gfxTextRun.cpp:3310:16 (libxul.so+0x520458b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #4 void gfxFontGroup::ComputeRanges<char16_t>(nsTArray<gfxFontGroup::TextRange>&, char16_t const*, unsigned int, mozilla::intl::Script, mozilla::gfx::ShapedTextFlags) gecko/gfx/thebes/gfxTextRun.cpp:3479:11 (libxul.so+0x5220fb4) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #5 void gfxFontGroup::InitScriptRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, unsigned int, mozilla::intl::Script, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2708:3 (libxul.so+0x521ea34) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #6 void gfxFontGroup::InitTextRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2632:9 (libxul.so+0x5206b94) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #7 already_AddRefed<gfxTextRun> gfxFontGroup::MakeTextRun<char16_t>(char16_t const*, unsigned int, gfxTextRunFactory::Parameters const*, mozilla::gfx::ShapedTextFlags, nsTextFrameUtils::Flags, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2498:3 (libxul.so+0x52064ef) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #8 BuildTextRunsScanner::BuildTextRunForFrames(void*) gecko/layout/generic/nsTextFrame.cpp:2526:28 (libxul.so+0x8de4941) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #9 BuildTextRunsScanner::FlushFrames(bool, bool) gecko/layout/generic/nsTextFrame.cpp:1646:17 (libxul.so+0x8de110f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #10 BuildTextRuns gecko/layout/generic/nsTextFrame.cpp:1565:11 (libxul.so+0x8dc3997) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #11 nsTextFrame::EnsureTextRun(nsTextFrame::TextRunType, mozilla::gfx::DrawTarget*, nsIFrame*, nsLineList_iterator const*, unsigned int*) gecko/layout/generic/nsTextFrame.cpp:2988:7 (libxul.so+0x8dc3997)
    #12 nsTextFrame::AddInlineMinISizeForFlow(gfxContext*, nsIFrame::InlineMinISizeData*, nsTextFrame::TextRunType) gecko/layout/generic/nsTextFrame.cpp:8384:7 (libxul.so+0x8e04fad) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #13 nsTextFrame::AddInlineMinISize(gfxContext*, nsIFrame::InlineMinISizeData*) gecko/layout/generic/nsTextFrame.cpp:8576:10 (libxul.so+0x8e06720) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #14 operator()<nsContainerFrame *, nsIFrame::InlineMinISizeData *> gecko/layout/generic/nsContainerFrame.cpp:793:12 (libxul.so+0x8ca98da) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #15 DoInlineIntrinsicISize<nsIFrame::InlineMinISizeData, (lambda at gecko/layout/generic/nsContainerFrame.cpp:791:25)> gecko/layout/generic/nsContainerFrameInlines.h:75:5 (libxul.so+0x8ca98da)
    #16 nsContainerFrame::DoInlineMinISize(gfxContext*, nsIFrame::InlineMinISizeData*) gecko/layout/generic/nsContainerFrame.cpp:796:3 (libxul.so+0x8ca98da)
    #17 nsInlineFrame::AddInlineMinISize(gfxContext*, nsIFrame::InlineMinISizeData*) gecko/layout/generic/nsInlineFrame.cpp:228:3 (libxul.so+0x8d87b95) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #18 nsBlockFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsBlockFrame.cpp:876:16 (libxul.so+0x8c81472) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #19 nsLayoutUtils::IntrinsicForAxis(mozilla::PhysicalAxis, gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, mozilla::Maybe<mozilla::LogicalSize> const&, unsigned int, int) gecko/layout/base/nsLayoutUtils.cpp:4920:30 (libxul.so+0x8c17dfc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #20 nsLayoutUtils::IntrinsicForContainer(gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, unsigned int) gecko/layout/base/nsLayoutUtils.cpp:5141:10 (libxul.so+0x8c19b63) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #21 nsIFrame::AddInlineMinISize(gfxContext*, nsIFrame::InlineMinISizeData*) gecko/layout/generic/nsIFrame.cpp:5886:19 (libxul.so+0x8d659b6) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #22 nsBlockFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsBlockFrame.cpp:876:16 (libxul.so+0x8c81472) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #23 nsLayoutUtils::IntrinsicForAxis(mozilla::PhysicalAxis, gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, mozilla::Maybe<mozilla::LogicalSize> const&, unsigned int, int) gecko/layout/base/nsLayoutUtils.cpp:4920:30 (libxul.so+0x8c17dfc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #24 nsLayoutUtils::IntrinsicForContainer(gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, unsigned int) gecko/layout/base/nsLayoutUtils.cpp:5141:10 (libxul.so+0x8c19b63) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #25 nsBlockFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsBlockFrame.cpp:863:29 (libxul.so+0x8c8121d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #26 nsLayoutUtils::IntrinsicForAxis(mozilla::PhysicalAxis, gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, mozilla::Maybe<mozilla::LogicalSize> const&, unsigned int, int) gecko/layout/base/nsLayoutUtils.cpp:4920:30 (libxul.so+0x8c17dfc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #27 nsLayoutUtils::IntrinsicForContainer(gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, unsigned int) gecko/layout/base/nsLayoutUtils.cpp:5141:10 (libxul.so+0x8c19b63) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #28 nsFlexContainerFrame::IntrinsicISize(gfxContext*, mozilla::IntrinsicISizeType) gecko/layout/generic/nsFlexContainerFrame.cpp:6077:26 (libxul.so+0x8cce35d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #29 nsFlexContainerFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsFlexContainerFrame.cpp:6111:11 (libxul.so+0x8cce4c5) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #30 nsLayoutUtils::IntrinsicForAxis(mozilla::PhysicalAxis, gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, mozilla::Maybe<mozilla::LogicalSize> const&, unsigned int, int) gecko/layout/base/nsLayoutUtils.cpp:4920:30 (libxul.so+0x8c17dfc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #31 nsLayoutUtils::IntrinsicForContainer(gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, unsigned int) gecko/layout/base/nsLayoutUtils.cpp:5141:10 (libxul.so+0x8c19b63) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #32 nsBlockFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsBlockFrame.cpp:863:29 (libxul.so+0x8c8121d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #33 nsLayoutUtils::IntrinsicForAxis(mozilla::PhysicalAxis, gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, mozilla::Maybe<mozilla::LogicalSize> const&, unsigned int, int) gecko/layout/base/nsLayoutUtils.cpp:4920:30 (libxul.so+0x8c17dfc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #34 nsLayoutUtils::IntrinsicForContainer(gfxContext*, nsIFrame*, mozilla::IntrinsicISizeType, unsigned int) gecko/layout/base/nsLayoutUtils.cpp:5141:10 (libxul.so+0x8c19b63) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #35 nsFlexContainerFrame::IntrinsicISize(gfxContext*, mozilla::IntrinsicISizeType) gecko/layout/generic/nsFlexContainerFrame.cpp:6077:26 (libxul.so+0x8cce35d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #36 nsFlexContainerFrame::GetMinISize(gfxContext*) gecko/layout/generic/nsFlexContainerFrame.cpp:6111:11 (libxul.so+0x8cce4c5) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #37 nsIFrame::ShrinkISizeToFit(gfxContext*, int, mozilla::EnumSet<mozilla::ComputeSizeFlag, unsigned char>) gecko/layout/generic/nsIFrame.cpp:6602:22 (libxul.so+0x8d689c1) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #38 nsContainerFrame::ComputeAutoSize(gfxContext*, mozilla::WritingMode, mozilla::LogicalSize const&, int, mozilla::LogicalSize const&, mozilla::LogicalSize const&, mozilla::StyleSizeOverrides const&, mozilla::EnumSet<mozilla::ComputeSizeFlag, unsigned char>) gecko/layout/generic/nsContainerFrame.cpp:828:11 (libxul.so+0x8caa1d8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #39 nsIFrame::ComputeSize(gfxContext*, mozilla::WritingMode, mozilla::LogicalSize const&, int, mozilla::LogicalSize const&, mozilla::LogicalSize const&, mozilla::StyleSizeOverrides const&, mozilla::EnumSet<mozilla::ComputeSizeFlag, unsigned char>) gecko/layout/generic/nsIFrame.cpp:6226:7 (libxul.so+0x8d66b85) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #40 nsFlexContainerFrame::ResolveAutoFlexBasisAndMinSize(nsFlexContainerFrame::FlexItem&, mozilla::ReflowInput const&, nsFlexContainerFrame::FlexboxAxisTracker const&) gecko/layout/generic/nsFlexContainerFrame.cpp:1649:54 (libxul.so+0x8cb8e5f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #41 nsFlexContainerFrame::GenerateFlexItemForChild(nsFlexContainerFrame::FlexLine&, nsIFrame*, mozilla::ReflowInput const&, nsFlexContainerFrame::FlexboxAxisTracker const&, int) gecko/layout/generic/nsFlexContainerFrame.cpp:1497:3 (libxul.so+0x8cb780a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #42 nsFlexContainerFrame::GenerateFlexLines(mozilla::ReflowInput const&, int, int, nsTArray<nsFlexContainerFrame::StrutInfo> const&, nsFlexContainerFrame::FlexboxAxisTracker const&, int, nsTArray<nsIFrame*>&, nsTArray<nsFlexContainerFrame::FlexLine>&, bool&) gecko/layout/generic/nsFlexContainerFrame.cpp:4148:7 (libxul.so+0x8cc36f1) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #43 nsFlexContainerFrame::DoFlexLayout(mozilla::ReflowInput const&, int, int, nsFlexContainerFrame::FlexboxAxisTracker const&, int, int, nsTArray<nsFlexContainerFrame::StrutInfo>&, ComputedFlexContainerInfo*) gecko/layout/generic/nsFlexContainerFrame.cpp:5125:3 (libxul.so+0x8cc7808) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #44 nsFlexContainerFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) gecko/layout/generic/nsFlexContainerFrame.cpp:4596:11 (libxul.so+0x8cc56df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #45 nsAbsoluteContainingBlock::ReflowAbsoluteFrame(nsIFrame*, nsPresContext*, mozilla::ReflowInput const&, nsRect const&, nsAbsoluteContainingBlock::AbsPosReflowFlags, nsIFrame*, nsReflowStatus&, mozilla::OverflowAreas*) gecko/layout/generic/nsAbsoluteContainingBlock.cpp:812:14 (libxul.so+0x8c7aeaf) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #46 nsAbsoluteContainingBlock::Reflow(nsContainerFrame*, nsPresContext*, mozilla::ReflowInput const&, nsReflowStatus&, nsRect const&, nsAbsoluteContainingBlock::AbsPosReflowFlags, mozilla::OverflowAreas*) gecko/layout/generic/nsAbsoluteContainingBlock.cpp:219:7 (libxul.so+0x8c796e4) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #47 nsIFrame::ReflowAbsoluteFrames(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&, bool) gecko/layout/generic/nsIFrame.cpp:6815:24 (libxul.so+0x8d69376) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #48 nsIFrame::FinishReflowWithAbsoluteFrames(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&, bool) gecko/layout/generic/nsIFrame.cpp:6782:3 (libxul.so+0x8ccaeed) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #49 nsCanvasFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) gecko/layout/generic/nsCanvasFrame.cpp:842:3 (libxul.so+0x8ca2c0d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #50 nsContainerFrame::ReflowChild(nsIFrame*, nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, mozilla::WritingMode const&, mozilla::LogicalPoint const&, nsSize const&, nsIFrame::ReflowChildFlags, nsReflowStatus&, nsOverflowContinuationTracker*) gecko/layout/generic/nsContainerFrame.cpp:889:14 (libxul.so+0x8ca2ecd) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #51 nsHTMLScrollFrame::ReflowScrolledFrame(mozilla::ScrollReflowInput&, bool, bool, mozilla::ReflowOutput*) gecko/layout/generic/nsGfxScrollFrame.cpp:939:3 (libxul.so+0x8cf2af7) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #52 nsHTMLScrollFrame::ReflowContents(mozilla::ScrollReflowInput&, mozilla::ReflowOutput const&) gecko/layout/generic/nsGfxScrollFrame.cpp:1072:3 (libxul.so+0x8cf3b0f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #53 nsHTMLScrollFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) gecko/layout/generic/nsGfxScrollFrame.cpp:1509:3 (libxul.so+0x8cf8939) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #54 nsContainerFrame::ReflowChild(nsIFrame*, nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, int, int, nsIFrame::ReflowChildFlags, nsReflowStatus&, nsOverflowContinuationTracker*) gecko/layout/generic/nsContainerFrame.cpp:930:14 (libxul.so+0x8c78d01) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #55 mozilla::ViewportFrame::Reflow(nsPresContext*, mozilla::ReflowOutput&, mozilla::ReflowInput const&, nsReflowStatus&) gecko/layout/generic/ViewportFrame.cpp:386:7 (libxul.so+0x8c7867d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #56 mozilla::PresShell::DoReflow(nsIFrame*, bool, mozilla::OverflowChangedTracker*) gecko/layout/base/PresShell.cpp:9680:11 (libxul.so+0x8b69137) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #57 mozilla::PresShell::ProcessReflowCommands(bool) gecko/layout/base/PresShell.cpp:9858:22 (libxul.so+0x8b8cf83) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #58 DoFlushLayout gecko/layout/base/PresShell.cpp:9929:10 (libxul.so+0x8b73d6a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #59 mozilla::PresShell::DoFlushPendingNotifications(mozilla::ChangesToFlush) gecko/layout/base/PresShell.cpp:4367:11 (libxul.so+0x8b73d6a)
    #60 FlushPendingNotifications /builds/worker/workspace/obj-build/dist/include/mozilla/PresShell.h:1472:5 (libxul.so+0x8b2e307) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #61 nsRefreshDriver::Tick(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp, nsRefreshDriver::IsExtraTick) gecko/layout/base/nsRefreshDriver.cpp:2718:20 (libxul.so+0x8b2e307)
    #62 TickDriver gecko/layout/base/nsRefreshDriver.cpp:358:13 (libxul.so+0x8b39142) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #63 mozilla::RefreshDriverTimer::TickRefreshDrivers(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp, nsTArray<RefPtr<nsRefreshDriver>>&) gecko/layout/base/nsRefreshDriver.cpp:336:7 (libxul.so+0x8b39142)
    #64 mozilla::RefreshDriverTimer::Tick(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) gecko/layout/base/nsRefreshDriver.cpp:352:5 (libxul.so+0x8b38f3f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #65 mozilla::VsyncRefreshDriverTimer::RunRefreshDrivers(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) gecko/layout/base/nsRefreshDriver.cpp:965:5 (libxul.so+0x8b38d4b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #66 mozilla::VsyncRefreshDriverTimer::TickRefreshDriver(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) gecko/layout/base/nsRefreshDriver.cpp:827:5 (libxul.so+0x8b38339) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #67 mozilla::VsyncRefreshDriverTimer::NotifyVsyncOnMainThread(mozilla::VsyncEvent const&) gecko/layout/base/nsRefreshDriver.cpp:735:5 (libxul.so+0x8b37ac6) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #68 mozilla::VsyncRefreshDriverTimer::RefreshDriverVsyncObserver::NotifyVsyncTimerOnMainThread() gecko/layout/base/nsRefreshDriver.cpp:577:14 (libxul.so+0x8b374c7) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #69 mozilla::VsyncRefreshDriverTimer::RefreshDriverVsyncObserver::NotifyVsync(mozilla::VsyncEvent const&) gecko/layout/base/nsRefreshDriver.cpp:534:9 (libxul.so+0x8b37249) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #70 mozilla::dom::VsyncMainChild::RecvNotify(mozilla::VsyncEvent const&, float const&) gecko/dom/ipc/VsyncMainChild.cpp:66:15 (libxul.so+0x7f9a889) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #71 mozilla::dom::PVsyncChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PVsyncChild.cpp:220:78 (libxul.so+0x81c2cdb) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #72 mozilla::ipc::PBackgroundChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundChild.cpp:5537:32 (libxul.so+0x4974c1a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #73 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x492c0df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #74 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x492a7d8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #75 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x492ade3) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #76 mozilla::ipc::MessageChannel::MessageTask::Run() gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x492b727) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #77 mozilla::RunnableTask::Run() gecko/xpcom/threads/TaskController.cpp:559:16 (libxul.so+0x3e0d052) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #78 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3e03b13) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #79 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3e02256) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #80 mozilla::TaskController::ProcessPendingMTTask(bool) gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x3e026cc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #81 operator() gecko/xpcom/threads/TaskController.cpp:221:37 (libxul.so+0x3e0ff77) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #82 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3e0ff77)
    #83 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x3e25a9a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #84 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #85 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x4930156) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #86 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x4930bab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #87 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #88 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #89 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #90 nsBaseAppShell::Run() gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8763113) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #91 XRE_RunAppShell() gecko/toolkit/xre/nsEmbedFunctions.cpp:721:20 (libxul.so+0xaa23eff) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #92 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x4930b5a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #93 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #94 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #95 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #96 XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/nsEmbedFunctions.cpp:656:34 (libxul.so+0xaa23b5d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #97 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xaa2fed2) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #98 content_process_main gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x142521) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #99 main gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x142521)

  Previous read of size 4 at 0x7b7800014d78 by thread T28 (mutexes: write M0):
    #0 gfxPlatformFontList::StartCmapLoadingFromFamily(unsigned int) gecko/gfx/thebes/gfxPlatformFontList.cpp:1313:21 (libxul.so+0x51e8db5) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #1 gfxFontGroup::FindFallbackFaceForChar(mozilla::fontlist::Family*, unsigned int, unsigned int, eFontPresentation) gecko/gfx/thebes/gfxTextRun.cpp:2946:10 (libxul.so+0x520762a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #2 gfxFontGroup::FindFallbackFaceForChar(gfxFontGroup::FamilyFace const&, unsigned int, unsigned int, eFontPresentation) gecko/gfx/thebes/gfxTextRun.cpp:2963:12 (libxul.so+0x52077df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #3 gfxFontGroup::FindFontForChar(unsigned int, unsigned int, unsigned int, mozilla::intl::Script, gfxFont*, FontMatchType*) gecko/gfx/thebes/gfxTextRun.cpp:3310:16 (libxul.so+0x520458b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #4 void gfxFontGroup::ComputeRanges<char16_t>(nsTArray<gfxFontGroup::TextRange>&, char16_t const*, unsigned int, mozilla::intl::Script, mozilla::gfx::ShapedTextFlags) gecko/gfx/thebes/gfxTextRun.cpp:3479:11 (libxul.so+0x522106c) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #5 void gfxFontGroup::InitScriptRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, unsigned int, mozilla::intl::Script, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2708:3 (libxul.so+0x521ea34) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #6 void gfxFontGroup::InitTextRun<char16_t>(mozilla::gfx::DrawTarget*, gfxTextRun*, char16_t const*, unsigned int, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2632:9 (libxul.so+0x5206b94) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #7 already_AddRefed<gfxTextRun> gfxFontGroup::MakeTextRun<char16_t>(char16_t const*, unsigned int, gfxTextRunFactory::Parameters const*, mozilla::gfx::ShapedTextFlags, nsTextFrameUtils::Flags, gfxMissingFontRecorder*) gecko/gfx/thebes/gfxTextRun.cpp:2498:3 (libxul.so+0x52064ef) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #8 MakeTextRun<char16_t> /builds/worker/workspace/obj-build/dist/include/gfxTextRun.h:971:12 (libxul.so+0x6926869) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #9 mozilla::dom::CanvasBidiProcessor::SetText(char16_t const*, int, mozilla::intl::BidiDirection) gecko/dom/canvas/CanvasRenderingContext2D.cpp:4249:26 (libxul.so+0x6926869)
    #10 nsBidiPresUtils::ProcessSimpleRun(char16_t const*, unsigned long, mozilla::intl::BidiEmbeddingLevel, nsPresContext*, nsBidiPresUtils::BidiProcessor&, nsBidiPresUtils::Mode, nsBidiPositionResolve*, int, int*) gecko/layout/base/nsBidiPresUtils.cpp:2384:14 (libxul.so+0x8bb6014) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #11 nsBidiPresUtils::ProcessText(char16_t const*, unsigned long, mozilla::intl::BidiEmbeddingLevel, nsPresContext*, nsBidiPresUtils::BidiProcessor&, nsBidiPresUtils::Mode, nsBidiPositionResolve*, int, int*, mozilla::intl::Bidi&) gecko/layout/base/nsBidiPresUtils.cpp:2165:5 (libxul.so+0x8bb5de5) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #12 mozilla::dom::CanvasRenderingContext2D::DrawOrMeasureText(nsTSubstring<char16_t> const&, float, float, mozilla::dom::Optional<double> const&, mozilla::dom::CanvasRenderingContext2D::TextDrawOperation, mozilla::ErrorResult&) gecko/dom/canvas/CanvasRenderingContext2D.cpp:4652:12 (libxul.so+0x6887ed0) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #13 mozilla::dom::CanvasRenderingContext2D::FillText(nsTSubstring<char16_t> const&, double, double, mozilla::dom::Optional<double> const&, mozilla::ErrorResult&) gecko/dom/canvas/CanvasRenderingContext2D.cpp:4119:37 (libxul.so+0x68872e3) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #14 mozilla::dom::OffscreenCanvasRenderingContext2D_Binding::fillText(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/OffscreenCanvasRenderingContext2DBinding.cpp:3863:24 (libxul.so+0x5b8371a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #15 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) gecko/dom/bindings/BindingUtils.cpp:3327:13 (libxul.so+0x67a55a3) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #16 CallJSNative gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xabbc159) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #17 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xabbc159)
    #18 InternalCall gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xabccabc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #19 CallFromStack gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xabccabc)
    #20 js::Interpret(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:3395:16 (libxul.so+0xabccabc)
    #21 MaybeEnterInterpreterTrampoline gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xabbb7bc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #22 js::RunScript(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xabbb7bc)
    #23 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) gecko/js/src/vm/Interpreter.cpp:845:13 (libxul.so+0xabbde0e) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #24 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) gecko/js/src/vm/Interpreter.cpp:877:10 (libxul.so+0xabbdfb1) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #25 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) gecko/js/src/vm/CompilationAndEvaluation.cpp:494:10 (libxul.so+0xac77388) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #26 JS_ExecuteScript(JSContext*, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) gecko/js/src/vm/CompilationAndEvaluation.cpp:511:10 (libxul.so+0xac771d2) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #27 EvaluateSourceBuffer gecko/dom/workers/ScriptLoader.cpp:469:10 (libxul.so+0x820bf92) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #28 mozilla::dom::workerinternals::loader::WorkerScriptLoader::EvaluateScript(JSContext*, JS::loader::ScriptLoadRequest*) gecko/dom/workers/ScriptLoader.cpp:1247:32 (libxul.so+0x820bf92)
    #29 mozilla::dom::workerinternals::loader::WorkerScriptLoader::ProcessPendingRequests(JSContext*) gecko/dom/workers/ScriptLoader.cpp:853:10 (libxul.so+0x820b6c1) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #30 mozilla::dom::workerinternals::loader::ScriptExecutorRunnable::ProcessClassicScripts(JSContext*, mozilla::dom::WorkerPrivate*) gecko/dom/workers/ScriptLoader.cpp:1721:25 (libxul.so+0x8210e5a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #31 mozilla::dom::workerinternals::loader::ScriptExecutorRunnable::WorkerRun(JSContext*, mozilla::dom::WorkerPrivate*) gecko/dom/workers/ScriptLoader.cpp:1737:10 (libxul.so+0x8210f1e) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #32 mozilla::dom::WorkerRunnable::Run() gecko/dom/workers/WorkerRunnable.cpp:372:12 (libxul.so+0x8244c90) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #33 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x3e25c6c) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #34 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #35 mozilla::dom::WorkerPrivate::RunCurrentSyncLoop() gecko/dom/workers/WorkerPrivate.cpp:4495:9 (libxul.so+0x823b33b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #36 mozilla::dom::AutoSyncLoopHolder::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/dom/WorkerPrivate.h:1613:27 (libxul.so+0x6e71586) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #37 mozilla::dom::workerinternals::(anonymous namespace)::LoadAllScripts(mozilla::dom::WorkerPrivate*, mozilla::UniquePtr<mozilla::dom::SerializedStackHolder, mozilla::DefaultDelete<mozilla::dom::SerializedStackHolder>>, nsTArray<nsTString<char16_t>> const&, bool, mozilla::dom::WorkerScriptType, mozilla::ErrorResult&, mozilla::Encoding const*) gecko/dom/workers/ScriptLoader.cpp:262:14 (libxul.so+0x8211ad8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #38 mozilla::dom::workerinternals::LoadMainScript(mozilla::dom::WorkerPrivate*, mozilla::UniquePtr<mozilla::dom::SerializedStackHolder, mozilla::DefaultDelete<mozilla::dom::SerializedStackHolder>>, nsTSubstring<char16_t> const&, mozilla::dom::WorkerScriptType, mozilla::ErrorResult&, mozilla::Encoding const*) gecko/dom/workers/ScriptLoader.cpp:1862:3 (libxul.so+0x8211611) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #39 mozilla::dom::(anonymous namespace)::CompileScriptRunnable::WorkerRun(JSContext*, mozilla::dom::WorkerPrivate*) gecko/dom/workers/WorkerPrivate.cpp:385:5 (libxul.so+0x8252aab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #40 mozilla::dom::WorkerRunnable::Run() gecko/dom/workers/WorkerRunnable.cpp:372:12 (libxul.so+0x8244c90) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #41 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x3e25c6c) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #42 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #43 mozilla::dom::WorkerPrivate::DoRunLoop(JSContext*) gecko/dom/workers/WorkerPrivate.cpp:3411:7 (libxul.so+0x8235353) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #44 mozilla::dom::workerinternals::(anonymous namespace)::WorkerThreadPrimaryRunnable::Run() gecko/dom/workers/RuntimeService.cpp:2114:42 (libxul.so+0x821c011) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #45 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x3e25c6c) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #46 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #47 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x4930c6e) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #48 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #49 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #50 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #51 nsThread::ThreadFunc(void*) gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x3e216e9) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #52 _pt_root gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4de89) (BuildId: ac5b7609f0c36fa43bb9e877db48c8c56eb2bf13)

  Location is heap block of size 2640 at 0x7b7800014400 allocated by main thread:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:692:5 (firefox-bin+0xb7e3c) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #1 moz_xmalloc gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x144698) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x5162104) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #3 gfxPlatformGtk::CreatePlatformFontList() gecko/gfx/thebes/gfxPlatformGtk.cpp:439:42 (libxul.so+0x5162104)
    #4 gfxPlatform::Init() gecko/gfx/thebes/gfxPlatform.cpp:978:19 (libxul.so+0x515394f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #5 gfxPlatform::InitChild(mozilla::gfx::ContentDeviceData const&) gecko/gfx/thebes/gfxPlatform.cpp:478:3 (libxul.so+0x5154311) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #6 InitGraphicsDeviceData gecko/dom/ipc/ContentChild.cpp:1307:3 (libxul.so+0x7f7ae57) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #7 mozilla::dom::ContentChild::RecvSetXPCOMProcessAttributes(mozilla::dom::XPCOMInitData&&, mozilla::dom::ipc::StructuredCloneData const&, mozilla::widget::FullLookAndFeel&&, mozilla::dom::SystemFontList&&, mozilla::Maybe<mozilla::UniquePtr<int, mozilla::detail::FileHandleDeleter>>&&, unsigned long const&, nsTArray<mozilla::UniquePtr<int, mozilla::detail::FileHandleDeleter>>&&, bool const&) gecko/dom/ipc/ContentChild.cpp:682:3 (libxul.so+0x7f7ae57)
    #8 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:11749:80 (libxul.so+0x81081d0) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #9 mozilla::dom::ContentChild::OnMessageReceived(IPC::Message const&) gecko/dom/ipc/ContentChild.cpp:3724:25 (libxul.so+0x7f881c0) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #10 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x492c0df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #11 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x492a7d8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #12 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x492ade3) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #13 mozilla::ipc::MessageChannel::MessageTask::Run() gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x492b727) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #14 mozilla::RunnableTask::Run() gecko/xpcom/threads/TaskController.cpp:559:16 (libxul.so+0x3e0d052) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #15 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3e03b13) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #16 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3e02256) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #17 mozilla::TaskController::ProcessPendingMTTask(bool) gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x3e0264f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #18 operator() gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x3e0ff24) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #19 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3e0ff24)
    #20 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x3e25a9a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #21 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #22 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x49300de) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #23 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x4930bab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #24 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #25 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #26 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #27 nsBaseAppShell::Run() gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8763113) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #28 XRE_RunAppShell() gecko/toolkit/xre/nsEmbedFunctions.cpp:721:20 (libxul.so+0xaa23eff) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #29 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x4930b5a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #30 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #31 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #32 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #33 XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/nsEmbedFunctions.cpp:656:34 (libxul.so+0xaa23b5d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #34 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xaa2fed2) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #35 content_process_main gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x142521) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #36 main gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x142521)

  Mutex M0 (0x7b7800014438) created at:
    #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1341:3 (firefox-bin+0xbb4e0) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #1 mozilla::RecursiveMutex::RecursiveMutex(char const*) gecko/xpcom/threads/RecursiveMutex.cpp:50:3 (libxul.so+0x3dfe887) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #2 gfxPlatformFontList::gfxPlatformFontList(bool) gecko/gfx/thebes/gfxPlatformFontList.cpp:290:7 (libxul.so+0x51e198b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #3 gfxFcPlatformFontList::gfxFcPlatformFontList() gecko/gfx/thebes/gfxFcPlatformFontList.cpp:1352:24 (libxul.so+0x5140f64) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #4 gfxPlatformGtk::CreatePlatformFontList() gecko/gfx/thebes/gfxPlatformGtk.cpp:439:46 (libxul.so+0x516210f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #5 gfxPlatform::Init() gecko/gfx/thebes/gfxPlatform.cpp:978:19 (libxul.so+0x515394f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #6 gfxPlatform::InitChild(mozilla::gfx::ContentDeviceData const&) gecko/gfx/thebes/gfxPlatform.cpp:478:3 (libxul.so+0x5154311) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #7 InitGraphicsDeviceData gecko/dom/ipc/ContentChild.cpp:1307:3 (libxul.so+0x7f7ae57) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #8 mozilla::dom::ContentChild::RecvSetXPCOMProcessAttributes(mozilla::dom::XPCOMInitData&&, mozilla::dom::ipc::StructuredCloneData const&, mozilla::widget::FullLookAndFeel&&, mozilla::dom::SystemFontList&&, mozilla::Maybe<mozilla::UniquePtr<int, mozilla::detail::FileHandleDeleter>>&&, unsigned long const&, nsTArray<mozilla::UniquePtr<int, mozilla::detail::FileHandleDeleter>>&&, bool const&) gecko/dom/ipc/ContentChild.cpp:682:3 (libxul.so+0x7f7ae57)
    #9 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:11749:80 (libxul.so+0x81081d0) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #10 mozilla::dom::ContentChild::OnMessageReceived(IPC::Message const&) gecko/dom/ipc/ContentChild.cpp:3724:25 (libxul.so+0x7f881c0) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #11 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x492c0df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #12 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x492a7d8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #13 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x492ade3) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #14 mozilla::ipc::MessageChannel::MessageTask::Run() gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x492b727) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #15 mozilla::RunnableTask::Run() gecko/xpcom/threads/TaskController.cpp:559:16 (libxul.so+0x3e0d052) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #16 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3e03b13) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #17 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3e02256) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #18 mozilla::TaskController::ProcessPendingMTTask(bool) gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x3e0264f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #19 operator() gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x3e0ff24) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #20 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3e0ff24)
    #21 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x3e25a9a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #22 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #23 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x49300de) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #24 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x4930bab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #25 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #26 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #27 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #28 nsBaseAppShell::Run() gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8763113) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #29 XRE_RunAppShell() gecko/toolkit/xre/nsEmbedFunctions.cpp:721:20 (libxul.so+0xaa23eff) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #30 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x4930b5a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #31 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #32 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #33 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #34 XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/nsEmbedFunctions.cpp:656:34 (libxul.so+0xaa23b5d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #35 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xaa2fed2) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #36 content_process_main gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x142521) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #37 main gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x142521)

  Thread T28 'DOM Worker' (tid=87872, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xb9b6b) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #1 _PR_CreateThread gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4509e) (BuildId: ac5b7609f0c36fa43bb9e877db48c8c56eb2bf13)
    #2 PR_CreateThread gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3a124) (BuildId: ac5b7609f0c36fa43bb9e877db48c8c56eb2bf13)
    #3 nsThread::Init(nsTSubstring<char> const&) gecko/xpcom/threads/nsThread.cpp:634:18 (libxul.so+0x3e22fb5) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #4 mozilla::dom::WorkerThread::Create(mozilla::dom::WorkerThreadFriendKey const&) gecko/dom/workers/WorkerThread.cpp:101:7 (libxul.so+0x824f93b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #5 mozilla::dom::workerinternals::RuntimeService::ScheduleWorker(mozilla::dom::WorkerPrivate&) gecko/dom/workers/RuntimeService.cpp:1313:37 (libxul.so+0x8204a83) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #6 mozilla::dom::workerinternals::RuntimeService::RegisterWorker(mozilla::dom::WorkerPrivate&) gecko/dom/workers/RuntimeService.cpp:1195:19 (libxul.so+0x8203e77) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #7 mozilla::dom::WorkerPrivate::Constructor(JSContext*, nsTSubstring<char16_t> const&, bool, mozilla::dom::WorkerKind, mozilla::dom::RequestCredentials, mozilla::dom::WorkerType, nsTSubstring<char16_t> const&, nsTSubstring<char> const&, mozilla::dom::WorkerLoadInfo*, mozilla::ErrorResult&, nsTString<char16_t>, std::function<void (bool)>&&, std::function<void ()>&&) gecko/dom/workers/WorkerPrivate.cpp:2690:24 (libxul.so+0x82316df) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #8 mozilla::dom::Worker::Constructor(mozilla::dom::GlobalObject const&, nsTSubstring<char16_t> const&, mozilla::dom::WorkerOptions const&, mozilla::ErrorResult&) gecko/dom/workers/Worker.cpp:50:41 (libxul.so+0x8211e62) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #9 mozilla::dom::Worker_Binding::_constructor(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/WorkerBinding.cpp:1158:52 (libxul.so+0x62fa393) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #10 CallJSNative gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xabbd62a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #11 CallJSNativeConstructor gecko/js/src/vm/Interpreter.cpp:502:8 (libxul.so+0xabbd62a)
    #12 InternalConstruct(JSContext*, js::AnyConstructArgs const&, js::CallReason) gecko/js/src/vm/Interpreter.cpp:727:10 (libxul.so+0xabbd62a)
    #13 ConstructFromStack gecko/js/src/vm/Interpreter.cpp:755:10 (libxul.so+0xabcca6a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #14 js::Interpret(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:3380:16 (libxul.so+0xabcca6a)
    #15 MaybeEnterInterpreterTrampoline gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xabbb7bc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #16 js::RunScript(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xabbb7bc)
    #17 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xabbc229) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #18 InternalCall gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xabbcde7) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #19 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xabbcde7)
    #20 js::PromiseObject::create(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSObject*>, bool) gecko/js/src/builtin/Promise.cpp:2872:15 (libxul.so+0xad9a65b) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #21 PromiseConstructor(JSContext*, unsigned int, JS::Value*) gecko/js/src/builtin/Promise.cpp:2783:7 (libxul.so+0xadc4b6d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #22 CallJSNative gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xabbd3ba) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #23 CallJSNativeConstructor gecko/js/src/vm/Interpreter.cpp:502:8 (libxul.so+0xabbd3ba)
    #24 InternalConstruct(JSContext*, js::AnyConstructArgs const&, js::CallReason) gecko/js/src/vm/Interpreter.cpp:708:14 (libxul.so+0xabbd3ba)
    #25 ConstructFromStack gecko/js/src/vm/Interpreter.cpp:755:10 (libxul.so+0xabcca6a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #26 js::Interpret(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:3380:16 (libxul.so+0xabcca6a)
    #27 MaybeEnterInterpreterTrampoline gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xabbb7bc) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #28 js::RunScript(JSContext*, js::RunState&) gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xabbb7bc)
    #29 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) gecko/js/src/vm/Interpreter.cpp:845:13 (libxul.so+0xabbde0e) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #30 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) gecko/js/src/vm/Interpreter.cpp:877:10 (libxul.so+0xabbdfb1) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #31 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) gecko/js/src/vm/CompilationAndEvaluation.cpp:494:10 (libxul.so+0xac77388) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #32 JS_ExecuteScript(JSContext*, JS::Handle<JSScript*>) gecko/js/src/vm/CompilationAndEvaluation.cpp:518:10 (libxul.so+0xac77504) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #33 mozilla::dom::JSExecutionContext::ExecScript() gecko/dom/base/JSExecutionContext.cpp:238:8 (libxul.so+0x569ecb8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #34 ExecuteCompiledScript gecko/dom/script/ScriptLoader.cpp:2429:16 (libxul.so+0x8510bab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #35 mozilla::dom::ScriptLoader::EvaluateScript(nsIGlobalObject*, JS::loader::ScriptLoadRequest*) gecko/dom/script/ScriptLoader.cpp:2692:12 (libxul.so+0x8510bab)
    #36 mozilla::dom::ScriptLoader::EvaluateScriptElement(JS::loader::ScriptLoadRequest*) gecko/dom/script/ScriptLoader.cpp:2498:10 (libxul.so+0x8510153) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #37 mozilla::dom::ScriptLoader::ProcessRequest(JS::loader::ScriptLoadRequest*) gecko/dom/script/ScriptLoader.cpp:2140:10 (libxul.so+0x850ba8d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #38 mozilla::dom::ScriptLoader::ProcessPendingRequests() gecko/dom/script/ScriptLoader.cpp:3006:5 (libxul.so+0x850f3d8) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #39 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1164:18 (libxul.so+0x851ae59) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #40 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x851ae59)
    #41 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x851ae59)
    #42 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x851ae59)
    #43 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x851ae59)
    #44 apply<mozilla::dom::ScriptLoader, void (mozilla::dom::ScriptLoader::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1162:12 (libxul.so+0x851ae59)
    #45 mozilla::detail::RunnableMethodImpl<mozilla::dom::ScriptLoader*, void (mozilla::dom::ScriptLoader::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1213:13 (libxul.so+0x851ae59)
    #46 mozilla::RunnableTask::Run() gecko/xpcom/threads/TaskController.cpp:559:16 (libxul.so+0x3e0d052) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #47 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3e03b13) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #48 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3e02256) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #49 mozilla::TaskController::ProcessPendingMTTask(bool) gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x3e0264f) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #50 operator() gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x3e0ff24) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #51 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3e0ff24)
    #52 nsThread::ProcessNextEvent(bool, bool*) gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x3e25a9a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #53 NS_ProcessNextEvent(nsIThread*, bool) gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3e2c026) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #54 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x49300de) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #55 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x4930bab) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #56 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #57 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #58 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #59 nsBaseAppShell::Run() gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8763113) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #60 XRE_RunAppShell() gecko/toolkit/xre/nsEmbedFunctions.cpp:721:20 (libxul.so+0xaa23eff) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #61 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x4930b5a) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #62 RunInternal gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x48aaa38) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #63 RunHandler gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x48aaa38)
    #64 MessageLoop::Run() gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x48aaa38)
    #65 XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/nsEmbedFunctions.cpp:656:34 (libxul.so+0xaa23b5d) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #66 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xaa2fed2) (BuildId: b713c17191681f20825e7aed83720f2a87d01ace)
    #67 content_process_main gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x142521) (BuildId: 0b44e90728e8775ad0b396ccc8665a89165253c3)
    #68 main gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x142521)
```

---

## Comment 1 by continuation@gmail.com
*2023-09-13T22:41:50Z*

This looks like a race on gfxPlatformFontList::mStartedLoadingCmapsFrom.

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2023-09-26T12:06:10Z*

The severity field is not set for this bug.
:lsalzman, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity.py).

---

## Comment 3 by jfkthame@gmail.com
*2023-09-26T14:50:05Z*

Created attachment 9355109
Bug 1852596 r=#gfx-reviewers

---

## Comment 4 by pulsebot@bmo.tld
*2023-09-27T10:41:52Z*

Pushed by jkew@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1b42f3ff5353
r=gfx-reviewers,aosmond

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2023-09-27T21:28:36Z*

https://hg.mozilla.org/mozilla-central/rev/1b42f3ff5353

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2023-09-28T12:01:31Z*

The patch landed in nightly and beta is affected.
:jfkthame, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox119` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 7 by jfkthame@gmail.com
*2023-10-10T14:36:37Z*

Comment on attachment 9355109
Bug 1852596 r=#gfx-reviewers

### Beta/Release Uplift Approval Request
* **User impact if declined**: Data race could result in font character-map loading errors (or possibly other forms of font-list corruption?)
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: (No reliable STR; race warning observed sporadically with TSan build)
* **List of other uplifts needed**: n/a
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Simple patch to add locking during potentially-problematic call
* **String changes made/needed**: n/a
* **Is Android affected?**: Yes

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: My guess is this is unlikely to be exploitable, but it's difficult to foresee all possible implications of a data race and the potential inconsistencies in the font list that could result. Given the trivial nature of the patch, I think it makes sense to take as a precaution.
* **User impact if declined**: Data race could result in font character-map loading errors (or possibly other forms of font-list corruption?)
* **Fix Landed on Version**: 120
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Simple patch to add locking during potentially-problematic call

---

## Comment 8 by dmeehan@mozilla.com
*2023-10-10T14:41:55Z*

Comment on attachment 9355109
Bug 1852596 r=#gfx-reviewers

Approved for 119.0b8

---

## Comment 9 by pulsebot@bmo.tld
*2023-10-10T14:42:42Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/fd6c29d7603a

---

## Comment 10 by pulsebot@bmo.tld
*2023-10-12T14:17:28Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/006cc93fc76b

---

## Comment 11 by dmeehan@mozilla.com
*2023-10-12T14:18:48Z*

Comment on attachment 9355109
Bug 1852596 r=#gfx-reviewers

Approved for 115.4esr.

---

## Comment 12 by dveditz@mozilla.com
*2024-04-29T06:35:02Z*

Bulk-unhiding security bugs fixed in Firefox 119-121 (Fall 2023). Use "moo-doctrine-subsidy" to filter

---
