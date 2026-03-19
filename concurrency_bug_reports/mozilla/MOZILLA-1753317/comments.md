# Comments for MOZILLA-1753317

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-02-02T23:13:42Z*

**Filed by:** imoraru [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=366499815&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/bhsMXRyhSsGoCtR0umaXjQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-02-02T21:17:16.824Z] 21:17:16     INFO - TEST-START | /html/canvas/offscreen/fill-and-stroke-styles/2d.fillStyle.parse.hex6.html
[task 2022-02-02T21:17:16.841Z] 21:17:16     INFO - Closing window b27b1b4b-ec62-4397-84c5-c750c1f7901c
[task 2022-02-02T21:17:17.795Z] 21:17:17     INFO - PID 6289 | ==================
[task 2022-02-02T21:17:17.799Z] 21:17:17     INFO - PID 6289 | WARNING: ThreadSanitizer: data race (pid=6718)
[task 2022-02-02T21:17:17.799Z] 21:17:17     INFO - PID 6289 |   Write of size 4 at 0x7f4263cd6850 by main thread:
[task 2022-02-02T21:17:17.799Z] 21:17:17     INFO - PID 6289 |     #0 nsCCUncollectableMarker::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/dom/base/nsCCUncollectableMarker.cpp (libxul.so+0x2a62016)
[task 2022-02-02T21:17:17.799Z] 21:17:17     INFO - PID 6289 |     #1 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0xf05417)
[task 2022-02-02T21:17:17.799Z] 21:17:17     INFO - PID 6289 |     #2 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:292:19 (libxul.so+0xf085c6)
[task 2022-02-02T21:17:17.802Z] 21:17:17     INFO - PID 6289 |     #3 XPCJSRuntime::PrepareForForgetSkippable() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSRuntime.cpp:744:10 (libxul.so+0x1f85683)
[task 2022-02-02T21:17:17.803Z] 21:17:17     INFO - PID 6289 |     #4 ForgetSkippable /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:2637:19 (libxul.so+0xec8c0c)
[task 2022-02-02T21:17:17.803Z] 21:17:17     INFO - PID 6289 |     #5 nsCycleCollector_forgetSkippable(js::SliceBudget&, bool, bool) /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:3856:21 (libxul.so+0xec8c0c)
[task 2022-02-02T21:17:17.804Z] 21:17:17     INFO - PID 6289 |     #6 FireForgetSkippable(bool, mozilla::TimeStamp) /builds/worker/checkouts/gecko/dom/base/nsJSEnvironment.cpp:1100:3 (libxul.so+0x2ae98cf)
[task 2022-02-02T21:17:17.805Z] 21:17:17     INFO - PID 6289 |     #7 mozilla::CCGCScheduler::CCRunnerFired(mozilla::TimeStamp) /builds/worker/checkouts/gecko/dom/base/nsJSEnvironment.cpp:1541:9 (libxul.so+0x2ae9e4d)
[task 2022-02-02T21:17:17.805Z] 21:17:17     INFO - PID 6289 |     #8 std::_Function_handler<bool (mozilla::TimeStamp), bool (*)(mozilla::TimeStamp)>::_M_invoke(std::_Any_data const&, mozilla::TimeStamp&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x221478e)
[task 2022-02-02T21:17:17.808Z] 21:17:17     INFO - PID 6289 |     #9 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0xf85021)
[task 2022-02-02T21:17:17.816Z] 21:17:17     INFO - PID 6289 |     #10 mozilla::IdleTaskRunner::Run() /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:124:14 (libxul.so+0xf85021)
[task 2022-02-02T21:17:17.816Z] 21:17:17     INFO - PID 6289 |     #11 mozilla::IdleTaskRunnerTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:45:15 (libxul.so+0xf85a66)
[task 2022-02-02T21:17:17.816Z] 21:17:17     INFO - PID 6289 |     #12 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf9746d)
[task 2022-02-02T21:17:17.816Z] 21:17:17     INFO - PID 6289 |     #13 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:648:15 (libxul.so+0xf95ce8)
[task 2022-02-02T21:17:17.816Z] 21:17:17     INFO - PID 6289 |     #14 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf95e22)
[task 2022-02-02T21:17:17.817Z] 21:17:17     INFO - PID 6289 |     #15 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.817Z] 21:17:17     INFO - PID 6289 |     #16 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.817Z] 21:17:17     INFO - PID 6289 |     #17 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa9e13)
[task 2022-02-02T21:17:17.818Z] 21:17:17     INFO - PID 6289 |     #18 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb0a52)
[task 2022-02-02T21:17:17.819Z] 21:17:17     INFO - PID 6289 |     #19 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192410d)
[task 2022-02-02T21:17:17.819Z] 21:17:17     INFO - PID 6289 |     #20 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf9746d)
[task 2022-02-02T21:17:17.819Z] 21:17:17     INFO - PID 6289 |     #21 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf95b46)
[task 2022-02-02T21:17:17.819Z] 21:17:17     INFO - PID 6289 |     #22 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf95e22)
[task 2022-02-02T21:17:17.819Z] 21:17:17     INFO - PID 6289 |     #23 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.820Z] 21:17:17     INFO - PID 6289 |     #24 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.821Z] 21:17:17     INFO - PID 6289 |     #25 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa9e13)
[task 2022-02-02T21:17:17.822Z] 21:17:17     INFO - PID 6289 |     #26 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb0a52)
[task 2022-02-02T21:17:17.823Z] 21:17:17     INFO - PID 6289 |     #27 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192410d)
[task 2022-02-02T21:17:17.824Z] 21:17:17     INFO - PID 6289 |     #28 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf9746d)
[task 2022-02-02T21:17:17.825Z] 21:17:17     INFO - PID 6289 |     #29 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf95b46)
[task 2022-02-02T21:17:17.826Z] 21:17:17     INFO - PID 6289 |     #30 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf95e22)
[task 2022-02-02T21:17:17.827Z] 21:17:17     INFO - PID 6289 |     #31 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.828Z] 21:17:17     INFO - PID 6289 |     #32 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.829Z] 21:17:17     INFO - PID 6289 |     #33 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa9e13)
[task 2022-02-02T21:17:17.829Z] 21:17:17     INFO - PID 6289 |     #34 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb0a52)
[task 2022-02-02T21:17:17.830Z] 21:17:17     INFO - PID 6289 |     #35 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192410d)
[task 2022-02-02T21:17:17.831Z] 21:17:17     INFO - PID 6289 |     #36 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x1924bbb)
[task 2022-02-02T21:17:17.832Z] 21:17:17     INFO - PID 6289 |     #37 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.832Z] 21:17:17     INFO - PID 6289 |     #38 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.833Z] 21:17:17     INFO - PID 6289 |     #39 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.834Z] 21:17:17     INFO - PID 6289 |     #40 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5119526)
[task 2022-02-02T21:17:17.835Z] 21:17:17     INFO - PID 6289 |     #41 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:878:20 (libxul.so+0x7189f59)
[task 2022-02-02T21:17:17.836Z] 21:17:17     INFO - PID 6289 |     #42 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x1924b6d)
[task 2022-02-02T21:17:17.837Z] 21:17:17     INFO - PID 6289 |     #43 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.838Z] 21:17:17     INFO - PID 6289 |     #44 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.839Z] 21:17:17     INFO - PID 6289 |     #45 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.839Z] 21:17:17     INFO - PID 6289 |     #46 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:715:34 (libxul.so+0x7189c9a)
[task 2022-02-02T21:17:17.840Z] 21:17:17     INFO - PID 6289 |     #47 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x7191a92)
[task 2022-02-02T21:17:17.841Z] 21:17:17     INFO - PID 6289 |     #48 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xcf2a8)
[task 2022-02-02T21:17:17.842Z] 21:17:17     INFO - PID 6289 |     #49 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:327:18 (firefox+0xcf2a8)
[task 2022-02-02T21:17:17.843Z] 21:17:17     INFO - PID 6289 |   Previous read of size 4 at 0x7f4263cd6850 by thread T19:
[task 2022-02-02T21:17:17.844Z] 21:17:17     INFO - PID 6289 |     [failed to restore the stack]
[task 2022-02-02T21:17:17.846Z] 21:17:17     INFO - PID 6289 |   Location is global 'nsCCUncollectableMarker::sGeneration' of size 4 at 0x7f4263cd6850 (libxul.so+0x00000c542850)
[task 2022-02-02T21:17:17.846Z] 21:17:17     INFO - PID 6289 |   Thread T19 'DOM Worker' (tid=6943, running) created by main thread at:
[task 2022-02-02T21:17:17.847Z] 21:17:17     INFO - PID 6289 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:977:3 (firefox+0x5916d)
[task 2022-02-02T21:17:17.848Z] 21:17:17     INFO - PID 6289 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c1a5)
[task 2022-02-02T21:17:17.849Z] 21:17:17     INFO - PID 6289 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30cf5)
[task 2022-02-02T21:17:17.850Z] 21:17:17     INFO - PID 6289 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:627:18 (libxul.so+0xfa7775)
[task 2022-02-02T21:17:17.851Z] 21:17:17     INFO - PID 6289 |     #4 mozilla::dom::WorkerThread::Create(mozilla::dom::WorkerThreadFriendKey const&) /builds/worker/checkouts/gecko/dom/workers/WorkerThread.cpp:102:7 (libxul.so+0x4d4c6b1)
[task 2022-02-02T21:17:17.852Z] 21:17:17     INFO - PID 6289 |     #5 mozilla::dom::workerinternals::RuntimeService::ScheduleWorker(mozilla::dom::WorkerPrivate&) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1326:14 (libxul.so+0x4d02be9)
[task 2022-02-02T21:17:17.853Z] 21:17:17     INFO - PID 6289 |     #6 mozilla::dom::workerinternals::RuntimeService::RegisterWorker(mozilla::dom::WorkerPrivate&) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1193:19 (libxul.so+0x4d01f9a)
[task 2022-02-02T21:17:17.854Z] 21:17:17     INFO - PID 6289 |     #7 mozilla::dom::WorkerPrivate::Constructor(JSContext*, nsTSubstring<char16_t> const&, bool, mozilla::dom::WorkerKind, nsTSubstring<char16_t> const&, nsTSubstring<char> const&, mozilla::dom::WorkerLoadInfo*, mozilla::ErrorResult&, nsTString<char16_t>) /builds/worker/checkouts/gecko/dom/workers/WorkerPrivate.cpp:2524:24 (libxul.so+0x4d30f74)
[task 2022-02-02T21:17:17.855Z] 21:17:17     INFO - PID 6289 |     #8 mozilla::dom::Worker::Constructor(mozilla::dom::GlobalObject const&, nsTSubstring<char16_t> const&, mozilla::dom::WorkerOptions const&, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/workers/Worker.cpp:44:41 (libxul.so+0x4d091ce)
[task 2022-02-02T21:17:17.855Z] 21:17:17     INFO - PID 6289 |     #9 mozilla::dom::Worker_Binding::_constructor(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/WorkerBinding.cpp:1107:52 (libxul.so+0x357d61d)
[task 2022-02-02T21:17:17.857Z] 21:17:17     INFO - PID 6289 |     #10 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72c749c)
[task 2022-02-02T21:17:17.857Z] 21:17:17     INFO - PID 6289 |     #11 CallJSNativeConstructor /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:441:8 (libxul.so+0x72c749c)
[task 2022-02-02T21:17:17.858Z] 21:17:17     INFO - PID 6289 |     #12 InternalConstruct(JSContext*, js::AnyConstructArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:636:10 (libxul.so+0x72c749c)
[task 2022-02-02T21:17:17.859Z] 21:17:17     INFO - PID 6289 |     #13 ConstructFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:663:10 (libxul.so+0x72bb7f1)
[task 2022-02-02T21:17:17.860Z] 21:17:17     INFO - PID 6289 |     #14 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3299:16 (libxul.so+0x72bb7f1)
[task 2022-02-02T21:17:17.861Z] 21:17:17     INFO - PID 6289 |     #15 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x72aee86)
[task 2022-02-02T21:17:17.862Z] 21:17:17     INFO - PID 6289 |     #16 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:767:13 (libxul.so+0x72c7d73)
[task 2022-02-02T21:17:17.862Z] 21:17:17     INFO - PID 6289 |     #17 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:799:10 (libxul.so+0x72c7f72)
[task 2022-02-02T21:17:17.863Z] 21:17:17     INFO - PID 6289 |     #18 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:515:10 (libxul.so+0x74174ce)
[task 2022-02-02T21:17:17.864Z] 21:17:17     INFO - PID 6289 |     #19 JS_ExecuteScript(JSContext*, JS::Handle<JSScript*>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:539:10 (libxul.so+0x7417680)
[task 2022-02-02T21:17:17.865Z] 21:17:17     INFO - PID 6289 |     #20 mozilla::dom::JSExecutionContext::ExecScript() /builds/worker/checkouts/gecko/dom/base/JSExecutionContext.cpp:296:8 (libxul.so+0x29d6e1b)
[task 2022-02-02T21:17:17.866Z] 21:17:17     INFO - PID 6289 |     #21 ExecuteCompiledScript /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2311:16 (libxul.so+0x4f46376)
[task 2022-02-02T21:17:17.867Z] 21:17:17     INFO - PID 6289 |     #22 mozilla::dom::ScriptLoader::EvaluateScript(nsIGlobalObject*, mozilla::dom::ScriptLoadRequest*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2499:10 (libxul.so+0x4f46376)
[task 2022-02-02T21:17:17.876Z] 21:17:17     INFO - PID 6289 |     #23 mozilla::dom::ScriptLoader::EvaluateScriptElement(mozilla::dom::ScriptLoadRequest*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2371:10 (libxul.so+0x4f4534d)
[task 2022-02-02T21:17:17.877Z] 21:17:17     INFO - PID 6289 |     #24 mozilla::dom::ScriptLoader::ProcessRequest(mozilla::dom::ScriptLoadRequest*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2046:10 (libxul.so+0x4f42206)
[task 2022-02-02T21:17:17.878Z] 21:17:17     INFO - PID 6289 |     #25 mozilla::dom::ScriptLoader::ProcessInlineScript(nsIScriptElement*, mozilla::dom::ScriptKind) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:1499:10 (libxul.so+0x4f406df)
[task 2022-02-02T21:17:17.879Z] 21:17:17     INFO - PID 6289 |     #26 mozilla::dom::ScriptLoader::ProcessScriptElement(nsIScriptElement*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:1214:10 (libxul.so+0x4f33a71)
[task 2022-02-02T21:17:17.880Z] 21:17:17     INFO - PID 6289 |     #27 mozilla::dom::ScriptElement::MaybeProcessScript() /builds/worker/checkouts/gecko/dom/script/ScriptElement.cpp:118:18 (libxul.so+0x4f33595)
[task 2022-02-02T21:17:17.881Z] 21:17:17     INFO - PID 6289 |     #28 AttemptToExecute /builds/worker/workspace/obj-build/dist/include/nsIScriptElement.h:211:18 (libxul.so+0x220e664)
[task 2022-02-02T21:17:17.881Z] 21:17:17     INFO - PID 6289 |     #29 nsHtml5TreeOpExecutor::RunScript(nsIContent*) /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOpExecutor.cpp:900:22 (libxul.so+0x220e664)
[task 2022-02-02T21:17:17.882Z] 21:17:17     INFO - PID 6289 |     #30 nsHtml5TreeOpExecutor::RunFlushLoop() /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOpExecutor.cpp:693:7 (libxul.so+0x220c4a0)
[task 2022-02-02T21:17:17.883Z] 21:17:17     INFO - PID 6289 |     #31 nsHtml5ExecutorReflusher::Run() /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOpExecutor.cpp:78:16 (libxul.so+0x2212edb)
[task 2022-02-02T21:17:17.884Z] 21:17:17     INFO - PID 6289 |     #32 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:140:20 (libxul.so+0xf8dc8f)
[task 2022-02-02T21:17:17.884Z] 21:17:17     INFO - PID 6289 |     #33 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:467:16 (libxul.so+0xfbbfe7)
[task 2022-02-02T21:17:17.885Z] 21:17:17     INFO - PID 6289 |     #34 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf9746d)
[task 2022-02-02T21:17:17.886Z] 21:17:17     INFO - PID 6289 |     #35 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf95b46)
[task 2022-02-02T21:17:17.887Z] 21:17:17     INFO - PID 6289 |     #36 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf95e22)
[task 2022-02-02T21:17:17.888Z] 21:17:17     INFO - PID 6289 |     #37 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.893Z] 21:17:17     INFO - PID 6289 |     #38 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfbeff7)
[task 2022-02-02T21:17:17.894Z] 21:17:17     INFO - PID 6289 |     #39 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfa9e13)
[task 2022-02-02T21:17:17.894Z] 21:17:17     INFO - PID 6289 |     #40 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb0a52)
[task 2022-02-02T21:17:17.895Z] 21:17:17     INFO - PID 6289 |     #41 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192410d)
[task 2022-02-02T21:17:17.896Z] 21:17:17     INFO - PID 6289 |     #42 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x1924bbb)
[task 2022-02-02T21:17:17.896Z] 21:17:17     INFO - PID 6289 |     #43 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.897Z] 21:17:17     INFO - PID 6289 |     #44 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.898Z] 21:17:17     INFO - PID 6289 |     #45 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.898Z] 21:17:17     INFO - PID 6289 |     #46 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5119526)
[task 2022-02-02T21:17:17.899Z] 21:17:17     INFO - PID 6289 |     #47 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:878:20 (libxul.so+0x7189f59)
[task 2022-02-02T21:17:17.900Z] 21:17:17     INFO - PID 6289 |     #48 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x1924b6d)
[task 2022-02-02T21:17:17.900Z] 21:17:17     INFO - PID 6289 |     #49 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.901Z] 21:17:17     INFO - PID 6289 |     #50 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.902Z] 21:17:17     INFO - PID 6289 |     #51 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a23cc)
[task 2022-02-02T21:17:17.902Z] 21:17:17     INFO - PID 6289 |     #52 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:715:34 (libxul.so+0x7189c9a)
[task 2022-02-02T21:17:17.903Z] 21:17:17     INFO - PID 6289 |     #53 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x7191a92)
[task 2022-02-02T21:17:17.904Z] 21:17:17     INFO - PID 6289 |     #54 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xcf2a8)
[task 2022-02-02T21:17:17.904Z] 21:17:17     INFO - PID 6289 |     #55 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:327:18 (firefox+0xcf2a8)
[task 2022-02-02T21:17:17.905Z] 21:17:17     INFO - PID 6289 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/base/nsCCUncollectableMarker.cpp in nsCCUncollectableMarker::Observe(nsISupports*, char const*, char16_t const*)
[task 2022-02-02T21:17:17.906Z] 21:17:17     INFO - PID 6289 | ==================
[task 2022-02-02T21:17:18.055Z] 21:17:18     INFO - PID 6289 | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2022-02-02T21:17:18.384Z] 21:17:18     INFO - PID 6289 | 1643836638382	Marionette	INFO	Stopped listening on port 54159
[task 2022-02-02T21:17:18.782Z] 21:17:18     INFO - PID 6289 | JavaScript error: resource://gre/modules/URLQueryStrippingListService.jsm, line 90: TypeError: can't access property "removeEventListener", Services.cpmm.sharedData is null
[task 2022-02-02T21:17:18.850Z] 21:17:18     INFO - PID 6289 | JavaScript error: chrome://remote/content/marionette/cert.js, line 55: NS_ERROR_NOT_AVAILABLE: Component returned failure code: 0x80040111 (NS_ERROR_NOT_AVAILABLE) [nsICertOverrideService.setDisableAllSecurityChecksAndLetAttackersInterceptMyData]
[task 2022-02-02T21:17:18.904Z] 21:17:18     INFO - IOError on command, setting status to CRASH
[task 2022-02-02T21:17:18.908Z] 21:17:18     INFO - TEST-UNEXPECTED-CRASH | /html/canvas/offscreen/fill-and-stroke-styles/2d.fillStyle.parse.hex6.html | expected OK
[task 2022-02-02T21:17:18.909Z] 21:17:18     INFO - TEST-INFO took 2085ms
[task 2022-02-02T21:17:19.059Z] 21:17:19     INFO - PID 6289 | ###!!! [Parent][PCompositorManagerParent] Error: RunMessage(msgname=PCompositorBridge::Msg___delete__) Channel closing: too late to send/recv, messages will be lost
[task 2022-02-02T21:17:19.066Z] 21:17:19     INFO - PID 6289 | ###!!! [Parent][PCompositorManagerParent] Error: RunMessage(msgname=PCompositorBridge::Msg___delete__) Channel closing: too late to send/recv, messages will be lost
[task 2022-02-02T21:17:19.073Z] 21:17:19     INFO - PID 6289 | ###!!! [Parent][PCompositorManagerParent] Error: RunMessage(msgname=PCompositorBridge::Msg___delete__) Channel closing: too late to send/recv, messages will be lost
[task 2022-02-02T21:17:23.566Z] 21:17:23     INFO - Browser exited with return code 0
[task 2022-02-02T21:17:23.570Z] 21:17:23     INFO - Closing logging queue
[task 2022-02-02T21:17:23.570Z] 21:17:23     INFO - queue closed
[task 2022-02-02T21:17:23.618Z] 21:17:23     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2022-02-02T21:17:23.619Z] 21:17:23     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox --marionette about:blank -profile /tmp/tmpa5zmn1p9
[task 2022-02-02T21:17:23.633Z] 21:17:23     INFO - PID 6860 | 1643835999762	Marionette	INFO	Marionette enabled
[task 2022-02-02T21:17:23.634Z] 21:17:23     INFO - PID 6860 | console.warn: SearchSettings: "get: No settings file exists, new profile?" (new NotFoundError("Could not open the file at /tmp/tmpfqz8pyrp/search.json.mozlz4", (void 0)))
[task 2022-02-02T21:17:23.635Z] 21:17:23     INFO - PID 6860 | 1643836039864	Marionette	INFO	Listening on port 54597
[task 2022-02-02T21:17:23.636Z] 21:17:23     INFO - PID 6860 | 1643836389909	addons.xpi	ERROR	System addon update list error Error: Failed downloading XML, status: 0, reason: error
[task 2022-02-02T21:17:23.637Z] 21:17:23     INFO - Starting runner
[task 2022-02-02T21:17:26.631Z] 21:17:26     INFO - TEST-START | /html/canvas/offscreen/fill-and-stroke-styles/2d.fillStyle.parse.hex6.worker.html
```

---

## Comment 1 by aryx.bugmail@gmx-topmail.de
*2022-02-03T08:54:19Z*

Fixed by backout: https://hg.mozilla.org/integration/autoland/rev/5fb00105f1555d4f585ffb3c9b9e6abf5c403b30

---
