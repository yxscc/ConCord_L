# Comments for MOZILLA-1716999

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-06-17T12:14:39Z*

**Filed by:** ncsoregi [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=343052458&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/JlWrXWR3TTWivOdozSjTGA/runs/0/artifacts/public/logs/live_backing.log
**Reftest URL:** https://hg.mozilla.org/mozilla-central/raw-file/tip/layout/tools/reftest/reftest-analyzer.xhtml#logurl=https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/JlWrXWR3TTWivOdozSjTGA/runs/0/artifacts/public/logs/live_backing.log&only_show_unexpected=1

---
```
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO - ==================
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO - WARNING: ThreadSanitizer: data race (pid=5958)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -   Read of size 8 at 0x7b50001207d0 by thread T11 (mutexes: write M690):
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #0 EnsureMainThreadTasksScheduled /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:939:7 (libxul.so+0xc7fc03)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #1 mozilla::TaskController::RunPoolThread() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:289:11 (libxul.so+0xc7fc03)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #2 mozilla::ThreadFuncPoolThread(void*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:26 (libxul.so+0xc7f22e)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #3 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44cd6)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -   Previous write of size 8 at 0x7b50001207d0 by main thread (mutexes: write M692):
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #0 SetThreadObserver /builds/worker/workspace/obj-build/dist/include/mozilla/TaskController.h:278:15 (libxul.so+0xc871d5)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #1 mozilla::ThreadEventQueue::SetObserver(nsIThreadObserver*) /builds/worker/checkouts/gecko/xpcom/threads/ThreadEventQueue.cpp:264:28 (libxul.so+0xc871d5)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #2 nsThread::SetObserver(nsIThreadObserver*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1279:12 (libxul.so+0xc93ec0)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #3 nsThreadManager::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:432:16 (libxul.so+0xc97cc9)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #4 mozilla::ShutdownXPCOM(nsIServiceManager*) /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:655:28 (libxul.so+0xcd0ebe)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #5 NS_ShutdownXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:567:10 (libxul.so+0xcd0c75)
[task 2021-06-17T10:01:06.349Z] 10:01:06     INFO -     #6 ScopedXPCOMStartup::~ScopedXPCOMStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1672:5 (libxul.so+0x6acfe23)
[task 2021-06-17T10:01:06.350Z] 10:01:06     INFO -     #7 operator() /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:463:5 (libxul.so+0x6add15f)
[task 2021-06-17T10:01:06.351Z] 10:01:06     INFO -     #8 mozilla::UniquePtr<ScopedXPCOMStartup, mozilla::DefaultDelete<ScopedXPCOMStartup> >::reset(ScopedXPCOMStartup*) /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:305:7 (libxul.so+0x6add15f)
[task 2021-06-17T10:01:06.352Z] 10:01:06     INFO -     #9 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:275:5 (libxul.so+0x6adae55)
[task 2021-06-17T10:01:06.353Z] 10:01:06     INFO -     #10 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5454:16 (libxul.so+0x6adae55)
[task 2021-06-17T10:01:06.354Z] 10:01:06     INFO -     #11 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5496:21 (libxul.so+0x6adb3a4)
[task 2021-06-17T10:01:06.357Z] 10:01:06     INFO -     #12 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6ae5942)
[task 2021-06-17T10:01:06.358Z] 10:01:06     INFO -     #13 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:224:22 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.361Z] 10:01:06     INFO -     #14 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:351:16 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.361Z] 10:01:06     INFO -   Location is heap block of size 496 at 0x7b5000120600 allocated by main thread:
[task 2021-06-17T10:01:06.361Z] 10:01:06     INFO -     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:651:5 (firefox+0x55fbb)
[task 2021-06-17T10:01:06.361Z] 10:01:06     INFO -     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xcc7eb)
[task 2021-06-17T10:01:06.361Z] 10:01:06     INFO -     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xc96f24)
[task 2021-06-17T10:01:06.362Z] 10:01:06     INFO -     #3 make_unique<mozilla::TaskController> /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/unique_ptr.h:821:30 (libxul.so+0xc96f24)
[task 2021-06-17T10:01:06.363Z] 10:01:06     INFO -     #4 Initialize /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:116:16 (libxul.so+0xc96f24)
[task 2021-06-17T10:01:06.363Z] 10:01:06     INFO -     #5 nsThreadManager::Init() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:313:3 (libxul.so+0xc96f24)
[task 2021-06-17T10:01:06.364Z] 10:01:06     INFO -     #6 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:326:31 (libxul.so+0xcd00c4)
[task 2021-06-17T10:01:06.364Z] 10:01:06     INFO -     #7 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1706:8 (libxul.so+0x6acff1d)
[task 2021-06-17T10:01:06.365Z] 10:01:06     INFO -     #8 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5433:22 (libxul.so+0x6adadf1)
[task 2021-06-17T10:01:06.367Z] 10:01:06     INFO -     #9 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5496:21 (libxul.so+0x6adb3a4)
[task 2021-06-17T10:01:06.368Z] 10:01:06     INFO -     #10 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6ae5942)
[task 2021-06-17T10:01:06.368Z] 10:01:06     INFO -     #11 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:224:22 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.369Z] 10:01:06     INFO -     #12 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:351:16 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.369Z] 10:01:06     INFO -   Mutex M690 (0x7b5000120600) created at:
[task 2021-06-17T10:01:06.369Z] 10:01:06     INFO -     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1258:3 (firefox+0x5901d)
[task 2021-06-17T10:01:06.370Z] 10:01:06     INFO -     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x12c7d2)
[task 2021-06-17T10:01:06.370Z] 10:01:06     INFO -     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0xca8d72)
[task 2021-06-17T10:01:06.371Z] 10:01:06     INFO -     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0xca8d72)
[task 2021-06-17T10:01:06.371Z] 10:01:06     INFO -     #4 mozilla::TaskController::TaskController() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskController.h:269:9 (libxul.so+0xca8d72)
[task 2021-06-17T10:01:06.372Z] 10:01:06     INFO -     #5 make_unique<mozilla::TaskController> /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/unique_ptr.h:821:34 (libxul.so+0xc96f2f)
[task 2021-06-17T10:01:06.372Z] 10:01:06     INFO -     #6 Initialize /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:116:16 (libxul.so+0xc96f2f)
[task 2021-06-17T10:01:06.372Z] 10:01:06     INFO -     #7 nsThreadManager::Init() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:313:3 (libxul.so+0xc96f2f)
[task 2021-06-17T10:01:06.373Z] 10:01:06     INFO -     #8 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:326:31 (libxul.so+0xcd00c4)
[task 2021-06-17T10:01:06.373Z] 10:01:06     INFO -     #9 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1706:8 (libxul.so+0x6acff1d)
[task 2021-06-17T10:01:06.374Z] 10:01:06     INFO -     #10 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5433:22 (libxul.so+0x6adadf1)
[task 2021-06-17T10:01:06.374Z] 10:01:06     INFO -     #11 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5496:21 (libxul.so+0x6adb3a4)
[task 2021-06-17T10:01:06.375Z] 10:01:06     INFO -     #12 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6ae5942)
[task 2021-06-17T10:01:06.375Z] 10:01:06     INFO -     #13 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:224:22 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.376Z] 10:01:06     INFO -     #14 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:351:16 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.376Z] 10:01:06     INFO -   Mutex M692 (0x7b2c00004910) created at:
[task 2021-06-17T10:01:06.377Z] 10:01:06     INFO -     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1258:3 (firefox+0x5901d)
[task 2021-06-17T10:01:06.377Z] 10:01:06     INFO -     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x12c7d2)
[task 2021-06-17T10:01:06.378Z] 10:01:06     INFO -     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0xc971c1)
[task 2021-06-17T10:01:06.378Z] 10:01:06     INFO -     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0xc971c1)
[task 2021-06-17T10:01:06.379Z] 10:01:06     INFO -     #4 ThreadEventQueue /builds/worker/checkouts/gecko/xpcom/threads/ThreadEventQueue.cpp:53:7 (libxul.so+0xc971c1)
[task 2021-06-17T10:01:06.379Z] 10:01:06     INFO -     #5 nsThreadManager::Init() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:325:11 (libxul.so+0xc971c1)
[task 2021-06-17T10:01:06.380Z] 10:01:06     INFO -     #6 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:326:31 (libxul.so+0xcd00c4)
[task 2021-06-17T10:01:06.380Z] 10:01:06     INFO -     #7 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1706:8 (libxul.so+0x6acff1d)
[task 2021-06-17T10:01:06.381Z] 10:01:06     INFO -     #8 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5433:22 (libxul.so+0x6adadf1)
[task 2021-06-17T10:01:06.381Z] 10:01:06     INFO -     #9 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5496:21 (libxul.so+0x6adb3a4)
[task 2021-06-17T10:01:06.382Z] 10:01:06     INFO -     #10 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6ae5942)
[task 2021-06-17T10:01:06.383Z] 10:01:06     INFO -     #11 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:224:22 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.383Z] 10:01:06     INFO -     #12 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:351:16 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.384Z] 10:01:06     INFO -   Thread T11 'TaskCon~read #1' (tid=5980, running) created by main thread at:
[task 2021-06-17T10:01:06.384Z] 10:01:06     INFO -     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:965:3 (firefox+0x577eb)
[task 2021-06-17T10:01:06.385Z] 10:01:06     INFO -     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3be33)
[task 2021-06-17T10:01:06.385Z] 10:01:06     INFO -     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30915)
[task 2021-06-17T10:01:06.386Z] 10:01:06     INFO -     #3 mozilla::TaskController::InitializeThreadPool() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:161:10 (libxul.so+0xc7ff81)
[task 2021-06-17T10:01:06.386Z] 10:01:06     INFO -     #4 mozilla::TaskController::AddTask(already_AddRefed<mozilla::Task>&&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:334:7 (libxul.so+0xc8061c)
[task 2021-06-17T10:01:06.386Z] 10:01:06     INFO -     #5 DispatchOffThreadTask() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1182:26 (libxul.so+0x1b5690c)
[task 2021-06-17T10:01:06.387Z] 10:01:06     INFO -     #6 dispatch /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:1438:5 (libxul.so+0x6dfeee0)
[task 2021-06-17T10:01:06.388Z] 10:01:06     INFO -     #7 js::GlobalHelperThreadState::submitTask(js::GCParallelTask*, js::AutoLockHelperThreadState const&) /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:1961:3 (libxul.so+0x6dfeee0)
[task 2021-06-17T10:01:06.388Z] 10:01:06     INFO -     #8 startWithLockHeld /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:36:23 (libxul.so+0x72ee947)
[task 2021-06-17T10:01:06.389Z] 10:01:06     INFO -     #9 js::GCParallelTask::start() /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:46:3 (libxul.so+0x72ee947)
[task 2021-06-17T10:01:06.390Z] 10:01:06     INFO -     #10 js::gc::GCRuntime::beginPreparePhase(JS::GCReason, js::gc::AutoGCSession&) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4343:14 (libxul.so+0x72f3ec2)
[task 2021-06-17T10:01:06.390Z] 10:01:06     INFO -     #11 js::gc::GCRuntime::incrementalSlice(js::SliceBudget&, mozilla::Maybe<JS::GCOptions> const&, JS::GCReason) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:7032:12 (libxul.so+0x73031f5)
[task 2021-06-17T10:01:06.391Z] 10:01:06     INFO -     #12 js::gc::GCRuntime::gcCycle(bool, js::SliceBudget const&, mozilla::Maybe<JS::GCOptions> const&, JS::GCReason) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:7552:3 (libxul.so+0x730551a)
[task 2021-06-17T10:01:06.391Z] 10:01:06     INFO -     #13 js::gc::GCRuntime::collect(bool, js::SliceBudget const&, mozilla::Maybe<JS::GCOptions> const&, JS::GCReason) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:7761:9 (libxul.so+0x73064e7)
[task 2021-06-17T10:01:06.392Z] 10:01:06     INFO -     #14 gc /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:7841:3 (libxul.so+0x72e0f1a)
[task 2021-06-17T10:01:06.392Z] 10:01:06     INFO -     #15 js::gc::GCRuntime::freezeSelfHostingZone() /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:1542:3 (libxul.so+0x72e0f1a)
[task 2021-06-17T10:01:06.393Z] 10:01:06     INFO -     #16 InitSelfHostingFromStencil(JSContext*, JS::Handle<js::GlobalObject*>, js::frontend::CompilationInput&, js::frontend::CompilationStencil const&) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:2748:21 (libxul.so+0x6f0e7c1)
[task 2021-06-17T10:01:06.394Z] 10:01:06     INFO -     #17 JSRuntime::initSelfHosting(JSContext*, mozilla::Span<unsigned char const, 18446744073709551615ul>, bool (*)(JSContext*, mozilla::Span<unsigned char const, 18446744073709551615ul>)) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:2846:10 (libxul.so+0x6f0ef7d)
[task 2021-06-17T10:01:06.394Z] 10:01:06     INFO -     #18 JS::InitSelfHostedCode(JSContext*, mozilla::Span<unsigned char const, 18446744073709551615ul>, bool (*)(JSContext*, mozilla::Span<unsigned char const, 18446744073709551615ul>)) /builds/worker/checkouts/gecko/js/src/vm/Initialization.cpp:249:12 (libxul.so+0x6e03148)
[task 2021-06-17T10:01:06.395Z] 10:01:06     INFO -     #19 XPCJSContext::Initialize() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1379:8 (libxul.so+0x1b56307)
[task 2021-06-17T10:01:06.396Z] 10:01:06     INFO -     #20 XPCJSContext::NewXPCJSContext() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1415:23 (libxul.so+0x1b56ec7)
[task 2021-06-17T10:01:06.396Z] 10:01:06     INFO -     #21 InitJSContext /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:84:25 (libxul.so+0x1b93f33)
[task 2021-06-17T10:01:06.396Z] 10:01:06     INFO -     #22 xpc::InitializeJSContext() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:99:35 (libxul.so+0x1b93f33)
[task 2021-06-17T10:01:06.397Z] 10:01:06     INFO -     #23 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4974:7 (libxul.so+0x6ad9a3f)
[task 2021-06-17T10:01:06.397Z] 10:01:06     INFO -     #24 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5437:8 (libxul.so+0x6adae07)
[task 2021-06-17T10:01:06.398Z] 10:01:06     INFO -     #25 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5496:21 (libxul.so+0x6adb3a4)
[task 2021-06-17T10:01:06.399Z] 10:01:06     INFO -     #26 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6ae5942)
[task 2021-06-17T10:01:06.399Z] 10:01:06     INFO -     #27 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:224:22 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.400Z] 10:01:06     INFO -     #28 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:351:16 (firefox+0xca6e0)
[task 2021-06-17T10:01:06.400Z] 10:01:06     INFO - SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:939:7 in EnsureMainThreadTasksScheduled
[task 2021-06-17T10:01:06.401Z] 10:01:06     INFO - ==================
[task 2021-06-17T10:01:06.520Z] 10:01:06    ERROR - TEST-UNEXPECTED-FAIL | Last test finished | application terminated with exit code -6
```

---

## Comment 1 by orangefactor@bots.tld
*2021-06-21T06:30:17Z*

4 failures in 2888 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-06-14&endday=2021-06-20&tree=all

---

## Comment 2 by kwright@mozilla.com
*2021-06-23T17:46:33Z*

Created attachment 9228599
TSAN backtrace

This race looks related, but during startup.

---

## Comment 3 by kwright@mozilla.com
*2021-06-23T17:56:15Z*

Since these occasionally hit startup and shutdown, we should look into these more. It looks like we are trying to [check the observer and use it](https://searchfox.org/mozilla-central/rev/9975889f5c0d5c59bd22121a454beba774cbae71/xpcom/threads/TaskController.cpp#962-963) while at the same time we may be [setting it](https://searchfox.org/mozilla-central/rev/9975889f5c0d5c59bd22121a454beba774cbae71/xpcom/threads/TaskController.h#277-279) or otherwise changing it elsewhere. We check the observer in [RunPoolThread](https://searchfox.org/mozilla-central/rev/9975889f5c0d5c59bd22121a454beba774cbae71/xpcom/threads/TaskController.cpp#312) but we don't appear to ensure that we check this under a lock, nor do we ensure that we set the observer under a lock. I think we can change this to take a lock, but I don't know enough about TaskController to be sure that this is the right decision.

Bas, do you have any ideas to address this?

---

## Comment 4 by kwright@mozilla.com
*2021-06-23T21:48:31Z*

Created attachment 9228642
Bug 1716999 - Add a temporary suppression to ThreadEventQueue.

This suppression is intended to silence tsan failures on `mozilla::ThreadEventQueue::SetObserver` until a fix is introduced.

---

## Comment 5 by bas@basschouten.com
*2021-06-25T06:15:16Z*

This is pretty benign but easy to fix. Putting up a patch! Thanks for pinging me.

---

## Comment 6 by bas@basschouten.com
*2021-06-25T07:10:18Z*

Created attachment 9228911
Bug 1716999: Hold the graph mutex when changing the observer. r=smaug

---

## Comment 7 by orangefactor@bots.tld
*2021-06-28T06:14:57Z*

10 failures in 3115 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan: 10
  * opt: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-06-21&endday=2021-06-27&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2021-07-05T06:03:59Z*

9 failures in 723 pushes (0.012 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-central: 5

Platform and build breakdown:
* linux1804-64-tsan: 9
  * opt: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-06-28&endday=2021-07-04&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2021-07-12T06:08:13Z*

7 failures in 2387 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 7
  * opt: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-07-05&endday=2021-07-11&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2021-07-19T06:10:06Z*

7 failures in 2224 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-central: 2
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan: 7
  * opt: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-07-12&endday=2021-07-18&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2021-07-26T06:07:24Z*

11 failures in 2940 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-beta: 2
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan: 11
  * opt: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-07-19&endday=2021-07-25&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2021-08-02T06:06:58Z*

21 failures in 3131 pushes (0.007 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 16
* mozilla-central: 5

Platform and build breakdown:
* linux1804-64-tsan: 8
  * opt: 8
* linux1804-64-tsan-qr: 13
  * opt: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-07-26&endday=2021-08-01&tree=all

---

## Comment 13 by bas@basschouten.com
*2021-08-03T23:46:06Z*

*** Bug 1721342 has been marked as a duplicate of this bug. ***

---

## Comment 14 by pulsebot@bmo.tld
*2021-08-04T21:46:35Z*

Pushed by nbeleuzu@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/a1b96df55d3f
Hold the graph mutex when changing the observer. r=smaug

---

## Comment 15 by nbeleuzu@mozilla.com
*2021-08-04T21:48:14Z*

https://hg.mozilla.org/mozilla-central/rev/a1b96df55d3f

---

## Comment 16 by orangefactor@bots.tld
*2021-08-09T06:03:50Z*

11 failures in 2829 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 11
  * opt: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-08-02&endday=2021-08-08&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2021-08-16T06:11:23Z*

1 failures in 3025 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr91: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-08-09&endday=2021-08-15&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2021-08-30T06:25:14Z*

1 failures in 2580 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr91: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-08-23&endday=2021-08-29&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2021-09-13T06:06:33Z*

1 failures in 3266 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr91: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-09-06&endday=2021-09-12&tree=all

---

## Comment 20 by ryanvm@gmail.com
*2021-09-16T17:58:54Z*

Please nominate this for ESR91 approval when you get a chance.

---

## Comment 21 by orangefactor@bots.tld
*2021-09-20T06:29:50Z*

1 failures in 3375 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr91: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1716999&startday=2021-09-13&endday=2021-09-19&tree=all

---

## Comment 22 by bas@basschouten.com
*2021-09-23T16:30:42Z*

Comment on attachment 9228911
Bug 1716999: Hold the graph mutex when changing the observer. r=smaug

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: This resolves a test failure.
* **User impact if declined**: None
* **Fix Landed on Version**: 92
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: This merely makes us hold a lock, eliminating a potential (harmless) race condition.
* **String or UUID changes made by this patch**: None

---

## Comment 23 by ryanvm@gmail.com
*2021-09-23T19:18:18Z*

Comment on attachment 9228911
Bug 1716999: Hold the graph mutex when changing the observer. r=smaug

Approved for 91.2esr, thanks.

---

## Comment 24 by ryanvm@gmail.com
*2021-09-23T20:25:47Z*

https://hg.mozilla.org/releases/mozilla-esr91/rev/0bbe7b7dc6a3

---
