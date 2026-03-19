# Comments for MOZILLA-1888566

## Comment 0 by twsmith@mozilla.com
*2024-03-28T22:10:02Z*

Found with m-c 20240327-1e79b6199559 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

STR: 
- Launch browser and visit site

This issue was triggered by visiting `http://osu.edu/`.

```
WARNING: ThreadSanitizer: lock-order-inversion (potential deadlock) (pid=3094)
  Cycle in lock order graph: M0 (0x7b44000d35a8) => M1 (0x7b2400040ce8) => M0

  Mutex M1 acquired here while holding mutex M0 in main thread:
    #0 pthread_rwlock_wrlock /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1504:3 (firefox-bin+0xd69fb) (BuildId: 930915eac68e590a2ef48fe9a464a71c0c5f0807)
    #1 mozilla::detail::RWLockImpl::writeLock() /builds/worker/checkouts/gecko/mozglue/misc/RWLock_posix.cpp:57:3 (firefox-bin+0x1cd025) (BuildId: 930915eac68e590a2ef48fe9a464a71c0c5f0807)
    #2 WriteLock /builds/worker/workspace/obj-build/dist/include/mozilla/RWLock.h:65:67 (libxul.so+0x46a39e7) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #3 BaseAutoWriteLock /builds/worker/workspace/obj-build/dist/include/mozilla/RWLock.h:156:12 (libxul.so+0x46a39e7)
    #4 gfxUserFontFamily::AddFontEntry(gfxFontEntry*) /builds/worker/checkouts/gecko/gfx/thebes/gfxUserFontSet.h:185:28 (libxul.so+0x46a39e7)
    #5 gfxUserFontSet::AddUserFontEntry(nsTString<char> const&, gfxUserFontEntry*) /builds/worker/checkouts/gecko/gfx/thebes/gfxUserFontSet.cpp:1042:11 (libxul.so+0x46a368c) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #6 mozilla::dom::FontFaceSetDocumentImpl::InsertRuleFontFace(mozilla::dom::FontFaceImpl*, mozilla::dom::FontFace*, mozilla::StyleOrigin, nsTArray<mozilla::dom::FontFaceSetImpl::FontFaceRecord>&, bool&) /builds/worker/checkouts/gecko/layout/style/FontFaceSetDocumentImpl.cpp:619:3 (libxul.so+0x80eb465) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #7 mozilla::dom::FontFaceSetDocumentImpl::UpdateRules(nsTArray<nsFontFaceRuleContainer> const&) /builds/worker/checkouts/gecko/layout/style/FontFaceSetDocumentImpl.cpp:451:5 (libxul.so+0x80ea78e) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #8 mozilla::dom::FontFaceSet::UpdateRules(nsTArray<nsFontFaceRuleContainer> const&) /builds/worker/checkouts/gecko/layout/style/FontFaceSet.cpp:363:17 (libxul.so+0x80e6cf3) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #9 mozilla::dom::Document::FlushUserFontSet() /builds/worker/checkouts/gecko/dom/base/Document.cpp:16689:31 (libxul.so+0x4ac610e) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #10 mozilla::PresShell::DoFlushPendingNotifications(mozilla::ChangesToFlush) /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:4339:18 (libxul.so+0x81d561e) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #11 FlushPendingNotifications /builds/worker/workspace/obj-build/dist/include/mozilla/PresShell.h:1480:5 (libxul.so+0x8194c7b) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #12 nsRefreshDriver::TickObserverArray(unsigned int, mozilla::TimeStamp) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:2501:20 (libxul.so+0x8194c7b)
    #13 nsRefreshDriver::Tick(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp, nsRefreshDriver::IsExtraTick) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:2735:28 (libxul.so+0x81903a9) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #14 TickDriver /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:367:13 (libxul.so+0x819be92) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #15 mozilla::RefreshDriverTimer::TickRefreshDrivers(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp, nsTArray<RefPtr<nsRefreshDriver>>&) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:345:7 (libxul.so+0x819be92)
    #16 mozilla::RefreshDriverTimer::Tick(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:361:5 (libxul.so+0x819bc8f) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #17 mozilla::VsyncRefreshDriverTimer::RunRefreshDrivers(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:951:5 (libxul.so+0x819ba9b) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #18 mozilla::VsyncRefreshDriverTimer::TickRefreshDriver(mozilla::layers::BaseTransactionId<mozilla::VsyncIdType>, mozilla::TimeStamp) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:861:5 (libxul.so+0x819afb0) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #19 mozilla::VsyncRefreshDriverTimer::NotifyVsyncOnMainThread(mozilla::VsyncEvent const&) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:758:5 (libxul.so+0x819a6a7) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #20 mozilla::VsyncRefreshDriverTimer::RefreshDriverVsyncObserver::NotifyVsyncTimerOnMainThread() /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:592:14 (libxul.so+0x819a017) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #21 mozilla::VsyncRefreshDriverTimer::RefreshDriverVsyncObserver::NotifyVsync(mozilla::VsyncEvent const&) /builds/worker/checkouts/gecko/layout/base/nsRefreshDriver.cpp:549:9 (libxul.so+0x8199d99) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #22 mozilla::dom::VsyncMainChild::RecvNotify(mozilla::VsyncEvent const&, float const&) /builds/worker/checkouts/gecko/dom/ipc/VsyncMainChild.cpp:66:15 (libxul.so+0x75ce1a9) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #23 mozilla::dom::PVsyncChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PVsyncChild.cpp:237:78 (libxul.so+0x77edf79) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #24 mozilla::ipc::PBackgroundChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundChild.cpp:5559:32 (libxul.so+0x3da9655) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #25 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1818:25 (libxul.so+0x3d5f1bf) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #26 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1737:9 (libxul.so+0x3d5d8a8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #27 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1530:3 (libxul.so+0x3d5deb3) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #28 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1628:14 (libxul.so+0x3d5e7f7) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #29 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:578:16 (libxul.so+0x3214392) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #30 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:905:26 (libxul.so+0x320895e) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #31 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:728:15 (libxul.so+0x3207186) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #32 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:514:36 (libxul.so+0x320753c) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #33 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:235:37 (libxul.so+0x3217687) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #34 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3217687)
    #35 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x322c5d8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #36 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3232d84) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #37 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x3d63266) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #38 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x3d63cbb) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #39 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd84f8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #40 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd84f8)
    #41 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd84f8)
    #42 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7db8de3) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #43 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:470:33 (libxul.so+0x7eab59c) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #44 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:712:20 (libxul.so+0x9d15f7f) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #45 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x3d63c6a) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #46 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd84f8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #47 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd84f8)
    #48 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd84f8)
    #49 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:647:34 (libxul.so+0x9d15bd0) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #50 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x9d220c2) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #51 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x15c2c2) (BuildId: 930915eac68e590a2ef48fe9a464a71c0c5f0807)
    #52 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x15c2c2)

    Hint: use TSAN_OPTIONS=second_deadlock_stack=1 to get more informative warning message

  Mutex M0 acquired here while holding mutex M1 in main thread:
    #0 pthread_mutex_lock /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1339:3 (firefox-bin+0xd510b) (BuildId: 930915eac68e590a2ef48fe9a464a71c0c5f0807)
    #1 mozilla::RecursiveMutex::LockInternal() /builds/worker/checkouts/gecko/xpcom/threads/RecursiveMutex.cpp:71:3 (libxul.so+0x3203775) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #2 Lock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:31:42 (libxul.so+0x80f1bd0) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #3 RecursiveMutexAutoLock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:80:22 (libxul.so+0x80f1bd0)
    #4 RemoveLoader /builds/worker/checkouts/gecko/layout/style/FontFaceSetImpl.cpp:344:26 (libxul.so+0x80f1bd0)
    #5 non-virtual thunk to mozilla::dom::FontFaceSetImpl::RemoveLoader(nsFontFaceLoader*) /builds/worker/checkouts/gecko/layout/style/FontFaceSetImpl.cpp (libxul.so+0x80f1bd0)
    #6 gfxUserFontSet::ForgetLocalFace(gfxUserFontFamily*) /builds/worker/checkouts/gecko/gfx/thebes/gfxUserFontSet.cpp:1119:9 (libxul.so+0x46a418b) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #7 mozilla::dom::FontFaceSetImpl::ForgetLocalFaces() /builds/worker/checkouts/gecko/layout/style/FontFaceSetImpl.cpp:943:5 (libxul.so+0x80f45a8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #8 nsPresContext::ForceReflowForFontInfoUpdate(bool) /builds/worker/checkouts/gecko/layout/base/nsPresContext.cpp:213:23 (libxul.so+0x828f6c6) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #9 mozilla::PresShell::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:10182:19 (libxul.so+0x81f032a) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #10 non-virtual thunk to mozilla::PresShell::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/layout/base/PresShell.cpp (libxul.so+0x81f0359) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #11 NotifyObservers /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:71:19 (libxul.so+0x3184445) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #12 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:289:19 (libxul.so+0x3184445)
    #13 gfxPlatform::ForceGlobalReflow(gfxPlatform::NeedsReframe, gfxPlatform::BroadcastToChildren) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:2267:10 (libxul.so+0x45e80fb) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #14 gfxPlatformFontList::ForceGlobalReflowLocked(gfxPlatform::NeedsReframe, gfxPlatform::BroadcastToChildren) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:2776:3 (libxul.so+0x46777db) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #15 gfxPlatformFontList::UpdateFontList(bool) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:959:7 (libxul.so+0x4676826) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #16 gfxPlatform::UpdateFontList(bool) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1763:44 (libxul.so+0x45e70c0) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #17 mozilla::dom::ContentChild::RecvRebuildFontList(bool const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:2430:33 (libxul.so+0x75b5fb4) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #18 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:10298:80 (libxul.so+0x772fa69) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #19 mozilla::dom::ContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:3710:25 (libxul.so+0x75bbc10) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #20 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1818:25 (libxul.so+0x3d5f1bf) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #21 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1737:9 (libxul.so+0x3d5d8a8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #22 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1530:3 (libxul.so+0x3d5deb3) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #23 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1628:14 (libxul.so+0x3d5e7f7) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #24 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:578:16 (libxul.so+0x3214392) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #25 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:905:26 (libxul.so+0x320895e) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #26 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:728:15 (libxul.so+0x3207186) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #27 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:514:36 (libxul.so+0x32074bf) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #28 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:232:37 (libxul.so+0x3217634) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #29 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3217634)
    #30 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x322c5d8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #31 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3232d84) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #32 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x3d631ee) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #33 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x3d63cbb) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #34 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd84f8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #35 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd84f8)
    #36 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd84f8)
    #37 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7db8de3) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #38 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:470:33 (libxul.so+0x7eab59c) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #39 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:712:20 (libxul.so+0x9d15f7f) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #40 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x3d63c6a) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #41 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd84f8) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #42 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd84f8)
    #43 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd84f8)
    #44 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:647:34 (libxul.so+0x9d15bd0) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #45 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x9d220c2) (BuildId: 3f39278d8bd5ff2b2f73f33030e31d4a0c13a210)
    #46 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x15c2c2) (BuildId: 930915eac68e590a2ef48fe9a464a71c0c5f0807)
    #47 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x15c2c2)
```

