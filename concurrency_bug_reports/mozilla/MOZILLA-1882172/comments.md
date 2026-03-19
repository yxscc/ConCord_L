# Comments for MOZILLA-1882172

## Comment 0 by twsmith@mozilla.com
*2024-02-26T21:24:52Z*

Found while fuzzing m-c 20240223-d78078443b2c (--enable-thread-sanitizer --enable-fuzzing)

This has been reported consistently since 2024-02-23 but unfortunately a reliable test case is not available. I believe the regressing bug is bug 1878380.

```
WARNING: ThreadSanitizer: data race (pid=4580)
  Read of size 8 at 0x7b3800031ac8 by main thread:
    #0 operator bool /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:767:45 (libxul.so+0x6676b2e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #1 mozilla::ThreadedDriver::Shutdown() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:169:7 (libxul.so+0x6676b2e)
    #2 Shutdown /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:325:13 (libxul.so+0x667a0fe) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #3 mozilla::AudioCallbackDriver::Shutdown() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:780:15 (libxul.so+0x667a0fe)
    #4 mozilla::(anonymous namespace)::MediaTrackGraphShutDownRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1844:43 (libxul.so+0x6833f7c) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #5 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:578:16 (libxul.so+0x3207ee2) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #6 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:905:26 (libxul.so+0x31fc6d3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #7 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:728:15 (libxul.so+0x31faf06) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #8 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:514:36 (libxul.so+0x31fb23f) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #9 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:235:37 (libxul.so+0x320b1d7) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #10 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x320b1d7)
    #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x321ff48) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3226714) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #13 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:691:61)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x3225ed0) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #14 nsThreadManager::SpinEventLoopUntilInternal(nsTSubstring<char> const&, nsINestedEventLoopCondition*, mozilla::ShutdownPhase) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:691:8 (libxul.so+0x3225ed0)
    #15 nsThreadManager::SpinEventLoopUntil(nsTSubstring<char> const&, nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:652:10 (libxul.so+0x3225af0) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #16 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x324c685) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #17 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x3ef372c) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #18 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:480:13 (libxul.so+0x9e38b29) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #19 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:12 (libxul.so+0x9e38b29)
    #20 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:641:10 (libxul.so+0x9e496ec) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #21 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:646:10 (libxul.so+0x9e496ec)
    #22 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3061:16 (libxul.so+0x9e496ec)
    #23 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:10 (libxul.so+0x9e38171) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #24 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:452:13 (libxul.so+0x9e38171)
    #25 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:606:13 (libxul.so+0x9e38bf6) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #26 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:641:10 (libxul.so+0x9e397a7) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #27 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:673:8 (libxul.so+0x9e397a7)
    #28 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0x9f0c86e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #29 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x3ee96f3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #30 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x324d664) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #31 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x324c982) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #32 mozilla::AppShutdown::AdvanceShutdownPhaseInternal(mozilla::ShutdownPhase, bool, char16_t const*, nsCOMPtr<nsISupports> const&) /builds/worker/checkouts/gecko/xpcom/base/AppShutdown.cpp:433:21 (libxul.so+0x30eb89c) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #33 mozilla::AppShutdown::AdvanceShutdownPhase(mozilla::ShutdownPhase, char16_t const*, nsCOMPtr<nsISupports> const&) /builds/worker/checkouts/gecko/xpcom/base/AppShutdown.cpp:456:3 (libxul.so+0x30ebb67) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #34 mozilla::ShutdownXPCOM(nsIServiceManager*) /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:602:5 (libxul.so+0x325e36d) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #35 NS_ShutdownXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:568:10 (libxul.so+0x325e2a5) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #36 mozilla::dom::ContentProcess::CleanUp() /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:189:3 (libxul.so+0x75bbb33) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #37 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:651:16 (libxul.so+0x9ca1f21) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #38 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x9cae3e2) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #39 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x15c142) (BuildId: 7bb34e7c087fd9ec364b943150d2c0dffb4efb31)
    #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x15c142)

  Previous write of size 8 at 0x7b3800031ac8 by thread T33:
    #0 swap /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:722:10 (libxul.so+0x322df36) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #1 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:190:10 (libxul.so+0x322df36)
    #2 NS_NewNamedThread<15UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:87:10 (libxul.so+0x66769f5) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #3 mozilla::ThreadedDriver::Start() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:158:17 (libxul.so+0x66769f5)
    #4 Start /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:322:35 (libxul.so+0x667baeb) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #5 mozilla::AudioCallbackDriver::FallbackToSystemClockDriver() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:1293:13 (libxul.so+0x667baeb)
    #6 EnsureFallbackDriver /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:1268:3 (libxul.so+0x66790df) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #7 mozilla::AudioCallbackDriver::Init(nsTString<char> const&) /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:669:9 (libxul.so+0x66790df)
    #8 operator() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:734:3 (libxul.so+0x67200e6) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #9 mozilla::detail::RunnableFunction<mozilla::AudioCallbackDriver::Start()::$_1>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:548:5 (libxul.so+0x67200e6)
    #10 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:257:20 (libxul.so+0x31fe8b3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:341:14 (libxul.so+0x3228f7f) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x322015e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3226714) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x3d5ffbe) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd4878) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd4878)
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd4878)
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x321b9d3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4ba79) (BuildId: ddf1849833e2e367f1d928e6d2b196b075e2ffdf)

  Location is heap block of size 224 at 0x7b3800031a80 allocated by thread T33:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:663:5 (firefox-bin+0xd16ac) (BuildId: 7bb34e7c087fd9ec364b943150d2c0dffb4efb31)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x15e2c8) (BuildId: 7bb34e7c087fd9ec364b943150d2c0dffb4efb31)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x667c617) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #3 MakeRefPtr<mozilla::SystemClockDriver, mozilla::AudioCallbackDriver::FallbackWrapper *, std::nullptr_t, unsigned int &> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:631:15 (libxul.so+0x667c617)
    #4 FallbackWrapper /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:315:13 (libxul.so+0x667c617)
    #5 RefPtr<mozilla::AudioCallbackDriver::FallbackWrapper> mozilla::MakeRefPtr<mozilla::AudioCallbackDriver::FallbackWrapper, mozilla::GraphInterface*, mozilla::AudioCallbackDriver*, unsigned int const&, nsTString<char>&, long&, long&>(mozilla::GraphInterface*&&, mozilla::AudioCallbackDriver*&&, unsigned int const&, nsTString<char>&, long&, long&) /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:631:19 (libxul.so+0x667c617)
    #6 mozilla::AudioCallbackDriver::FallbackToSystemClockDriver() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:1286:7 (libxul.so+0x667ba2c) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #7 EnsureFallbackDriver /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:1268:3 (libxul.so+0x66790df) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #8 mozilla::AudioCallbackDriver::Init(nsTString<char> const&) /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:669:9 (libxul.so+0x66790df)
    #9 operator() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:734:3 (libxul.so+0x67200e6) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #10 mozilla::detail::RunnableFunction<mozilla::AudioCallbackDriver::Start()::$_1>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:548:5 (libxul.so+0x67200e6)
    #11 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:257:20 (libxul.so+0x31fe8b3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #12 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:341:14 (libxul.so+0x3228f7f) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #13 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x322015e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #14 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3226714) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #15 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x3d5ffbe) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #16 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd4878) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #17 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd4878)
    #18 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd4878)
    #19 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x321b9d3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #20 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4ba79) (BuildId: ddf1849833e2e367f1d928e6d2b196b075e2ffdf)

  Thread T33 'CubebOp~tion #1' (tid=4645, running) created by thread T26 at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1020:3 (firefox-bin+0xd328b) (BuildId: 7bb34e7c087fd9ec364b943150d2c0dffb4efb31)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x42cee) (BuildId: ddf1849833e2e367f1d928e6d2b196b075e2ffdf)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x37f84) (BuildId: ddf1849833e2e367f1d928e6d2b196b075e2ffdf)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:620:20 (libxul.so+0x321d177) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:598:22 (libxul.so+0x322522d) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x322df03) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x322821b) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:126:17 (libxul.so+0x322821b)
    #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:379:3 (libxul.so+0x3229c63) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x3229c63)
    #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:75:28 (libxul.so+0x320208e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:121:26 (libxul.so+0x31fd4c6) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #12 Dispatch /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:88:14 (libxul.so+0x6679cb7) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #13 mozilla::AudioCallbackDriver::Start() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:734:3 (libxul.so+0x6679cb7)
    #14 mozilla::ThreadedDriver::RunThread() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:237:19 (libxul.so+0x66772c6) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #15 mozilla::MediaTrackGraphInitThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:140:14 (libxul.so+0x670dd18) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #16 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x322015e) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #17 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3226714) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #18 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x3d5ffbe) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #19 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3cd4878) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #20 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3cd4878)
    #21 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3cd4878)
    #22 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x321b9d3) (BuildId: e36050d9c2d4856ddacc6af76b2246c199d76082)
    #23 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4ba79) (BuildId: ddf1849833e2e367f1d928e6d2b196b075e2ffdf)
```

