# Comments for MOZILLA-1692299

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-02-11T20:29:50Z*

**Filed by:** apavel [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=329634346&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/CEO66EF7QNe1rV1zgVvIsw/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-02-11T16:29:44.951Z] 16:29:44     INFO - TEST-START | /html/canvas/offscreen/path-objects/2d.path.arc.shape.1.worker.html
[task 2021-02-11T16:29:44.958Z] 16:29:44     INFO - Closing window 1738
[task 2021-02-11T16:29:46.592Z] 16:29:46     INFO - PID 21890 | ==================
[task 2021-02-11T16:29:46.594Z] 16:29:46     INFO - PID 21890 | WARNING: ThreadSanitizer: data race (pid=21890)
[task 2021-02-11T16:29:46.596Z] 16:29:46     INFO - PID 21890 |   Write of size 1 at 0x7b40001516ba by thread T16 (mutexes: write M180614, write M821479496851199544):
[task 2021-02-11T16:29:46.599Z] 16:29:46     INFO - PID 21890 |     #0 mozilla::net::CacheEntry::DoomAlreadyRemoved() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1719:13 (libxul.so+0x107ae16)
[task 2021-02-11T16:29:46.599Z] 16:29:46     INFO - PID 21890 |     #1 mozilla::net::CacheStorageService::CacheFileDoomed(nsILoadContextInfo*, nsTSubstring<char> const&, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:2042:14 (libxul.so+0x10d9ea2)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #2 mozilla::net::CacheFileIOManager::DoomFileInternal(mozilla::net::CacheFileHandle*, mozilla::net::CacheFileIOManager::PinningDoomRestriction) /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:2181:25 (libxul.so+0x109b3f2)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #3 mozilla::net::DoomFileEvent::Run() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:804:43 (libxul.so+0x10ca0a9)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #4 mozilla::net::CacheIOThread::LoopOneLevel(unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:541:22 (libxul.so+0x10b3933)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #5 mozilla::net::CacheIOThread::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:479:9 (libxul.so+0x10b3115)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #6 mozilla::net::CacheIOThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:420:11 (libxul.so+0x10b2ab8)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |     #7 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4524b)
[task 2021-02-11T16:29:46.616Z] 16:29:46     INFO - PID 21890 |   Previous read of size 1 at 0x7b40001516ba by main thread:
[task 2021-02-11T16:29:46.617Z] 16:29:46     INFO - PID 21890 |     #0 mozilla::net::CacheEntry::InvokeAvailableCallback(mozilla::net::CacheEntry::Callback const&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:847:7 (libxul.so+0x106ed41)
[task 2021-02-11T16:29:46.617Z] 16:29:46     INFO - PID 21890 |     #1 mozilla::net::CacheEntry::AvailableCallbackRunnable::Run() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:228:15 (libxul.so+0x10c7ea3)
[task 2021-02-11T16:29:46.617Z] 16:29:46     INFO - PID 21890 |     #2 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:472:16 (libxul.so+0xba7fc2)
[task 2021-02-11T16:29:46.617Z] 16:29:46     INFO - PID 21890 |     #3 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:753:26 (libxul.so+0xba5ec8)
[task 2021-02-11T16:29:46.617Z] 16:29:46     INFO - PID 21890 |     #4 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:611:15 (libxul.so+0xba4846)
[task 2021-02-11T16:29:46.618Z] 16:29:46     INFO - PID 21890 |     #5 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:395:36 (libxul.so+0xba4ae4)
[task 2021-02-11T16:29:46.619Z] 16:29:46     INFO - PID 21890 |     #6 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.620Z] 16:29:46     INFO - PID 21890 |     #7 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.620Z] 16:29:46     INFO - PID 21890 |     #8 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1158:16 (libxul.so+0xbbbe36)
[task 2021-02-11T16:29:46.621Z] 16:29:46     INFO - PID 21890 |     #9 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbc1e52)
[task 2021-02-11T16:29:46.623Z] 16:29:46     INFO - PID 21890 |     #10 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14b68bd)
[task 2021-02-11T16:29:46.624Z] 16:29:46     INFO - PID 21890 |     #11 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.626Z] 16:29:46     INFO - PID 21890 |     #12 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.630Z] 16:29:46     INFO - PID 21890 |     #13 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.630Z] 16:29:46     INFO - PID 21890 |     #14 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b80a26)
[task 2021-02-11T16:29:46.631Z] 16:29:46     INFO - PID 21890 |     #15 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x66f5468)
[task 2021-02-11T16:29:46.632Z] 16:29:46     INFO - PID 21890 |     #16 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5246:22 (libxul.so+0x680fd5f)
[task 2021-02-11T16:29:46.633Z] 16:29:46     INFO - PID 21890 |     #17 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5438:8 (libxul.so+0x6810c88)
[task 2021-02-11T16:29:46.634Z] 16:29:46     INFO - PID 21890 |     #18 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5501:21 (libxul.so+0x6811104)
[task 2021-02-11T16:29:46.636Z] 16:29:46     INFO - PID 21890 |     #19 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x681b7a2)
[task 2021-02-11T16:29:46.638Z] 16:29:46     INFO - PID 21890 |     #20 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.639Z] 16:29:46     INFO - PID 21890 |     #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:344:16 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.640Z] 16:29:46     INFO - PID 21890 |   Location is heap block of size 256 at 0x7b4000151600 allocated by main thread:
[task 2021-02-11T16:29:46.642Z] 16:29:46     INFO - PID 21890 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:652:5 (firefox+0x54e5c)
[task 2021-02-11T16:29:46.644Z] 16:29:46     INFO - PID 21890 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xc9b1b)
[task 2021-02-11T16:29:46.645Z] 16:29:46     INFO - PID 21890 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x10d7d5e)
[task 2021-02-11T16:29:46.647Z] 16:29:46     INFO - PID 21890 |     #3 mozilla::net::CacheStorageService::AddStorageEntry(nsTSubstring<char> const&, nsTSubstring<char> const&, nsTSubstring<char> const&, bool, bool, bool, bool, mozilla::net::CacheEntryHandle**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1609:15 (libxul.so+0x10d7d5e)
[task 2021-02-11T16:29:46.649Z] 16:29:46     INFO - PID 21890 |     #4 mozilla::net::CacheStorageService::AddStorageEntry(mozilla::net::CacheStorage const*, nsTSubstring<char> const&, nsTSubstring<char> const&, bool, mozilla::net::CacheEntryHandle**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1536:10 (libxul.so+0x10d799a)
[task 2021-02-11T16:29:46.650Z] 16:29:46     INFO - PID 21890 |     #5 mozilla::net::CacheStorage::AsyncOpenURI(nsIURI*, nsTSubstring<char> const&, unsigned int, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorage.cpp:97:37 (libxul.so+0x106bfd1)
[task 2021-02-11T16:29:46.652Z] 16:29:46     INFO - PID 21890 |     #6 mozilla::net::Predictor::UpdateCacheabilityInternal(nsIURI*, nsIURI*, unsigned int, nsTString<char> const&, mozilla::OriginAttributes const&, bool, bool, bool) /builds/worker/checkouts/gecko/netwerk/base/Predictor.cpp:2302:21 (libxul.so+0xcc9b15)
[task 2021-02-11T16:29:46.654Z] 16:29:46     INFO - PID 21890 |     #7 mozilla::net::Predictor::UpdateCacheability(nsIURI*, nsIURI*, unsigned int, mozilla::net::nsHttpRequestHead&, mozilla::net::nsHttpResponseHead*, nsILoadContextInfo*, bool) /builds/worker/checkouts/gecko/netwerk/base/Predictor.cpp:2258:11 (libxul.so+0xcc92d4)
[task 2021-02-11T16:29:46.656Z] 16:29:46     INFO - PID 21890 |     #8 mozilla::net::nsHttpChannel::ProcessResponse() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2187:5 (libxul.so+0x125ab22)
[task 2021-02-11T16:29:46.657Z] 16:29:46     INFO - PID 21890 |     #9 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7417:31 (libxul.so+0x1276118)
[task 2021-02-11T16:29:46.659Z] 16:29:46     INFO - PID 21890 |     #10 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x12767c8)
[task 2021-02-11T16:29:46.660Z] 16:29:46     INFO - PID 21890 |     #11 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:481:21 (libxul.so+0xd1c7a3)
[task 2021-02-11T16:29:46.662Z] 16:29:46     INFO - PID 21890 |     #12 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:390:21 (libxul.so+0xd1c2fe)
[task 2021-02-11T16:29:46.663Z] 16:29:46     INFO - PID 21890 |     #13 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xd1d4e9)
[task 2021-02-11T16:29:46.665Z] 16:29:46     INFO - PID 21890 |     #14 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xb76cfc)
[task 2021-02-11T16:29:46.666Z] 16:29:46     INFO - PID 21890 |     #15 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:472:16 (libxul.so+0xba7fc2)
[task 2021-02-11T16:29:46.668Z] 16:29:46     INFO - PID 21890 |     #16 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:753:26 (libxul.so+0xba5ec8)
[task 2021-02-11T16:29:46.670Z] 16:29:46     INFO - PID 21890 |     #17 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:611:15 (libxul.so+0xba4846)
[task 2021-02-11T16:29:46.672Z] 16:29:46     INFO - PID 21890 |     #18 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:395:36 (libxul.so+0xba4ae4)
[task 2021-02-11T16:29:46.674Z] 16:29:46     INFO - PID 21890 |     #19 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.675Z] 16:29:46     INFO - PID 21890 |     #20 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.677Z] 16:29:46     INFO - PID 21890 |     #21 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1158:16 (libxul.so+0xbbbe36)
[task 2021-02-11T16:29:46.678Z] 16:29:46     INFO - PID 21890 |     #22 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbc1e52)
[task 2021-02-11T16:29:46.680Z] 16:29:46     INFO - PID 21890 |     #23 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14b68bd)
[task 2021-02-11T16:29:46.680Z] 16:29:46     INFO - PID 21890 |     #24 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.681Z] 16:29:46     INFO - PID 21890 |     #25 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.681Z] 16:29:46     INFO - PID 21890 |     #26 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.682Z] 16:29:46     INFO - PID 21890 |     #27 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b80a26)
[task 2021-02-11T16:29:46.683Z] 16:29:46     INFO - PID 21890 |     #28 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x66f5468)
[task 2021-02-11T16:29:46.683Z] 16:29:46     INFO - PID 21890 |     #29 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5246:22 (libxul.so+0x680fd5f)
[task 2021-02-11T16:29:46.684Z] 16:29:46     INFO - PID 21890 |     #30 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5438:8 (libxul.so+0x6810c88)
[task 2021-02-11T16:29:46.685Z] 16:29:46     INFO - PID 21890 |     #31 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5501:21 (libxul.so+0x6811104)
[task 2021-02-11T16:29:46.685Z] 16:29:46     INFO - PID 21890 |     #32 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x681b7a2)
[task 2021-02-11T16:29:46.686Z] 16:29:46     INFO - PID 21890 |     #33 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.687Z] 16:29:46     INFO - PID 21890 |     #34 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:344:16 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.687Z] 16:29:46     INFO - PID 21890 |   Mutex M180614 (0x7b44001e4c98) created at:
[task 2021-02-11T16:29:46.688Z] 16:29:46     INFO - PID 21890 |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1224:3 (firefox+0x57afd)
[task 2021-02-11T16:29:46.689Z] 16:29:46     INFO - PID 21890 |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x127dd2)
[task 2021-02-11T16:29:46.689Z] 16:29:46     INFO - PID 21890 |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0x10d15a7)
[task 2021-02-11T16:29:46.690Z] 16:29:46     INFO - PID 21890 |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0x10d15a7)
[task 2021-02-11T16:29:46.691Z] 16:29:46     INFO - PID 21890 |     #4 mozilla::net::CacheStorageService::CacheStorageService() /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:119:7 (libxul.so+0x10d15a7)
[task 2021-02-11T16:29:46.691Z] 16:29:46     INFO - PID 21890 |     #5 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:9819:60 (libxul.so+0xb7e621)
[task 2021-02-11T16:29:46.692Z] 16:29:46     INFO - PID 21890 |     #6 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12363:10 (libxul.so+0xb7cca3)
[task 2021-02-11T16:29:46.704Z] 16:29:46     INFO - PID 21890 |     #7 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:176:46 (libxul.so+0xb94371)
[task 2021-02-11T16:29:46.705Z] 16:29:46     INFO - PID 21890 |     #8 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::MonitorAutoLock>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1283:17 (libxul.so+0xb94371)
[task 2021-02-11T16:29:46.707Z] 16:29:46     INFO - PID 21890 |     #9 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1472:10 (libxul.so+0xb94ff7)
[task 2021-02-11T16:29:46.709Z] 16:29:46     INFO - PID 21890 |     #10 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xb97d0e)
[task 2021-02-11T16:29:46.710Z] 16:29:46     INFO - PID 21890 |     #11 nsGetServiceByContractID::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:243:21 (libxul.so+0xb97d0e)
[task 2021-02-11T16:29:46.711Z] 16:29:46     INFO - PID 21890 |     #12 nsCOMPtr_base::assign_from_gs_contractid(nsGetServiceByContractID, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:82:7 (libxul.so+0xad6180)
[task 2021-02-11T16:29:46.712Z] 16:29:46     INFO - PID 21890 |     #13 nsCOMPtr /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:627:5 (libxul.so+0xbee690)
[task 2021-02-11T16:29:46.723Z] 16:29:46     INFO - PID 21890 |     #14 XPCOMService_GetCacheStorageService /builds/worker/workspace/obj-build/xpcom/build/Services.cpp:378:43 (libxul.so+0xbee690)
[task 2021-02-11T16:29:46.724Z] 16:29:46     INFO - PID 21890 |     #15 GetCacheStorageService /builds/worker/workspace/obj-build/dist/include/mozilla/Services.h:403:51 (libxul.so+0x1263a17)
[task 2021-02-11T16:29:46.724Z] 16:29:46     INFO - PID 21890 |     #16 mozilla::net::nsHttpChannel::OpenCacheEntryInternal(bool, nsIApplicationCache*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3685:7 (libxul.so+0x1263a17)
[task 2021-02-11T16:29:46.726Z] 16:29:46     INFO - PID 21890 |     #17 mozilla::net::nsHttpChannel::OpenCacheEntry(bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3657:10 (libxul.so+0x1250fea)
[task 2021-02-11T16:29:46.726Z] 16:29:46     INFO - PID 21890 |     #18 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:779:8 (libxul.so+0x12506f8)
[task 2021-02-11T16:29:46.728Z] 16:29:46     INFO - PID 21890 |     #19 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:767:10 (libxul.so+0x124f974)
[task 2021-02-11T16:29:46.728Z] 16:29:46     INFO - PID 21890 |     #20 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:716:10 (libxul.so+0x124f39e)
[task 2021-02-11T16:29:46.729Z] 16:29:46     INFO - PID 21890 |     #21 mozilla::net::nsHttpChannel::MaybeUseHTTPSRRForUpgrade(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x124ea26)
[task 2021-02-11T16:29:46.730Z] 16:29:46     INFO - PID 21890 |     #22 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:611:10 (libxul.so+0x124d8ce)
[task 2021-02-11T16:29:46.731Z] 16:29:46     INFO - PID 21890 |     #23 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:473:10 (libxul.so+0x124d09b)
[task 2021-02-11T16:29:46.736Z] 16:29:46     INFO - PID 21890 |     #24 mozilla::net::nsHttpChannel::ContinueBeginConnectWithResult() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6991:10 (libxul.so+0x12727bf)
[task 2021-02-11T16:29:46.736Z] 16:29:46     INFO - PID 21890 |     #25 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6719:8 (libxul.so+0x1270ab4)
[task 2021-02-11T16:29:46.737Z] 16:29:46     INFO - PID 21890 |     #26 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7089:10 (libxul.so+0x1273f48)
[task 2021-02-11T16:29:46.738Z] 16:29:46     INFO - PID 21890 |     #27 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x12740cb)
[task 2021-02-11T16:29:46.739Z] 16:29:46     INFO - PID 21890 |     #28 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:408:18 (libxul.so+0xd83939)
[task 2021-02-11T16:29:46.740Z] 16:29:46     INFO - PID 21890 |     #29 Run /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:271:20 (libxul.so+0xd815f4)
[task 2021-02-11T16:29:46.740Z] 16:29:46     INFO - PID 21890 |     #30 operator() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:253:14 (libxul.so+0xd815f4)
[task 2021-02-11T16:29:46.741Z] 16:29:46     INFO - PID 21890 |     #31 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool)::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:301:9 (libxul.so+0xd815f4)
[task 2021-02-11T16:29:46.744Z] 16:29:46     INFO - PID 21890 |     #32 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0xd3fedd)
[task 2021-02-11T16:29:46.745Z] 16:29:46     INFO - PID 21890 |     #33 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:602:10 (libxul.so+0xd3fedd)
[task 2021-02-11T16:29:46.745Z] 16:29:46     INFO - PID 21890 |     #34 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:512:14 (libxul.so+0xd3fac2)
[task 2021-02-11T16:29:46.746Z] 16:29:46     INFO - PID 21890 |     #35 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:488:19 (libxul.so+0xd3f6b8)
[task 2021-02-11T16:29:46.747Z] 16:29:46     INFO - PID 21890 |     #36 mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:262:33 (libxul.so+0xd4727e)
[task 2021-02-11T16:29:46.748Z] 16:29:46     INFO - PID 21890 |     #37 mozilla::net::nsProtocolProxyService::AsyncResolveInternal(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsICancelable**, bool, nsISerialEventTarget*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1571:15 (libxul.so+0xd46461)
[task 2021-02-11T16:29:46.749Z] 16:29:46     INFO - PID 21890 |     #38 mozilla::net::nsProtocolProxyService::AsyncResolve2(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsISerialEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1589:10 (libxul.so+0xd472f7)
[task 2021-02-11T16:29:46.750Z] 16:29:46     INFO - PID 21890 |     #39 mozilla::net::nsHttpChannel::ResolveProxy() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3066:16 (libxul.so+0x1261d3c)
[task 2021-02-11T16:29:46.751Z] 16:29:46     INFO - PID 21890 |     #40 MaybeResolveProxyAndBeginConnect /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6417:7 (libxul.so+0x12ae98b)
[task 2021-02-11T16:29:46.751Z] 16:29:46     INFO - PID 21890 |     #41 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6385:23 (libxul.so+0x12ae98b)
[task 2021-02-11T16:29:46.752Z] 16:29:46     INFO - PID 21890 |     #42 std::_Function_handler<void (), mozilla::net::nsHttpChannel::AsyncOpenFinal(mozilla::TimeStamp)::$_44>::_M_invoke(std::_Any_data const&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:316:2 (libxul.so+0x12ae98b)
[task 2021-02-11T16:29:46.753Z] 16:29:46     INFO - PID 21890 |     #43 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0x1387f94)
[task 2021-02-11T16:29:46.754Z] 16:29:46     INFO - PID 21890 |     #44 Exec /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:533:23 (libxul.so+0x1387f94)
[task 2021-02-11T16:29:46.755Z] 16:29:46     INFO - PID 21890 |     #45 CompleteClassification /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:757:20 (libxul.so+0x1387f94)
[task 2021-02-11T16:29:46.755Z] 16:29:46     INFO - PID 21890 |     #46 operator() /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:914:38 (libxul.so+0x1387f94)
[task 2021-02-11T16:29:46.756Z] 16:29:46     INFO - PID 21890 |     #47 mozilla::detail::RunnableFunction<mozilla::net::AsyncUrlChannelClassifier::CheckChannel(nsIChannel*, std::function<void ()>&&)::$_0::operator()() const::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0x1387f94)
[task 2021-02-11T16:29:46.757Z] 16:29:46     INFO - PID 21890 |     #48 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:472:16 (libxul.so+0xba7fc2)
[task 2021-02-11T16:29:46.758Z] 16:29:46     INFO - PID 21890 |     #49 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:753:26 (libxul.so+0xba5ec8)
[task 2021-02-11T16:29:46.759Z] 16:29:46     INFO - PID 21890 |     #50 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:611:15 (libxul.so+0xba4846)
[task 2021-02-11T16:29:46.759Z] 16:29:46     INFO - PID 21890 |     #51 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:395:36 (libxul.so+0xba4ae4)
[task 2021-02-11T16:29:46.760Z] 16:29:46     INFO - PID 21890 |     #52 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.761Z] 16:29:46     INFO - PID 21890 |     #53 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbaafb7)
[task 2021-02-11T16:29:46.762Z] 16:29:46     INFO - PID 21890 |     #54 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1158:16 (libxul.so+0xbbbe36)
[task 2021-02-11T16:29:46.762Z] 16:29:46     INFO - PID 21890 |     #55 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbc1e52)
[task 2021-02-11T16:29:46.763Z] 16:29:46     INFO - PID 21890 |     #56 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14b68bd)
[task 2021-02-11T16:29:46.764Z] 16:29:46     INFO - PID 21890 |     #57 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.765Z] 16:29:46     INFO - PID 21890 |     #58 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.765Z] 16:29:46     INFO - PID 21890 |     #59 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x144166c)
[task 2021-02-11T16:29:46.766Z] 16:29:46     INFO - PID 21890 |     #60 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b80a26)
[task 2021-02-11T16:29:46.767Z] 16:29:46     INFO - PID 21890 |     #61 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x66f5468)
[task 2021-02-11T16:29:46.767Z] 16:29:46     INFO - PID 21890 |     #62 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5246:22 (libxul.so+0x680fd5f)
[task 2021-02-11T16:29:46.768Z] 16:29:46     INFO - PID 21890 |     #63 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5438:8 (libxul.so+0x6810c88)
[task 2021-02-11T16:29:46.769Z] 16:29:46     INFO - PID 21890 |     #64 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5501:21 (libxul.so+0x6811104)
[task 2021-02-11T16:29:46.770Z] 16:29:46     INFO - PID 21890 |     #65 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x681b7a2)
[task 2021-02-11T16:29:46.770Z] 16:29:46     INFO - PID 21890 |     #66 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.771Z] 16:29:46     INFO - PID 21890 |     #67 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:344:16 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.771Z] 16:29:46     INFO - PID 21890 |   Mutex M821479496851199544 is already destroyed.
[task 2021-02-11T16:29:46.772Z] 16:29:46     INFO - PID 21890 |   Thread T16 'Cache2 I/O' (tid=21935, running) created by main thread at:
[task 2021-02-11T16:29:46.773Z] 16:29:46     INFO - PID 21890 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
[task 2021-02-11T16:29:46.773Z] 16:29:46     INFO - PID 21890 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2021-02-11T16:29:46.774Z] 16:29:46     INFO - PID 21890 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2021-02-11T16:29:46.775Z] 16:29:46     INFO - PID 21890 |     #3 Init /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:256:7 (libxul.so+0x10970aa)
[task 2021-02-11T16:29:46.775Z] 16:29:46     INFO - PID 21890 |     #4 mozilla::net::CacheFileIOManager::InitInternal() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1150:19 (libxul.so+0x10970aa)
[task 2021-02-11T16:29:46.776Z] 16:29:46     INFO - PID 21890 |     #5 mozilla::net::CacheFileIOManager::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1138:24 (libxul.so+0x1096bd2)
[task 2021-02-11T16:29:46.777Z] 16:29:46     INFO - PID 21890 |     #6 mozilla::net::CacheObserver::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheObserver.cpp:209:5 (libxul.so+0x10c61cd)
[task 2021-02-11T16:29:46.778Z] 16:29:46     INFO - PID 21890 |     #7 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0xb1c7e3)
[task 2021-02-11T16:29:46.778Z] 16:29:46     INFO - PID 21890 |     #8 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:287:19 (libxul.so+0xb1f9bd)
[task 2021-02-11T16:29:46.779Z] 16:29:46     INFO - PID 21890 |     #9 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:959:13 (libxul.so+0x6820d00)
[task 2021-02-11T16:29:46.780Z] 16:29:46     INFO - PID 21890 |     #10 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4980:18 (libxul.so+0x680f74f)
[task 2021-02-11T16:29:46.780Z] 16:29:46     INFO - PID 21890 |     #11 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5438:8 (libxul.so+0x6810c88)
[task 2021-02-11T16:29:46.781Z] 16:29:46     INFO - PID 21890 |     #12 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5501:21 (libxul.so+0x6811104)
[task 2021-02-11T16:29:46.782Z] 16:29:46     INFO - PID 21890 |     #13 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x681b7a2)
[task 2021-02-11T16:29:46.782Z] 16:29:46     INFO - PID 21890 |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.783Z] 16:29:46     INFO - PID 21890 |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:344:16 (firefox+0xc7c70)
[task 2021-02-11T16:29:46.784Z] 16:29:46     INFO - PID 21890 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1719:13 in mozilla::net::CacheEntry::DoomAlreadyRemoved()
[task 2021-02-11T16:29:46.784Z] 16:29:46     INFO - PID 21890 | ==================
[task 2021-02-11T16:29:46.785Z] 16:29:46     INFO - IOError on command, setting status to CRASH
[task 2021-02-11T16:29:46.786Z] 16:29:46     INFO - TEST-UNEXPECTED-CRASH | /workers/constructors/Worker/Worker-constructor.html | expected OK
[task 2021-02-11T16:29:46.786Z] 16:29:46     INFO - TEST-INFO took 3517ms
[task 2021-02-11T16:29:46.788Z] 16:29:46     INFO - PID 21890 | Exiting due to channel error.
[task 2021-02-11T16:29:46.788Z] 16:29:46     INFO - PID 21890 | Exiting due to channel error.
[task 2021-02-11T16:29:46.789Z] 16:29:46     INFO - PID 21890 | Exiting due to channel error.
[task 2021-02-11T16:29:46.800Z] 16:29:46     INFO - PID 21890 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=24.3621) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=8.76141) Exiting due to channel error.
[task 2021-02-11T16:29:47.456Z] 16:29:47     INFO - .
[task 2021-02-11T16:29:47.456Z] 16:29:47     INFO - TEST-OK | /html/canvas/offscreen/path-objects/2d.path.arc.shape.1.worker.html | took 2508ms```

---

## Comment 1 by orangefactor@bots.tld
*2021-02-15T06:28:46Z*

1 failures in 4322 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1692299&startday=2021-02-08&endday=2021-02-14&tree=all

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2021-03-09T17:02:32Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 3 by abutkovits@mozilla.com
*2021-03-11T07:14:56Z*

New occurrence: https://treeherder.mozilla.org/logviewer?job_id=332798974&repo=autoland&lineNumber=6002

---

## Comment 4 by orangefactor@bots.tld
*2021-03-15T06:34:30Z*

1 failures in 4622 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1692299&startday=2021-03-08&endday=2021-03-14&tree=all

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2021-04-06T17:03:38Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 6 by ctuns@mozilla.com
*2021-11-15T08:47:58Z*

Recent failure log: https://treeherder.mozilla.org/logviewer?job_id=358039517&repo=autoland&lineNumber=4283

---

## Comment 7 by orangefactor@bots.tld
*2021-11-22T06:02:34Z*

2 failures in 3259 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1692299&startday=2021-11-15&endday=2021-11-21&tree=all

---

## Comment 8 by valentin.gosu@gmail.com
*2021-12-08T14:26:24Z*

Created attachment 9254305
Bug 1692299 - tsan race on CacheEntry::mIsDoomed r=#necko

---

## Comment 9 by pulsebot@bmo.tld
*2021-12-08T15:22:22Z*

Pushed by valentin.gosu@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/66258377c86f
tsan race on CacheEntry::mIsDoomed r=necko-reviewers,kershaw

---

## Comment 10 by abutkovits@mozilla.com
*2021-12-08T21:47:04Z*

https://hg.mozilla.org/mozilla-central/rev/66258377c86f

---
