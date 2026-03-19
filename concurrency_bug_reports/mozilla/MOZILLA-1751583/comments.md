# Comments for MOZILLA-1751583

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-01-22T20:45:25Z*

**Filed by:** csabou [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=365093218&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/T91FK3YzSZ6Gj0XzyKCDpg/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-01-22T18:34:34.554Z] 18:34:34     INFO - TEST-OK | /encrypted-media/clearkey-mp4-requestmediakeysystemaccess.https.html | took 3120ms
[task 2022-01-22T18:34:34.555Z] 18:34:34     INFO - TEST-START | /encrypted-media/clearkey-mp4-reset-src-after-setmediakeys.https.html
[task 2022-01-22T18:34:34.565Z] 18:34:34     INFO - Closing window 1be73643-793e-4527-8574-821c230423d3
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 | ==================
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 | WARNING: ThreadSanitizer: data race (pid=4404)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |   Write of size 4 at 0x7b60003daec0 by thread T57:
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #0 mozilla::gmp::GMPParent::LoadProcess() /builds/worker/checkouts/gecko/dom/media/gmp/GMPParent.cpp:365:10 (libxul.so+0x4325986)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #1 EnsureProcessLoaded /builds/worker/checkouts/gecko/dom/media/gmp/GMPParent.cpp:607:17 (libxul.so+0x432ad51)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #2 mozilla::gmp::GMPParent::EnsureProcessLoaded(int*) /builds/worker/checkouts/gecko/dom/media/gmp/GMPParent.cpp:1088:8 (libxul.so+0x432ad51)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #3 mozilla::gmp::GMPServiceParent::RecvLaunchGMP(mozilla::gmp::NodeIdVariant const&, nsTString<char> const&, nsTArray<nsTString<char> >&&, nsTArray<int>&&, unsigned int*, int*, nsTString<char>*, mozilla::ipc::Endpoint<mozilla::gmp::PGMPContentParent>*, nsresult*, nsTString<char>*) /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:1787:13 (libxul.so+0x435c13b)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #4 mozilla::gmp::PGMPServiceParent::OnMessageReceived(IPC::Message const&, IPC::Message*&) /builds/worker/workspace/obj-build/ipc/ipdl/PGMPServiceParent.cpp:200:28 (libxul.so+0x1b4177e)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #5 mozilla::ipc::MessageChannel::DispatchSyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&, IPC::Message*&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2006:25 (libxul.so+0x191a00f)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #6 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1960:9 (libxul.so+0x1918916)
[task 2022-01-22T18:34:36.596Z] 18:34:36     INFO - PID 4404 |     #7 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1823:3 (libxul.so+0x19194e7)
[task 2022-01-22T18:34:36.598Z] 18:34:36     INFO - PID 4404 |     #8 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1851:14 (libxul.so+0x1919ae5)
[task 2022-01-22T18:34:36.599Z] 18:34:36     INFO - PID 4404 |     #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1189:16 (libxul.so+0xfa34e3)
[task 2022-01-22T18:34:36.599Z] 18:34:36     INFO - PID 4404 |     #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfa9f02)
[task 2022-01-22T18:34:36.600Z] 18:34:36     INFO - PID 4404 |     #11 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x191eeb8)
[task 2022-01-22T18:34:36.601Z] 18:34:36     INFO - PID 4404 |     #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.601Z] 18:34:36     INFO - PID 4404 |     #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.602Z] 18:34:36     INFO - PID 4404 |     #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.603Z] 18:34:36     INFO - PID 4404 |     #15 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0xf9f5c3)
[task 2022-01-22T18:34:36.603Z] 18:34:36     INFO - PID 4404 |     #16 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44fbd)
[task 2022-01-22T18:34:36.604Z] 18:34:36     INFO - PID 4404 |   Previous read of size 4 at 0x7b60003daec0 by main thread (mutexes: write M226441447623781600):
[task 2022-01-22T18:34:36.604Z] 18:34:36     INFO - PID 4404 |     #0 mozilla::gmp::GMPParent::State() const /builds/worker/checkouts/gecko/dom/media/gmp/GMPParent.cpp:542:44 (libxul.so+0x43271a9)
[task 2022-01-22T18:34:36.605Z] 18:34:36     INFO - PID 4404 |     #1 mozilla::gmp::GeckoMediaPluginServiceParent::SendFlushFOGData(nsTArray<RefPtr<mozilla::MozPromise<mozilla::ipc::ByteBuf, mozilla::ipc::ResponseRejectReason, true> > >&) /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:618:14 (libxul.so+0x4355854)
[task 2022-01-22T18:34:36.606Z] 18:34:36     INFO - PID 4404 |     #2 mozilla::glean::FlushAllChildData(std::function<void (nsTArray<mozilla::ipc::ByteBuf>&&)>&&) /builds/worker/checkouts/gecko/toolkit/components/glean/ipc/FOGIPC.cpp:132:11 (libxul.so+0x6f18285)
[task 2022-01-22T18:34:36.606Z] 18:34:36     INFO - PID 4404 |     #3 mozilla::glean::FlushAndUseFOGData() /builds/worker/checkouts/gecko/toolkit/components/glean/ipc/FOGIPC.cpp:217:3 (libxul.so+0x6f18fb0)
[task 2022-01-22T18:34:36.607Z] 18:34:36     INFO - PID 4404 |     #4 Observe /builds/worker/checkouts/gecko/toolkit/components/glean/xpcom/FOG.cpp:286:5 (libxul.so+0x6f229ae)
[task 2022-01-22T18:34:36.608Z] 18:34:36     INFO - PID 4404 |     #5 non-virtual thunk to mozilla::FOG::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/toolkit/components/glean/xpcom/FOG.cpp (libxul.so+0x6f229ae)
[task 2022-01-22T18:34:36.608Z] 18:34:36     INFO - PID 4404 |     #6 nsUserIdleService::IdleTimerCallback() /builds/worker/checkouts/gecko/widget/nsUserIdleService.cpp:767:47 (libxul.so+0x50e2449)
[task 2022-01-22T18:34:36.609Z] 18:34:36     INFO - PID 4404 |     #7 nsUserIdleService::StaticIdleTimerCallback(nsITimer*, void*) /builds/worker/checkouts/gecko/widget/nsUserIdleService.cpp:646:46 (libxul.so+0x50e1fb5)
[task 2022-01-22T18:34:36.609Z] 18:34:36     INFO - PID 4404 |     #8 operator() /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:36 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.610Z] 18:34:36     INFO - PID 4404 |     #9 matchN<mozilla::Variant<nsTimerImpl::UnknownCallback, nsCOMPtr<nsITimerCallback>, nsCOMPtr<nsIObserver>, nsTimerImpl::FuncCallback, nsTimerImpl::ClosureCallback> &, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:309:16 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.611Z] 18:34:36     INFO - PID 4404 |     #10 matchN<mozilla::Variant<nsTimerImpl::UnknownCallback, nsCOMPtr<nsITimerCallback>, nsCOMPtr<nsIObserver>, nsTimerImpl::FuncCallback, nsTimerImpl::ClosureCallback> &, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:655:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:318:14 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.612Z] 18:34:36     INFO - PID 4404 |     #11 matchN<mozilla::Variant<nsTimerImpl::UnknownCallback, nsCOMPtr<nsITimerCallback>, nsCOMPtr<nsIObserver>, nsTimerImpl::FuncCallback, nsTimerImpl::ClosureCallback> &, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:654:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:655:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:318:14 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.613Z] 18:34:36     INFO - PID 4404 |     #12 matchN<mozilla::Variant<nsTimerImpl::UnknownCallback, nsCOMPtr<nsITimerCallback>, nsCOMPtr<nsIObserver>, nsTimerImpl::FuncCallback, nsTimerImpl::ClosureCallback> &, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:653:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:654:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:655:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:318:14 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.615Z] 18:34:36     INFO - PID 4404 |     #13 matchN<mozilla::Variant<nsTimerImpl::UnknownCallback, nsCOMPtr<nsITimerCallback>, nsCOMPtr<nsIObserver>, nsTimerImpl::FuncCallback, nsTimerImpl::ClosureCallback> &, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:653:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:654:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:655:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:902:12 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.616Z] 18:34:36     INFO - PID 4404 |     #14 match<(lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:653:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:654:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:655:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:658:7), (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:659:7)> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:857:12 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.616Z] 18:34:36     INFO - PID 4404 |     #15 nsTimerImpl::Fire(int) /builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp:652:22 (libxul.so+0xfc8273)
[task 2022-01-22T18:34:36.617Z] 18:34:36     INFO - PID 4404 |     #16 nsTimerEvent::Run() /builds/worker/checkouts/gecko/xpcom/threads/TimerThread.cpp:265:11 (libxul.so+0xf9872f)
[task 2022-01-22T18:34:36.617Z] 18:34:36     INFO - PID 4404 |     #17 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:467:16 (libxul.so+0xfb5497)
[task 2022-01-22T18:34:36.618Z] 18:34:36     INFO - PID 4404 |     #18 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf908dd)
[task 2022-01-22T18:34:36.618Z] 18:34:36     INFO - PID 4404 |     #19 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf8efb6)
[task 2022-01-22T18:34:36.619Z] 18:34:36     INFO - PID 4404 |     #20 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf8f292)
[task 2022-01-22T18:34:36.620Z] 18:34:36     INFO - PID 4404 |     #21 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfb84a7)
[task 2022-01-22T18:34:36.621Z] 18:34:36     INFO - PID 4404 |     #22 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfb84a7)
[task 2022-01-22T18:34:36.621Z] 18:34:36     INFO - PID 4404 |     #23 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa32c3)
[task 2022-01-22T18:34:36.622Z] 18:34:36     INFO - PID 4404 |     #24 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfa9f02)
[task 2022-01-22T18:34:36.623Z] 18:34:36     INFO - PID 4404 |     #25 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x191e2ad)
[task 2022-01-22T18:34:36.623Z] 18:34:36     INFO - PID 4404 |     #26 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.624Z] 18:34:36     INFO - PID 4404 |     #27 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.625Z] 18:34:36     INFO - PID 4404 |     #28 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.625Z] 18:34:36     INFO - PID 4404 |     #29 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x50baed6)
[task 2022-01-22T18:34:36.626Z] 18:34:36     INFO - PID 4404 |     #30 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x7005a38)
[task 2022-01-22T18:34:36.627Z] 18:34:36     INFO - PID 4404 |     #31 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5354:22 (libxul.so+0x711e5db)
[task 2022-01-22T18:34:36.627Z] 18:34:36     INFO - PID 4404 |     #32 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5539:8 (libxul.so+0x711f449)
[task 2022-01-22T18:34:36.628Z] 18:34:36     INFO - PID 4404 |     #33 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5598:21 (libxul.so+0x711fa14)
[task 2022-01-22T18:34:36.629Z] 18:34:36     INFO - PID 4404 |     #34 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x712a362)
[task 2022-01-22T18:34:36.629Z] 18:34:36     INFO - PID 4404 |     #35 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf494)
[task 2022-01-22T18:34:36.630Z] 18:34:36     INFO - PID 4404 |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf494)
[task 2022-01-22T18:34:36.630Z] 18:34:36     INFO - PID 4404 |   Location is heap block of size 920 at 0x7b60003dac00 allocated by thread T57:
[task 2022-01-22T18:34:36.631Z] 18:34:36     INFO - PID 4404 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:655:5 (firefox+0x57b0d)
[task 2022-01-22T18:34:36.632Z] 18:34:36     INFO - PID 4404 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xd12eb)
[task 2022-01-22T18:34:36.632Z] 18:34:36     INFO - PID 4404 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x4357b2c)
[task 2022-01-22T18:34:36.633Z] 18:34:36     INFO - PID 4404 |     #3 CreateGMPParent /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:872:33 (libxul.so+0x4357b2c)
[task 2022-01-22T18:34:36.633Z] 18:34:36     INFO - PID 4404 |     #4 ClonePlugin /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:881:27 (libxul.so+0x4357b2c)
[task 2022-01-22T18:34:36.634Z] 18:34:36     INFO - PID 4404 |     #5 mozilla::gmp::GeckoMediaPluginServiceParent::SelectPluginForAPI(nsTSubstring<char> const&, nsTString<char> const&, nsTArray<nsTString<char> > const&) /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:847:31 (libxul.so+0x4357b2c)
[task 2022-01-22T18:34:36.635Z] 18:34:36     INFO - PID 4404 |     #6 mozilla::gmp::GMPServiceParent::RecvLaunchGMP(mozilla::gmp::NodeIdVariant const&, nsTString<char> const&, nsTArray<nsTString<char> >&&, nsTArray<int>&&, unsigned int*, int*, nsTString<char>*, mozilla::ipc::Endpoint<mozilla::gmp::PGMPContentParent>*, nsresult*, nsTString<char>*) /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:1777:17 (libxul.so+0x435c0f4)
[task 2022-01-22T18:34:36.636Z] 18:34:36     INFO - PID 4404 |     #7 mozilla::gmp::PGMPServiceParent::OnMessageReceived(IPC::Message const&, IPC::Message*&) /builds/worker/workspace/obj-build/ipc/ipdl/PGMPServiceParent.cpp:200:28 (libxul.so+0x1b4177e)
[task 2022-01-22T18:34:36.636Z] 18:34:36     INFO - PID 4404 |     #8 mozilla::ipc::MessageChannel::DispatchSyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&, IPC::Message*&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2006:25 (libxul.so+0x191a00f)
[task 2022-01-22T18:34:36.637Z] 18:34:36     INFO - PID 4404 |     #9 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1960:9 (libxul.so+0x1918916)
[task 2022-01-22T18:34:36.638Z] 18:34:36     INFO - PID 4404 |     #10 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1823:3 (libxul.so+0x19194e7)
[task 2022-01-22T18:34:36.638Z] 18:34:36     INFO - PID 4404 |     #11 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1851:14 (libxul.so+0x1919ae5)
[task 2022-01-22T18:34:36.639Z] 18:34:36     INFO - PID 4404 |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1189:16 (libxul.so+0xfa34e3)
[task 2022-01-22T18:34:36.640Z] 18:34:36     INFO - PID 4404 |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfa9f02)
[task 2022-01-22T18:34:36.640Z] 18:34:36     INFO - PID 4404 |     #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x191eeb8)
[task 2022-01-22T18:34:36.641Z] 18:34:36     INFO - PID 4404 |     #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.642Z] 18:34:36     INFO - PID 4404 |     #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.642Z] 18:34:36     INFO - PID 4404 |     #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.643Z] 18:34:36     INFO - PID 4404 |     #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0xf9f5c3)
[task 2022-01-22T18:34:36.644Z] 18:34:36     INFO - PID 4404 |     #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44fbd)
[task 2022-01-22T18:34:36.644Z] 18:34:36     INFO - PID 4404 |   Mutex M226441447623781600 is already destroyed.
[task 2022-01-22T18:34:36.645Z] 18:34:36     INFO - PID 4404 |   Thread T57 'GMPThread' (tid=4535, running) created by main thread at:
[task 2022-01-22T18:34:36.646Z] 18:34:36     INFO - PID 4404 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:977:3 (firefox+0x5919d)
[task 2022-01-22T18:34:36.646Z] 18:34:36     INFO - PID 4404 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c1a5)
[task 2022-01-22T18:34:36.647Z] 18:34:36     INFO - PID 4404 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30cf5)
[task 2022-01-22T18:34:36.648Z] 18:34:36     INFO - PID 4404 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:627:18 (libxul.so+0xfa0c25)
[task 2022-01-22T18:34:36.648Z] 18:34:36     INFO - PID 4404 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:581:12 (libxul.so+0xfa9078)
[task 2022-01-22T18:34:36.649Z] 18:34:36     INFO - PID 4404 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:163:57 (libxul.so+0xfb0e34)
[task 2022-01-22T18:34:36.650Z] 18:34:36     INFO - PID 4404 |     #6 NS_NewNamedThread<10UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0x434857f)
[task 2022-01-22T18:34:36.650Z] 18:34:36     INFO - PID 4404 |     #7 GetThreadLocked /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:394:19 (libxul.so+0x434857f)
[task 2022-01-22T18:34:36.651Z] 18:34:36     INFO - PID 4404 |     #8 mozilla::gmp::GeckoMediaPluginService::GetThread(nsIThread**) /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:379:10 (libxul.so+0x434857f)
[task 2022-01-22T18:34:36.652Z] 18:34:36     INFO - PID 4404 |     #9 Init /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:207:10 (libxul.so+0x434f339)
[task 2022-01-22T18:34:36.652Z] 18:34:36     INFO - PID 4404 |     #10 mozilla::gmp::GeckoMediaPluginServiceParent::InitStorage() /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:229:35 (libxul.so+0x434f339)
[task 2022-01-22T18:34:36.653Z] 18:34:36     INFO - PID 4404 |     #11 mozilla::gmp::GeckoMediaPluginServiceParent::Init() /builds/worker/checkouts/gecko/dom/media/gmp/GMPServiceParent.cpp:125:17 (libxul.so+0x434ec62)
[task 2022-01-22T18:34:36.654Z] 18:34:36     INFO - PID 4404 |     #12 mozilla::gmp::GMPServiceCreateHelper::GetOrCreateOnMainThread() /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:89:18 (libxul.so+0x4369fff)
[task 2022-01-22T18:34:36.654Z] 18:34:36     INFO - PID 4404 |     #13 mozilla::gmp::GMPServiceCreateHelper::GetOrCreate() /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:63:17 (libxul.so+0x434681c)
[task 2022-01-22T18:34:36.655Z] 18:34:36     INFO - PID 4404 |     #14 mozilla::gmp::GeckoMediaPluginService::GetGeckoMediaPluginService() /builds/worker/checkouts/gecko/dom/media/gmp/GMPService.cpp:120:10 (libxul.so+0x43467ef)
[task 2022-01-22T18:34:36.656Z] 18:34:36     INFO - PID 4404 |     #15 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11566:60 (libxul.so+0xf66951)
[task 2022-01-22T18:34:36.657Z] 18:34:36     INFO - PID 4404 |     #16 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12169:10 (libxul.so+0xf60983)
[task 2022-01-22T18:34:36.658Z] 18:34:36     INFO - PID 4404 |     #17 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:181:46 (libxul.so+0xf77bf6)
[task 2022-01-22T18:34:36.659Z] 18:34:36     INFO - PID 4404 |     #18 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::MonitorAutoLock>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1288:17 (libxul.so+0xf77bf6)
[task 2022-01-22T18:34:36.659Z] 18:34:36     INFO - PID 4404 |     #19 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1477:10 (libxul.so+0xf788ff)
[task 2022-01-22T18:34:36.660Z] 18:34:36     INFO - PID 4404 |     #20 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xf7b2ed)
[task 2022-01-22T18:34:36.661Z] 18:34:36     INFO - PID 4404 |     #21 xpc::CIGSHelper(JSContext*, unsigned int, JS::Value*, bool) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:586:10 (libxul.so+0x1f87701)
[task 2022-01-22T18:34:36.661Z] 18:34:36     INFO - PID 4404 |     #22 xpc::CID_GetService(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:611:10 (libxul.so+0x1f873a7)
[task 2022-01-22T18:34:36.662Z] 18:34:36     INFO - PID 4404 |     #23 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.663Z] 18:34:36     INFO - PID 4404 |     #24 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.663Z] 18:34:36     INFO - PID 4404 |     #25 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.664Z] 18:34:36     INFO - PID 4404 |     #26 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:10 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.665Z] 18:34:36     INFO - PID 4404 |     #27 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3309:16 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.665Z] 18:34:36     INFO - PID 4404 |     #28 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x7247846)
[task 2022-01-22T18:34:36.666Z] 18:34:36     INFO - PID 4404 |     #29 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.667Z] 18:34:36     INFO - PID 4404 |     #30 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.667Z] 18:34:36     INFO - PID 4404 |     #31 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.668Z] 18:34:36     INFO - PID 4404 |     #32 js::fun_call(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:962:10 (libxul.so+0x7428f66)
[task 2022-01-22T18:34:36.669Z] 18:34:36     INFO - PID 4404 |     #33 js::fun_apply(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:982:12 (libxul.so+0x74293b0)
[task 2022-01-22T18:34:36.669Z] 18:34:36     INFO - PID 4404 |     #34 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.670Z] 18:34:36     INFO - PID 4404 |     #35 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.671Z] 18:34:36     INFO - PID 4404 |     #36 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.671Z] 18:34:36     INFO - PID 4404 |     #37 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:10 (libxul.so+0x725f163)
[task 2022-01-22T18:34:36.672Z] 18:34:36     INFO - PID 4404 |     #38 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICFallbackStub*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:1595:10 (libxul.so+0x7a0c321)
[task 2022-01-22T18:34:36.673Z] 18:34:36     INFO - PID 4404 |     #39 <null> <null> (0x7fc24ee81e18)
[task 2022-01-22T18:34:36.673Z] 18:34:36     INFO - PID 4404 |     #40 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:384:32 (libxul.so+0x7247755)
[task 2022-01-22T18:34:36.674Z] 18:34:36     INFO - PID 4404 |     #41 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.674Z] 18:34:36     INFO - PID 4404 |     #42 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.675Z] 18:34:36     INFO - PID 4404 |     #43 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x7260355)
[task 2022-01-22T18:34:36.675Z] 18:34:36     INFO - PID 4404 |     #44 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:715:10 (libxul.so+0x7260355)
[task 2022-01-22T18:34:36.676Z] 18:34:36     INFO - PID 4404 |     #45 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1970:12 (libxul.so+0x74f0166)
[task 2022-01-22T18:34:36.676Z] 18:34:36     INFO - PID 4404 |     #46 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1998:12 (libxul.so+0x74f0166)
[task 2022-01-22T18:34:36.677Z] 18:34:36     INFO - PID 4404 |     #47 js::NativeGetExistingProperty(JSContext*, JS::Handle<JSObject*>, JS::Handle<js::NativeObject*>, JS::Handle<JS::PropertyKey>, js::PropertyInfoBase<unsigned int>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2006:10 (libxul.so+0x74f0166)
[task 2022-01-22T18:34:36.678Z] 18:34:36     INFO - PID 4404 |     #48 bool js::FetchName<(js::GetNameMode)0>(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSObject*>, JS::Handle<js::PropertyName*>, js::PropertyResult const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:139:12 (libxul.so+0x7247012)
[task 2022-01-22T18:34:36.678Z] 18:34:36     INFO - PID 4404 |     #49 bool js::GetEnvironmentName<(js::GetNameMode)0>(JSContext*, JS::Handle<JSObject*>, JS::Handle<js::PropertyName*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:190:10 (libxul.so+0x7270777)
[task 2022-01-22T18:34:36.679Z] 18:34:36     INFO - PID 4404 |     #50 GetNameOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:218:10 (libxul.so+0x72552fa)
[task 2022-01-22T18:34:36.679Z] 18:34:36     INFO - PID 4404 |     #51 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3443:12 (libxul.so+0x72552fa)
[task 2022-01-22T18:34:36.680Z] 18:34:36     INFO - PID 4404 |     #52 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x7247846)
[task 2022-01-22T18:34:36.681Z] 18:34:36     INFO - PID 4404 |     #53 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.681Z] 18:34:36     INFO - PID 4404 |     #54 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.682Z] 18:34:36     INFO - PID 4404 |     #55 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.682Z] 18:34:36     INFO - PID 4404 |     #56 js::fun_apply(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:1014:10 (libxul.so+0x742952f)
[task 2022-01-22T18:34:36.683Z] 18:34:36     INFO - PID 4404 |     #57 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.683Z] 18:34:36     INFO - PID 4404 |     #58 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.684Z] 18:34:36     INFO - PID 4404 |     #59 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.684Z] 18:34:36     INFO - PID 4404 |     #60 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:10 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.685Z] 18:34:36     INFO - PID 4404 |     #61 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3309:16 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.685Z] 18:34:36     INFO - PID 4404 |     #62 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x7247846)
[task 2022-01-22T18:34:36.686Z] 18:34:36     INFO - PID 4404 |     #63 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.687Z] 18:34:36     INFO - PID 4404 |     #64 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.687Z] 18:34:36     INFO - PID 4404 |     #65 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.688Z] 18:34:36     INFO - PID 4404 |     #66 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x7391661)
[task 2022-01-22T18:34:36.688Z] 18:34:36     INFO - PID 4404 |     #67 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:973:17 (libxul.so+0x1f9eeea)
[task 2022-01-22T18:34:36.689Z] 18:34:36     INFO - PID 4404 |     #68 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0xfd1e03)
[task 2022-01-22T18:34:36.690Z] 18:34:36     INFO - PID 4404 |     #69 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0xfd1142)
[task 2022-01-22T18:34:36.690Z] 18:34:36     INFO - PID 4404 |     #70 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:292:19 (libxul.so+0xf01d46)
[task 2022-01-22T18:34:36.691Z] 18:34:36     INFO - PID 4404 |     #71 mozilla::dom::ContentParent::LaunchSubprocessResolve(bool, mozilla::hal::ProcessPriority) /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:2603:10 (libxul.so+0x4c1ae43)
[task 2022-01-22T18:34:36.691Z] 18:34:36     INFO - PID 4404 |     #72 mozilla::dom::ContentParent::WaitForLaunchSync(mozilla::hal::ProcessPriority) /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:1184:7 (libxul.so+0x4c1a74f)
[task 2022-01-22T18:34:36.692Z] 18:34:36     INFO - PID 4404 |     #73 GetNewOrUsedBrowserProcess /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:1126:41 (libxul.so+0x4c1bc2a)
[task 2022-01-22T18:34:36.692Z] 18:34:36     INFO - PID 4404 |     #74 mozilla::dom::ContentParent::CreateBrowser(mozilla::dom::TabContext const&, mozilla::dom::Element*, nsTSubstring<char> const&, mozilla::dom::BrowsingContext*, mozilla::dom::ContentParent*) /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:1490:27 (libxul.so+0x4c1bc2a)
[task 2022-01-22T18:34:36.693Z] 18:34:36     INFO - PID 4404 |     #75 nsFrameLoader::TryRemoteBrowserInternal() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2734:9 (libxul.so+0x2aa7773)
[task 2022-01-22T18:34:36.693Z] 18:34:36     INFO - PID 4404 |     #76 TryRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2798:7 (libxul.so+0x2a9e27e)
[task 2022-01-22T18:34:36.694Z] 18:34:36     INFO - PID 4404 |     #77 EnsureRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2560:28 (libxul.so+0x2a9e27e)
[task 2022-01-22T18:34:36.694Z] 18:34:36     INFO - PID 4404 |     #78 nsFrameLoader::ShowRemoteFrame(mozilla::gfx::IntSizeTyped<mozilla::ScreenPixel> const&, nsSubDocumentFrame*) /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:1104:8 (libxul.so+0x2a9e27e)
[task 2022-01-22T18:34:36.699Z] 18:34:36     INFO - PID 4404 |     #79 nsFrameLoader::Show(nsSubDocumentFrame*) /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:981:12 (libxul.so+0x2a9f806)
[task 2022-01-22T18:34:36.699Z] 18:34:36     INFO - PID 4404 |     #80 nsSubDocumentFrame::ShowViewer() /builds/worker/checkouts/gecko/layout/generic/nsSubDocumentFrame.cpp:195:38 (libxul.so+0x564b95b)
[task 2022-01-22T18:34:36.700Z] 18:34:36     INFO - PID 4404 |     #81 AsyncFrameInit::Run() /builds/worker/checkouts/gecko/layout/generic/nsSubDocumentFrame.cpp:95:60 (libxul.so+0x567d302)
[task 2022-01-22T18:34:36.700Z] 18:34:36     INFO - PID 4404 |     #82 nsContentUtils::RemoveScriptBlocker() /builds/worker/checkouts/gecko/dom/base/nsContentUtils.cpp:5705:17 (libxul.so+0x27d1bc3)
[task 2022-01-22T18:34:36.700Z] 18:34:36     INFO - PID 4404 |     #83 ~nsAutoScriptBlocker /builds/worker/checkouts/gecko/dom/base/nsContentUtils.h:3522:28 (libxul.so+0x5403e33)
[task 2022-01-22T18:34:36.701Z] 18:34:36     INFO - PID 4404 |     #84 mozilla::PresShell::DoFlushPendingNotifications(mozilla::ChangesToFlush) /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:4259:5 (libxul.so+0x5403e33)
[task 2022-01-22T18:34:36.701Z] 18:34:36     INFO - PID 4404 |     #85 FlushPendingNotifications /builds/worker/workspace/obj-build/dist/include/mozilla/PresShell.h:1448:5 (libxul.so+0x2945679)
[task 2022-01-22T18:34:36.702Z] 18:34:36     INFO - PID 4404 |     #86 mozilla::dom::Document::FlushPendingNotifications(mozilla::ChangesToFlush) /builds/worker/checkouts/gecko/dom/base/Document.cpp:10746:16 (libxul.so+0x2945679)
[task 2022-01-22T18:34:36.702Z] 18:34:36     INFO - PID 4404 |     #87 mozilla::dom::Document::FlushPendingNotifications(mozilla::FlushType) /builds/worker/checkouts/gecko/dom/base/Document.cpp:10667:3 (libxul.so+0x292b26c)
[task 2022-01-22T18:34:36.703Z] 18:34:36     INFO - PID 4404 |     #88 nsFrameLoader::TryRemoteBrowserInternal() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2594:10 (libxul.so+0x2aa709e)
[task 2022-01-22T18:34:36.703Z] 18:34:36     INFO - PID 4404 |     #89 TryRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2798:7 (libxul.so+0x2a9dc7c)
[task 2022-01-22T18:34:36.703Z] 18:34:36     INFO - PID 4404 |     #90 EnsureRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2560:28 (libxul.so+0x2a9dc7c)
[task 2022-01-22T18:34:36.703Z] 18:34:36     INFO - PID 4404 |     #91 nsFrameLoader::ReallyStartLoadingInternal() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:732:10 (libxul.so+0x2a9dc7c)
[task 2022-01-22T18:34:36.704Z] 18:34:36     INFO - PID 4404 |     #92 nsFrameLoader::ReallyStartLoading() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:653:17 (libxul.so+0x2a9d56a)
[task 2022-01-22T18:34:36.704Z] 18:34:36     INFO - PID 4404 |     #93 mozilla::dom::Document::MaybeInitializeFinalizeFrameLoaders() /builds/worker/checkouts/gecko/dom/base/Document.cpp:9240:13 (libxul.so+0x293e697)
[task 2022-01-22T18:34:36.705Z] 18:34:36     INFO - PID 4404 |     #94 applyImpl<mozilla::dom::Document, void (mozilla::dom::Document::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1147:12 (libxul.so+0x29a81a6)
[task 2022-01-22T18:34:36.705Z] 18:34:36     INFO - PID 4404 |     #95 apply<mozilla::dom::Document, void (mozilla::dom::Document::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1153:12 (libxul.so+0x29a81a6)
[task 2022-01-22T18:34:36.706Z] 18:34:36     INFO - PID 4404 |     #96 mozilla::detail::RunnableMethodImpl<mozilla::dom::Document*, void (mozilla::dom::Document::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1200:13 (libxul.so+0x29a81a6)
[task 2022-01-22T18:34:36.707Z] 18:34:36     INFO - PID 4404 |     #97 nsContentUtils::RemoveScriptBlocker() /builds/worker/checkouts/gecko/dom/base/nsContentUtils.cpp:5705:17 (libxul.so+0x27d1bc3)
[task 2022-01-22T18:34:36.707Z] 18:34:36     INFO - PID 4404 |     #98 mozilla::dom::Document::EndUpdate() /builds/worker/checkouts/gecko/dom/base/Document.cpp:7806:3 (libxul.so+0x293783b)
[task 2022-01-22T18:34:36.708Z] 18:34:36     INFO - PID 4404 |     #99 ~mozAutoDocUpdate /builds/worker/checkouts/gecko/dom/base/mozAutoDocUpdate.h:34:18 (libxul.so+0x2acb346)
[task 2022-01-22T18:34:36.708Z] 18:34:36     INFO - PID 4404 |     #100 nsINode::ReplaceOrInsertBefore(bool, nsINode*, nsINode*, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/base/nsINode.cpp:2791:1 (libxul.so+0x2acb346)
[task 2022-01-22T18:34:36.709Z] 18:34:36     INFO - PID 4404 |     #101 InsertBefore /builds/worker/checkouts/gecko/dom/base/nsINode.h:2042:12 (libxul.so+0x2e80027)
[task 2022-01-22T18:34:36.709Z] 18:34:36     INFO - PID 4404 |     #102 AppendChild /builds/worker/checkouts/gecko/dom/base/nsINode.h:2049:12 (libxul.so+0x2e80027)
[task 2022-01-22T18:34:36.710Z] 18:34:36     INFO - PID 4404 |     #103 mozilla::dom::Node_Binding::appendChild(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/NodeBinding.cpp:996:60 (libxul.so+0x2e80027)
[task 2022-01-22T18:34:36.710Z] 18:34:36     INFO - PID 4404 |     #104 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3306:13 (libxul.so+0x3995dae)
[task 2022-01-22T18:34:36.711Z] 18:34:36     INFO - PID 4404 |     #105 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.711Z] 18:34:36     INFO - PID 4404 |     #106 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.712Z] 18:34:36     INFO - PID 4404 |     #107 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.713Z] 18:34:36     INFO - PID 4404 |     #108 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:10 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.713Z] 18:34:36     INFO - PID 4404 |     #109 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3309:16 (libxul.so+0x7254143)
[task 2022-01-22T18:34:36.714Z] 18:34:36     INFO - PID 4404 |     #110 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x7247846)
[task 2022-01-22T18:34:36.714Z] 18:34:36     INFO - PID 4404 |     #111 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.715Z] 18:34:36     INFO - PID 4404 |     #112 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.716Z] 18:34:36     INFO - PID 4404 |     #113 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.716Z] 18:34:36     INFO - PID 4404 |     #114 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1539:10 (libxul.so+0x75464a5)
[task 2022-01-22T18:34:36.717Z] 18:34:36     INFO - PID 4404 |     #115 js::jit::InterpretResume(JSContext*, JS::Handle<JSObject*>, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/VMFunctions.cpp:1093:10 (libxul.so+0x7a87a3e)
[task 2022-01-22T18:34:36.720Z] 18:34:36     INFO - PID 4404 |     #116 <null> <null> (0x7fc24ee829d0)
[task 2022-01-22T18:34:36.721Z] 18:34:36     INFO - PID 4404 |     #117 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:384:32 (libxul.so+0x7247755)
[task 2022-01-22T18:34:36.722Z] 18:34:36     INFO - PID 4404 |     #118 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x725e3d9)
[task 2022-01-22T18:34:36.723Z] 18:34:36     INFO - PID 4404 |     #119 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.723Z] 18:34:36     INFO - PID 4404 |     #120 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.743Z] 18:34:36     INFO - PID 4404 |     #121 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1539:10 (libxul.so+0x75464a5)
[task 2022-01-22T18:34:36.744Z] 18:34:36     INFO - PID 4404 |     #122 AsyncFunctionResume(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, ResumeKind, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:152:8 (libxul.so+0x737601a)
[task 2022-01-22T18:34:36.744Z] 18:34:36     INFO - PID 4404 |     #123 js::AsyncFunctionAwaitedFulfilled(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:193:10 (libxul.so+0x7375d97)
[task 2022-01-22T18:34:36.745Z] 18:34:36     INFO - PID 4404 |     #124 AsyncFunctionPromiseReactionJob /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:1949:12 (libxul.so+0x746a611)
[task 2022-01-22T18:34:36.745Z] 18:34:36     INFO - PID 4404 |     #125 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2012:12 (libxul.so+0x746a611)
[task 2022-01-22T18:34:36.746Z] 18:34:36     INFO - PID 4404 |     #126 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.747Z] 18:34:36     INFO - PID 4404 |     #127 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x725e252)
[task 2022-01-22T18:34:36.747Z] 18:34:36     INFO - PID 4404 |     #128 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x725f28e)
[task 2022-01-22T18:34:36.747Z] 18:34:36     INFO - PID 4404 |     #129 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x725f36a)
[task 2022-01-22T18:34:36.748Z] 18:34:36     INFO - PID 4404 |     #130 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x7392148)
[task 2022-01-22T18:34:36.748Z] 18:34:36     INFO - PID 4404 |     #131 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:35:8 (libxul.so+0x2f36dce)
[task 2022-01-22T18:34:36.748Z] 18:34:36     INFO - PID 4404 |     #132 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:89:12 (libxul.so+0xea103e)
[task 2022-01-22T18:34:36.749Z] 18:34:36     INFO - PID 4404 |     #133 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:102:12 (libxul.so+0xea103e)
[task 2022-01-22T18:34:36.750Z] 18:34:36     INFO - PID 4404 |     #134 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0xea103e)
[task 2022-01-22T18:34:36.750Z] 18:34:36     INFO - PID 4404 |     #135 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:674:17 (libxul.so+0xe8e914)
[task 2022-01-22T18:34:36.750Z] 18:34:36     INFO - PID 4404 |     #136 LeaveMicroTask /builds/worker/workspace/obj-build/dist/include/mozilla/CycleCollectedJSContext.h:243:7 (libxul.so+0x3e32eba)
[task 2022-01-22T18:34:36.750Z] 18:34:36     INFO - PID 4404 |     #137 ~nsAutoMicroTask /builds/worker/workspace/obj-build/dist/include/mozilla/CycleCollectedJSContext.h:395:13 (libxul.so+0x3e32eba)
[task 2022-01-22T18:34:36.751Z] 18:34:36     INFO - PID 4404 |     #138 mozilla::EventListenerManager::HandleEventSubType(mozilla::EventListenerManager::Listener*, mozilla::dom::Event*, mozilla::dom::EventTarget*) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1316:3 (libxul.so+0x3e32eba)
[task 2022-01-22T18:34:36.752Z] 18:34:36     INFO - PID 4404 |     #139 mozilla::EventListenerManager::HandleEventInternal(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1505:17 (libxul.so+0x3e3395b)
[task 2022-01-22T18:34:36.753Z] 18:34:36     INFO - PID 4404 |     #140 HandleEvent /builds/worker/checkouts/gecko/dom/events/EventListenerManager.h:395:5 (libxul.so+0x3e299ce)
[task 2022-01-22T18:34:36.756Z] 18:34:36     INFO - PID 4404 |     #141 mozilla::EventTargetChainItem::HandleEvent(mozilla::EventChainPostVisitor&, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:348:17 (libxul.so+0x3e299ce)
[task 2022-01-22T18:34:36.757Z] 18:34:36     INFO - PID 4404 |     #142 mozilla::EventTargetChainItem::HandleEventTargetChain(nsTArray<mozilla::EventTargetChainItem>&, mozilla::EventChainPostVisitor&, mozilla::EventDispatchingCallback*, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:550:16 (libxul.so+0x3e28d59)
[task 2022-01-22T18:34:36.759Z] 18:34:36     INFO - PID 4404 |     #143 mozilla::EventDispatcher::Dispatch(nsISupports*, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsEventStatus*, mozilla::EventDispatchingCallback*, nsTArray<mozilla::dom::EventTarget*>*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:1085:11 (libxul.so+0x3e2bb15)
[task 2022-01-22T18:34:36.768Z] 18:34:36     INFO - PID 4404 |     #144 nsDocumentViewer::LoadComplete(nsresult) /builds/worker/checkouts/gecko/layout/base/nsDocumentViewer.cpp:1086:7 (libxul.so+0x5474367)
[task 2022-01-22T18:34:36.769Z] 18:34:36     INFO - PID 4404 |     #145 nsDocShell::EndPageLoad(nsIWebProgress*, nsIChannel*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:6278:20 (libxul.so+0x6b88c08)
[task 2022-01-22T18:34:36.770Z] 18:34:36     INFO - PID 4404 |     #146 nsDocShell::OnStateChange(nsIWebProgress*, nsIRequest*, unsigned int, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:5667:7 (libxul.so+0x6b884fa)
[task 2022-01-22T18:34:36.770Z] 18:34:36     INFO - PID 4404 |     #147 non-virtual thunk to nsDocShell::OnStateChange(nsIWebProgress*, nsIRequest*, unsigned int, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp (libxul.so+0x6b894bb)
[task 2022-01-22T18:34:36.771Z] 18:34:36     INFO - PID 4404 |     #148 nsDocLoader::DoFireOnStateChange(nsIWebProgress*, nsIRequest*, int&, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:1377:3 (libxul.so+0x209185e)
[task 2022-01-22T18:34:36.771Z] 18:34:36     INFO - PID 4404 |     #149 nsDocLoader::doStopDocumentLoad(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:975:14 (libxul.so+0x2091197)
[task 2022-01-22T18:34:36.772Z] 18:34:36     INFO - PID 4404 |     #150 nsDocLoader::DocLoaderIsEmpty(bool, mozilla::Maybe<nsresult> const&) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:794:9 (libxul.so+0x208f621)
[task 2022-01-22T18:34:36.772Z] 18:34:36     INFO - PID 4404 |     #151 nsDocLoader::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:677:5 (libxul.so+0x2090864)
[task 2022-01-22T18:34:36.773Z] 18:34:36     INFO - PID 4404 |     #152 nsDocShell::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:13540:23 (libxul.so+0x6ba3afc)
[task 2022-01-22T18:34:36.773Z] 18:34:36     INFO - PID 4404 |     #153 non-virtual thunk to nsDocShell::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp (libxul.so+0x6ba3cf8)
[task 2022-01-22T18:34:36.774Z] 18:34:36     INFO - PID 4404 |     #154 mozilla::net::nsLoadGroup::NotifyRemovalObservers(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsLoadGroup.cpp:614:22 (libxul.so+0x115376c)
[task 2022-01-22T18:34:36.775Z] 18:34:36     INFO - PID 4404 |     #155 mozilla::net::nsLoadGroup::RemoveRequest(nsIRequest*, nsISupports*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsLoadGroup.cpp:518:10 (libxul.so+0x1154ba2)
[task 2022-01-22T18:34:36.775Z] 18:34:36     INFO - PID 4404 |     #156 nsJARChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/modules/libjar/nsJARChannel.cpp:1234:31 (libxul.so+0x1fce760)
[task 2022-01-22T18:34:36.776Z] 18:34:36     INFO - PID 4404 |     #157 non-virtual thunk to nsJARChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/modules/libjar/nsJARChannel.cpp (libxul.so+0x1fd1422)
[task 2022-01-22T18:34:36.779Z] 18:34:36     INFO - PID 4404 |     #158 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:636:16 (libxul.so+0x11515a7)
[task 2022-01-22T18:34:36.780Z] 18:34:36     INFO - PID 4404 |     #159 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:381:21 (libxul.so+0x11505f2)
[task 2022-01-22T18:34:36.781Z] 18:34:36     INFO - PID 4404 |     #160 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x1151869)
[task 2022-01-22T18:34:36.782Z] 18:34:36     INFO - PID 4404 |     #161 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xf5a81c)
[task 2022-01-22T18:34:36.783Z] 18:34:36     INFO - PID 4404 |     #162 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:467:16 (libxul.so+0xfb5497)
[task 2022-01-22T18:34:36.783Z] 18:34:36     INFO - PID 4404 |     #163 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf908dd)
[task 2022-01-22T18:34:36.785Z] 18:34:36     INFO - PID 4404 |     #164 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf8efb6)
[task 2022-01-22T18:34:36.785Z] 18:34:36     INFO - PID 4404 |     #165 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf8f292)
[task 2022-01-22T18:34:36.786Z] 18:34:36     INFO - PID 4404 |     #166 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfb84a7)
[task 2022-01-22T18:34:36.786Z] 18:34:36     INFO - PID 4404 |     #167 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfb84a7)
[task 2022-01-22T18:34:36.787Z] 18:34:36     INFO - PID 4404 |     #168 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa32c3)
[task 2022-01-22T18:34:36.787Z] 18:34:36     INFO - PID 4404 |     #169 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfa9f02)
[task 2022-01-22T18:34:36.788Z] 18:34:36     INFO - PID 4404 |     #170 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x191e2ad)
[task 2022-01-22T18:34:36.789Z] 18:34:36     INFO - PID 4404 |     #171 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.789Z] 18:34:36     INFO - PID 4404 |     #172 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.790Z] 18:34:36     INFO - PID 4404 |     #173 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x189a3ec)
[task 2022-01-22T18:34:36.791Z] 18:34:36     INFO - PID 4404 |     #174 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x50baed6)
[task 2022-01-22T18:34:36.792Z] 18:34:36     INFO - PID 4404 |     #175 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x7005a38)
[task 2022-01-22T18:34:36.792Z] 18:34:36     INFO - PID 4404 |     #176 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5354:22 (libxul.so+0x711e5db)
[task 2022-01-22T18:34:36.793Z] 18:34:36     INFO - PID 4404 |     #177 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5539:8 (libxul.so+0x711f449)
[task 2022-01-22T18:34:36.793Z] 18:34:36     INFO - PID 4404 |     #178 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5598:21 (libxul.so+0x711fa14)
[task 2022-01-22T18:34:36.794Z] 18:34:36     INFO - PID 4404 |     #179 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x712a362)
[task 2022-01-22T18:34:36.794Z] 18:34:36     INFO - PID 4404 |     #180 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf494)
[task 2022-01-22T18:34:36.795Z] 18:34:36     INFO - PID 4404 |     #181 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf494)
[task 2022-01-22T18:34:36.795Z] 18:34:36     INFO - PID 4404 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/media/gmp/GMPParent.cpp:365:10 in mozilla::gmp::GMPParent::LoadProcess()
[task 2022-01-22T18:34:36.796Z] 18:34:36     INFO - PID 4404 | ==================
[task 2022-01-22T18:34:36.796Z] 18:34:36     INFO - IOError on command, setting status to CRASH
[task 2022-01-22T18:34:36.798Z] 18:34:36     INFO - TEST-UNEXPECTED-CRASH | /encrypted-media/clearkey-mp4-reset-src-after-setmediakeys.https.html | expected OK
[task 2022-01-22T18:34:36.798Z] 18:34:36     INFO - TEST-INFO took 2184ms
[task 2022-01-22T18:34:36.799Z] 18:34:36     INFO - PID 4404 | Exiting due to channel error.
[task 2022-01-22T18:34:36.799Z] 18:34:36     INFO - PID 4404 | Exiting due to channel error.
[task 2022-01-22T18:34:36.800Z] 18:34:36     INFO - PID 4404 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=135.723) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=133.517) Exiting due to channel error.
[task 2022-01-22T18:34:36.801Z] 18:34:36     INFO - PID 4404 | ###!!! [Child][PGMPServiceChild] Error: SendAndWait(msgname=PGMPService::Msg_LaunchGMP) Channel error: cannot send/recv
[task 2022-01-22T18:34:36.801Z] 18:34:36     INFO - PID 4404 | Exiting due to channel error.
[task 2022-01-22T18:34:36.802Z] 18:34:36     INFO - PID 4404 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=141.541) Exiting due to channel error.
[task 2022-01-22T18:34:36.802Z] 18:34:36     INFO - PID 4404 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=156.211) Exiting due to channel error.
[task 2022-01-22T18:34:37.778Z] 18:34:37     INFO - Browser exited with return code -6
[task 2022-01-22T18:34:37.780Z] 18:34:37     INFO - Closing logging queue
[task 2022-01-22T18:34:37.781Z] 18:34:37     INFO - queue closed
[task 2022-01-22T18:34:37.795Z] 18:34:37     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2022-01-22T18:34:37.796Z] 18:34:37     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox --marionette about:blank -profile /tmp/tmpp6pdw2hv
[task 2022-01-22T18:34:37.802Z] 18:34:37     INFO - PID 4755 | 1642876343804	Marionette	INFO	Marionette enabled
[task 2022-01-22T18:34:37.803Z] 18:34:37     INFO - PID 4755 | console.warn: SearchSettings: "get: No settings file exists, new profile?" (new NotFoundError("Could not open the file at /tmp/tmp4olh7usl/search.json.mozlz4", (void 0)))
[task 2022-01-22T18:34:37.803Z] 18:34:37     INFO - PID 4755 | 1642876375230	Marionette	INFO	Listening on port 51856
[task 2022-01-22T18:34:37.804Z] 18:34:37     INFO - Starting runner
[task 2022-01-22T18:34:40.106Z] 18:34:40     INFO - TEST-START | /encrypted-media/clearkey-mp4-setmediakeys-again-after-playback.https.html
```

---

## Comment 1 by continuation@gmail.com
*2022-01-24T17:02:44Z*

*** Bug 1751595 has been marked as a duplicate of this bug. ***

---

## Comment 2 by continuation@gmail.com
*2022-01-24T17:04:50Z*

This looks like a race on GMPParent::mState.

---

## Comment 3 by continuation@gmail.com
*2022-01-24T17:06:41Z*

The main thread write is in GeckoMediaPluginServiceParent::SendFlushFOGData(), which was added in bug 1745511.

---

## Comment 4 by continuation@gmail.com
*2022-01-24T17:07:45Z*

The TSan report is in a bugzilla attachment in bug 1751595, if that's easier to read.

---

## Comment 5 by continuation@gmail.com
*2022-01-24T17:15:41Z*

This is a race between some kind of GMP process startup work and telemetry that is run off of an idle timer, so it seems like it would be difficult to exploit.

---

## Comment 6 by florian@mozilla.com
*2022-02-11T09:18:08Z*

The reason why I added the [`gmp->State() != GMPState::GMPStateLoaded`](https://searchfox.org/mozilla-central/rev/81c52abeec336685330af5956c37b4bcf8926476/dom/media/gmp/GMPServiceParent.cpp#616-621) check is that the `mPlugins` array seemed to keep forever objects related to already dead plugin processes, I wonder if there's a leak there.

---

## Comment 7 by brycebugemail@gmail.com
*2022-05-18T03:04:00Z*

I haven't had time to get to this, blocking media-triage so an owner can be found.

---

## Comment 8 by aosmond@mozilla.com
*2023-04-06T19:10:27Z*

Should be easy enough to fix. Slap the enum in an Atomic, call it a day. We don't appear to anything that would be impacted by a race on the state, it is all best effort.

---

## Comment 9 by aosmond@mozilla.com
*2023-04-06T19:28:03Z*

Created attachment 9327437
Bug 1751583.

---

## Comment 10 by release-mgmt-account-bot@mozilla.tld
*2023-04-26T12:06:59Z*

There's a r+ patch which didn't land and no activity in this bug for 2 weeks.
:aosmond, could you have a look please?
If you still have some work to do, you can add an action "Plan Changes" in Phabricator.
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#not_landed.py).

---

## Comment 11 by aosmond@mozilla.com
*2023-04-26T12:20:35Z*

Comment on attachment 9327437
Bug 1751583.

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: I don't think it is exploitable but if it was, then they would know it was about the variable we made atomic.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: All
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: I expect it to uplift cleanly.
* **How likely is this patch to cause regressions; how much testing does it need?**: Unlikely. Just reworks things to make an enum into an atomic.
* **Is Android affected?**: Yes

---

## Comment 12 by ryanvm@gmail.com
*2023-04-26T17:44:48Z*

sec-moderate bugs don't technically need sec-approval, but given where we are in the cycle I'd prefer we not uplift this to 113 with only one beta left before RC.

---

## Comment 13 by ryanvm@gmail.com
*2023-05-17T19:52:42Z*

Is this ready to land?

---

## Comment 14 by aosmond@mozilla.com
*2023-05-17T22:03:25Z*

Landing failed before and I forgot about it. I rebased the patch and queued it for landing again.

---

## Comment 15 by aryx.bugmail@gmx-topmail.de
*2023-05-18T08:24:56Z*

Landed: https://hg.mozilla.org/integration/autoland/rev/e488da53aecb1326f627638731797a8e4aad388f

Backed out for causing bustage in GMPParent.cpp for linux base toolchains task:
https://hg.mozilla.org/integration/autoland/rev/c43d031bd3d94341f901b6088040fc0eb000717f

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&selectedTaskRun=AfERYzHkS5uVmbHO0cF9_w.0&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel&revision=b540859d0cba82d82ef5cda7f9fd5617d5778da1)
[Failure log](https://treeherder.mozilla.org/logviewer?job_id=416206578&repo=autoland)

---

## Comment 16 by dsmith@mozilla.com
*2023-07-06T16:43:31Z*

:aosmond any plan to still get this into 116?

---

## Comment 17 by pulsebot@bmo.tld
*2023-08-09T18:51:39Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ef68284c0d0f
r=media-playback-reviewers,alwu

---

## Comment 18 by aryx.bugmail@gmx-topmail.de
*2023-08-10T08:11:14Z*

https://hg.mozilla.org/mozilla-central/rev/ef68284c0d0f

---

## Comment 19 by release-mgmt-account-bot@mozilla.tld
*2023-08-10T12:01:14Z*

The patch landed in nightly and beta is affected.
:aosmond, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox117` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 20 by aosmond@mozilla.com
*2023-08-14T16:39:07Z*

Comment on attachment 9327437
Bug 1751583.

### Beta/Release Uplift Approval Request
* **User impact if declined**: Sec issue
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Just a conversion to an atomic
* **String changes made/needed**: 
* **Is Android affected?**: No

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Sec issue
* **User impact if declined**: 
* **Fix Landed on Version**: 118
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Just a conversion to an atomic

---

## Comment 21 by ryanvm@gmail.com
*2023-08-14T16:41:42Z*

Comment on attachment 9327437
Bug 1751583.

Approved for 117.0b8.

---

## Comment 22 by pulsebot@bmo.tld
*2023-08-14T17:35:36Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/ca7c1b14de01

---

## Comment 23 by ryanvm@gmail.com
*2023-08-14T20:30:07Z*

Comment on attachment 9327437
Bug 1751583.

Approved for 115.2esr.

---

## Comment 24 by pulsebot@bmo.tld
*2023-08-14T20:39:23Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/1ba65fe5e859

---