---

## Comment 1 by twsmith@mozilla.com
*2024-02-26T21:27:37Z*

Fuzzers are also reporting unreliable assertions that I assume are related:

Assertion failure: mLifecycleState <= LIFECYCLE_RUNNING, at /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1608
```
#0 0x7fde5cdf40d5 in mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::MixerCallbackReceiver*) /gecko/dom/media/MediaTrackGraph.cpp:1608:3
#1 0x7fde5ca47274 in mozilla::GraphRunner::Run() /gecko/dom/media/GraphRunner.cpp:141:32
#2 0x7fde54bc5116 in nsThread::ProcessNextEvent(bool, bool*) /gecko/xpcom/threads/nsThread.cpp:1193:16
#3 0x7fde54bd2a6a in NS_ProcessNextEvent(nsIThread*, bool) /gecko/xpcom/threads/nsThreadUtils.cpp:480:10
#4 0x7fde5688de91 in mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /gecko/ipc/glue/MessagePump.cpp:300:20
#5 0x7fde566ab6ba in RunInternal /gecko/ipc/chromium/src/base/message_loop.cc:370:10
#6 0x7fde566ab6ba in RunHandler /gecko/ipc/chromium/src/base/message_loop.cc:363:3
#7 0x7fde566ab6ba in MessageLoop::Run() /gecko/ipc/chromium/src/base/message_loop.cc:345:3
#8 0x7fde54bbb930 in nsThread::ThreadFunc(void*) /gecko/xpcom/threads/nsThread.cpp:370:10
#9 0x7fde7ceeb11f in _pt_root /gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5
#10 0x556423f6db4a in asan_thread_start(void*) /builds/worker/fetches/llvm-project/compiler-rt/lib/asan/asan_interceptors.cpp:225:31
#11 0x7fde7d65eac2 in start_thread nptl/pthread_create.c:442:8
#12 0x7fde7d6efa03 in __clone misc/../sysdeps/unix/sysv/linux/x86_64/clone.S:100
```