---

## Comment 1 by release-mgmt-account-bot@mozilla.tld
*2024-03-28T22:42:34Z*

Set release status flags based on info from the regressing bug 1808813

:jfkthame, since you are the author of the regressor, bug 1808813, could you take a look? Also, could you set the severity field?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#needinfo_regression_author.py).

---

## Comment 2 by jfkthame@gmail.com
*2024-04-05T17:02:47Z*

Created attachment 9395313
Bug 1888566 - Move font loader cancellation for individual entries outside the scope of the font-family lock. r=#gfx-reviewers

---

## Comment 3 by jfkthame@gmail.com
*2024-04-05T17:05:32Z*

AFAICS the patch above ought to avoid this issue; I've pushed a try run at https://treeherder.mozilla.org/jobs?repo=try&revision=653ed5d093ecaf40e7252b3b6e3949d7ed5e2426 to check for breakage there.

---

## Comment 4 by pulsebot@bmo.tld
*2024-04-05T21:19:37Z*

Pushed by jkew@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/267c6901c82c
Move font loader cancellation for individual entries outside the scope of the font-family lock. r=gfx-reviewers,lsalzman

---

## Comment 5 by sstanca@mozilla.com
*2024-04-06T08:59:51Z*

https://hg.mozilla.org/mozilla-central/rev/267c6901c82c

---