Assertion failure: mThreadState == ThreadState::Wait, at /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:68
```
#0 0x7fed65ebe2f0 in mozilla::GraphRunner::OneIteration(long, long, mozilla::MixerCallbackReceiver*) /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:68:3
#1 0x7fed660c6ae9 in OneIteration /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1578:26
#2 0x7fed660c6ae9 in non-virtual thunk to mozilla::MediaTrackGraphImpl::OneIteration(long, long, mozilla::MixerCallbackReceiver*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp
#3 0x7fed65f7221d in mozilla::AudioCallbackDriver::FallbackWrapper::OneIteration(long, long, mozilla::MixerCallbackReceiver*) /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:363:17
#4 0x7fed65eb51ad in mozilla::ThreadedDriver::RunThread() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:225:18
#5 0x7fed65f76811 in mozilla::MediaTrackGraphInitThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:140:14
#6 0x7fed6226dc11 in nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16
#7 0x7fed62274bed in NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10
#8 0x7fed62f587ee in mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20
#9 0x7fed62e6d9e1 in RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3
#10 0x7fed62e6d9e1 in MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3
#11 0x7fed62268ee3 in nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10
#12 0x7fed7651f66f in _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5
#13 0x7fed76dc9ac2 in start_thread nptl/pthread_create.c:442:8
#14 0x7fed76e5aa03 in __clone misc/../sysdeps/unix/sysv/linux/x86_64/clone.S:100
```

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2024-02-26T21:42:38Z*

Set release status flags based on info from the regressing bug 1878380

:pehrsons, since you are the author of the regressor, bug 1878380, could you take a look? Also, could you set the severity field?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#needinfo_regression_author.py).

---

## Comment 3 by dveditz@mozilla.com
*2024-02-28T22:37:26Z*

This is a shutdown race in the child process, which mccr8 says won't happen in a release build. He suggests that the TSAN builds could skip this like Release does because it doesn't care about measuring leaks, and then we won't report this kind of shutdown race. (ASAN builds will still want to check the full shutdown)

---

## Comment 4 by apehrson@mozilla.com
*2024-03-05T14:17:13Z*

The fix in bug 1882783 could help here.

---

## Comment 5 by ryanvm@gmail.com
*2024-03-06T21:28:24Z*

Tyson, can you please see if this reproduces on m-c tip now that bug 1882783 has landed there?

---

## Comment 6 by twsmith@mozilla.com
*2024-03-06T21:39:54Z*

Since I can't reproduce it consistently we will need to wait for the fuzzers to cycle with a build containing the patch. I will update the bug once that happens (later today or tomorrow morning). Since this is being reported fairly regularly it should be clear if it is fixed.

---

## Comment 7 by twsmith@mozilla.com
*2024-03-07T02:52:36Z*

No reports new reports since the cycle. This includes the additional assertions in comment 1.

---
