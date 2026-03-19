# Comments for MOZILLA-1853971

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-09-19T17:23:11Z*

**Filed by:** csabou [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=429694001&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Gt82BfBmTVixhu6aMeh3cQ/runs/0/artifacts/public/logs/live_backing.log
**Reftest URL:** https://hg.mozilla.org/mozilla-central/raw-file/tip/layout/tools/reftest/reftest-analyzer.xhtml#logurl=https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Gt82BfBmTVixhu6aMeh3cQ/runs/0/artifacts/public/logs/live_backing.log&only_show_unexpected=1

---
```
[task 2023-09-19T16:57:46.508Z] 16:57:46     INFO - REFTEST TEST-PASS | layout/reftests/scrolling/scrollbars-area-in-iframe.html == layout/reftests/scrolling/scrollbars-area-in-iframe-ref.html | image comparison, max difference: 0, number of differing pixels: 0
[task 2023-09-19T16:57:46.511Z] 16:57:46     INFO - REFTEST TEST-END | layout/reftests/scrolling/scrollbars-area-in-iframe.html == layout/reftests/scrolling/scrollbars-area-in-iframe-ref.html
[task 2023-09-19T16:57:46.666Z] 16:57:46     INFO - REFTEST INFO | Slowest test took 5125ms (file:///builds/worker/workspace/build/tests/reftest/tests/layout/reftests/scrolling/iframe-scrolling-attr-2.html)
[task 2023-09-19T16:57:46.669Z] 16:57:46     INFO - REFTEST INFO | Total canvas count = 2
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO - ==================
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO - WARNING: ThreadSanitizer: data race (pid=2134)
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO -   Read of size 8 at 0x7b44002be230 by thread T20:
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO -     #0 isInList /builds/worker/workspace/obj-build/dist/include/mozilla/LinkedList.h:290:12 (libxul.so+0x3fb94c5) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO -     #1 ~LinkedListElement /builds/worker/workspace/obj-build/dist/include/mozilla/LinkedList.h:199:25 (libxul.so+0x3fb94c5)
[task 2023-09-19T16:57:47.371Z] 16:57:47     INFO -     #2 AsyncScriptCompileTask::~AsyncScriptCompileTask() /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:83:3 (libxul.so+0x3fb94c5)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #3 AsyncScriptCompileTask::~AsyncScriptCompileTask() /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:79:29 (libxul.so+0x3fb95b5) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #4 Release /builds/worker/checkouts/gecko/xpcom/threads/TaskController.h:136:3 (libxul.so+0x3381101) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #5 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:54:40 (libxul.so+0x3381101)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #6 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:420:36 (libxul.so+0x3381101)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #7 assign_assuming_AddRef /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:73:7 (libxul.so+0x3381101)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #8 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:188:5 (libxul.so+0x3381101)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #9 mozilla::TaskController::RunPoolThread() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:397:16 (libxul.so+0x3381101)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #10 mozilla::ThreadFuncPoolThread(void*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:206:26 (libxul.so+0x33805de) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #11 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4b3b9) (BuildId: f3fde12da095e59f81d7c86d7e2ccaee923d7a4f)
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -   Previous write of size 8 at 0x7b44002be230 by main thread:
[task 2023-09-19T16:57:47.372Z] 16:57:47     INFO -     #0 remove /builds/worker/workspace/obj-build/dist/include/mozilla/LinkedList.h:244:18 (libxul.so+0x3fb94dd) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.373Z] 16:57:47     INFO -     #1 ~LinkedListElement /builds/worker/workspace/obj-build/dist/include/mozilla/LinkedList.h:200:7 (libxul.so+0x3fb94dd)
[task 2023-09-19T16:57:47.373Z] 16:57:47     INFO -     #2 AsyncScriptCompileTask::~AsyncScriptCompileTask() /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:83:3 (libxul.so+0x3fb94dd)
[task 2023-09-19T16:57:47.377Z] 16:57:47     INFO -     #3 AsyncScriptCompileTask::~AsyncScriptCompileTask() /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:79:29 (libxul.so+0x3fb95b5) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.378Z] 16:57:47     INFO -     #4 Release /builds/worker/workspace/obj-build/dist/include/mozilla/TaskController.h:136:3 (libxul.so+0x3fa1b83) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.379Z] 16:57:47     INFO -     #5 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:54:40 (libxul.so+0x3fa1b83)
[task 2023-09-19T16:57:47.380Z] 16:57:47     INFO -     #6 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:420:36 (libxul.so+0x3fa1b83)
[task 2023-09-19T16:57:47.382Z] 16:57:47     INFO -     #7 assign_assuming_AddRef /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:73:7 (libxul.so+0x3fa1b83)
[task 2023-09-19T16:57:47.384Z] 16:57:47     INFO -     #8 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:188:5 (libxul.so+0x3fa1b83)
[task 2023-09-19T16:57:47.387Z] 16:57:47     INFO -     #9 AsyncScriptCompilationCompleteTask::Run() /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:369:16 (libxul.so+0x3fa1b83)
[task 2023-09-19T16:57:47.389Z] 16:57:47     INFO -     #10 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3383e33) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.392Z] 16:57:47     INFO -     #11 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3382576) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.394Z] 16:57:47     INFO -     #12 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x338296f) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.396Z] 16:57:47     INFO -     #13 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:221:37 (libxul.so+0x3390467) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.397Z] 16:57:47     INFO -     #14 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3390467)
[task 2023-09-19T16:57:47.399Z] 16:57:47     INFO -     #15 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x33a603a) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.402Z] 16:57:47     INFO -     #16 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x33ac5c6) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.404Z] 16:57:47     INFO -     #17 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:655:61)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x33abe70) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.407Z] 16:57:47     INFO -     #18 nsThreadManager::SpinEventLoopUntilInternal(nsTSubstring<char> const&, nsINestedEventLoopCondition*, mozilla::ShutdownPhase) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:655:8 (libxul.so+0x33abe70)
[task 2023-09-19T16:57:47.409Z] 16:57:47     INFO -     #19 nsThreadManager::SpinEventLoopUntil(nsTSubstring<char> const&, nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:616:10 (libxul.so+0x33abaa0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.411Z] 16:57:47     INFO -     #20 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x33d2c35) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.414Z] 16:57:47     INFO -     #21 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x40200e0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.416Z] 16:57:47     INFO -     #22 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xa0ec959) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.418Z] 16:57:47     INFO -     #23 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xa0ec959)
[task 2023-09-19T16:57:47.420Z] 16:57:47     INFO -     #24 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0fd27b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.422Z] 16:57:47     INFO -     #25 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.424Z] 16:57:47     INFO -     #26 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3396:16 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.426Z] 16:57:47     INFO -     #27 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.427Z] 16:57:47     INFO -     #28 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.429Z] 16:57:47     INFO -     #29 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.430Z] 16:57:47     INFO -     #30 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.431Z] 16:57:47     INFO -     #31 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.433Z] 16:57:47     INFO -     #32 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0xa18d603) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.435Z] 16:57:47     INFO -     #33 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x4016024) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.436Z] 16:57:47     INFO -     #34 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x33d3be7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.437Z] 16:57:47     INFO -     #35 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x33d2f32) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.439Z] 16:57:47     INFO -     #36 nsAppStartup::Quit(unsigned int, int, bool*) /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:440:21 (libxul.so+0x9e1e42b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.446Z] 16:57:47     INFO -     #37 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x33d2c35) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.448Z] 16:57:47     INFO -     #38 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x40200e0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.449Z] 16:57:47     INFO -     #39 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xa0ec959) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.451Z] 16:57:47     INFO -     #40 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xa0ec959)
[task 2023-09-19T16:57:47.468Z] 16:57:47     INFO -     #41 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0fd27b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.471Z] 16:57:47     INFO -     #42 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.473Z] 16:57:47     INFO -     #43 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3396:16 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.475Z] 16:57:47     INFO -     #44 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.476Z] 16:57:47     INFO -     #45 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.478Z] 16:57:47     INFO -     #46 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.487Z] 16:57:47     INFO -     #47 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.489Z] 16:57:47     INFO -     #48 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.490Z] 16:57:47     INFO -     #49 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0xa18d603) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.491Z] 16:57:47     INFO -     #50 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x4016024) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.492Z] 16:57:47     INFO -     #51 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x33d3be7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.493Z] 16:57:47     INFO -     #52 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x33d2f32) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.494Z] 16:57:47     INFO -     #53 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3383e33) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.496Z] 16:57:47     INFO -     #54 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3382576) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.497Z] 16:57:47     INFO -     #55 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x338296f) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.498Z] 16:57:47     INFO -     #56 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x3390414) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.499Z] 16:57:47     INFO -     #57 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3390414)
[task 2023-09-19T16:57:47.500Z] 16:57:47     INFO -     #58 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x33a603a) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.501Z] 16:57:47     INFO -     #59 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x33ac5c6) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.503Z] 16:57:47     INFO -     #60 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x3ea248e) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.504Z] 16:57:47     INFO -     #61 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3e1c648) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.507Z] 16:57:47     INFO -     #62 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3e1c648)
[task 2023-09-19T16:57:47.508Z] 16:57:47     INFO -     #63 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3e1c648)
[task 2023-09-19T16:57:47.509Z] 16:57:47     INFO -     #64 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7c92973) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.510Z] 16:57:47     INFO -     #65 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x9e1df12) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.511Z] 16:57:47     INFO -     #66 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5683:22 (libxul.so+0x9f6ec4c) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.512Z] 16:57:47     INFO -     #67 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5884:8 (libxul.so+0x9f6f84e) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.515Z] 16:57:47     INFO -     #68 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5940:21 (libxul.so+0x9f6ff21) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.516Z] 16:57:47     INFO -     #69 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x9f7edb2) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.517Z] 16:57:47     INFO -     #70 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x134c8e) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.519Z] 16:57:47     INFO -     #71 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x134c8e)
[task 2023-09-19T16:57:47.520Z] 16:57:47     INFO -   Location is heap block of size 304 at 0x7b44002be1c0 allocated by main thread:
[task 2023-09-19T16:57:47.521Z] 16:57:47     INFO -     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:692:5 (firefox-bin+0xaa41c) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.523Z] 16:57:47     INFO -     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x136c98) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.524Z] 16:57:47     INFO -     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x3fa1105) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.525Z] 16:57:47     INFO -     #3 AsyncScriptCompiler::StartOffThreadCompile(JS::SourceText<mozilla::Utf8Unit>&&) /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:350:7 (libxul.so+0x3fa1105)
[task 2023-09-19T16:57:47.527Z] 16:57:47     INFO -     #4 AsyncScriptCompiler::StartCompile(JSContext*) /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:331:10 (libxul.so+0x3fa0ffa) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.531Z] 16:57:47     INFO -     #5 AsyncScriptCompiler::OnStreamComplete(nsIIncrementalStreamLoader*, nsISupports*, nsresult, unsigned int, unsigned char const*) /builds/worker/checkouts/gecko/js/xpconnect/loader/ChromeScriptLoader.cpp:455:8 (libxul.so+0x3fa23fd) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.532Z] 16:57:47     INFO -     #6 nsIncrementalStreamLoader::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsIncrementalStreamLoader.cpp:82:20 (libxul.so+0x35739ff) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.534Z] 16:57:47     INFO -     #7 nsJARChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/modules/libjar/nsJARChannel.cpp:1276:16 (libxul.so+0x4047ef7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.535Z] 16:57:47     INFO -     #8 non-virtual thunk to nsJARChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/modules/libjar/nsJARChannel.cpp (libxul.so+0x404b330) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.536Z] 16:57:47     INFO -     #9 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:695:15 (libxul.so+0x3578561) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.539Z] 16:57:47     INFO -     #10 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:415:21 (libxul.so+0x35776ac) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.540Z] 16:57:47     INFO -     #11 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x3578829) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.541Z] 16:57:47     INFO -     #12 operator() /builds/worker/checkouts/gecko/xpcom/io/nsPipe3.cpp:73:47 (libxul.so+0x3355f71) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.542Z] 16:57:47     INFO -     #13 already_AddRefed<mozilla::CancelableRunnable> NS_NewCancelableRunnableFunction<CallbackHolder::CallbackHolder(nsIAsyncInputStream*, nsIInputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()>(char const*, CallbackHolder::CallbackHolder(nsIAsyncInputStream*, nsIInputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()&&)::FuncCancelableRunnable::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:667:9 (libxul.so+0x3355f71)
[task 2023-09-19T16:57:47.546Z] 16:57:47     INFO -     #14 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:559:16 (libxul.so+0x338d542) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.547Z] 16:57:47     INFO -     #15 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3383e33) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.549Z] 16:57:47     INFO -     #16 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3382576) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.549Z] 16:57:47     INFO -     #17 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x338296f) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.550Z] 16:57:47     INFO -     #18 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:221:37 (libxul.so+0x3390467) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.561Z] 16:57:47     INFO -     #19 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3390467)
[task 2023-09-19T16:57:47.561Z] 16:57:47     INFO -     #20 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x33a603a) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.561Z] 16:57:47     INFO -     #21 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x33ac5c6) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.561Z] 16:57:47     INFO -     #22 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:655:61)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x33abe70) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.562Z] 16:57:47     INFO -     #23 nsThreadManager::SpinEventLoopUntilInternal(nsTSubstring<char> const&, nsINestedEventLoopCondition*, mozilla::ShutdownPhase) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:655:8 (libxul.so+0x33abe70)
[task 2023-09-19T16:57:47.562Z] 16:57:47     INFO -     #24 nsThreadManager::SpinEventLoopUntil(nsTSubstring<char> const&, nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:616:10 (libxul.so+0x33abaa0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.562Z] 16:57:47     INFO -     #25 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x33d2c35) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.562Z] 16:57:47     INFO -     #26 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x40200e0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.563Z] 16:57:47     INFO -     #27 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xa0ec959) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.563Z] 16:57:47     INFO -     #28 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xa0ec959)
[task 2023-09-19T16:57:47.565Z] 16:57:47     INFO -     #29 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0fd27b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.566Z] 16:57:47     INFO -     #30 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.575Z] 16:57:47     INFO -     #31 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3396:16 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.577Z] 16:57:47     INFO -     #32 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.578Z] 16:57:47     INFO -     #33 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.579Z] 16:57:47     INFO -     #34 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.580Z] 16:57:47     INFO -     #35 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.581Z] 16:57:47     INFO -     #36 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.582Z] 16:57:47     INFO -     #37 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0xa18d603) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.583Z] 16:57:47     INFO -     #38 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x4016024) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.584Z] 16:57:47     INFO -     #39 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x33d3be7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.584Z] 16:57:47     INFO -     #40 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x33d2f32) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.585Z] 16:57:47     INFO -     #41 nsAppStartup::Quit(unsigned int, int, bool*) /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:440:21 (libxul.so+0x9e1e42b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.586Z] 16:57:47     INFO -     #42 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x33d2c35) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.588Z] 16:57:47     INFO -     #43 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x40200e0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.589Z] 16:57:47     INFO -     #44 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xa0ec959) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.590Z] 16:57:47     INFO -     #45 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xa0ec959)
[task 2023-09-19T16:57:47.590Z] 16:57:47     INFO -     #46 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0fd27b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.591Z] 16:57:47     INFO -     #47 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.592Z] 16:57:47     INFO -     #48 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3396:16 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.592Z] 16:57:47     INFO -     #49 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.593Z] 16:57:47     INFO -     #50 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.594Z] 16:57:47     INFO -     #51 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.595Z] 16:57:47     INFO -     #52 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.595Z] 16:57:47     INFO -     #53 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.596Z] 16:57:47     INFO -     #54 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0xa18d603) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.597Z] 16:57:47     INFO -     #55 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x4016024) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.598Z] 16:57:47     INFO -     #56 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x33d3be7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.598Z] 16:57:47     INFO -     #57 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x33d2f32) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.599Z] 16:57:47     INFO -     #58 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:886:26 (libxul.so+0x3383e33) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.600Z] 16:57:47     INFO -     #59 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:709:15 (libxul.so+0x3382576) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.601Z] 16:57:47     INFO -     #60 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:495:36 (libxul.so+0x338296f) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.601Z] 16:57:47     INFO -     #61 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x3390414) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.602Z] 16:57:47     INFO -     #62 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x3390414)
[task 2023-09-19T16:57:47.603Z] 16:57:47     INFO -     #63 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x33a603a) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.603Z] 16:57:47     INFO -     #64 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x33ac5c6) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.604Z] 16:57:47     INFO -     #65 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x3ea248e) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.605Z] 16:57:47     INFO -     #66 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3e1c648) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.606Z] 16:57:47     INFO -     #67 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3e1c648)
[task 2023-09-19T16:57:47.606Z] 16:57:47     INFO -     #68 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3e1c648)
[task 2023-09-19T16:57:47.607Z] 16:57:47     INFO -     #69 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7c92973) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.608Z] 16:57:47     INFO -     #70 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x9e1df12) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.608Z] 16:57:47     INFO -     #71 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5683:22 (libxul.so+0x9f6ec4c) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.609Z] 16:57:47     INFO -     #72 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5884:8 (libxul.so+0x9f6f84e) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.610Z] 16:57:47     INFO -     #73 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5940:21 (libxul.so+0x9f6ff21) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.611Z] 16:57:47     INFO -     #74 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x9f7edb2) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.612Z] 16:57:47     INFO -     #75 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x134c8e) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.613Z] 16:57:47     INFO -     #76 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x134c8e)
[task 2023-09-19T16:57:47.613Z] 16:57:47     INFO -   Thread T20 'TaskCon~ller #0' (tid=2164, running) created by main thread at:
[task 2023-09-19T16:57:47.614Z] 16:57:47     INFO -     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xac14b) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.615Z] 16:57:47     INFO -     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x425ce) (BuildId: f3fde12da095e59f81d7c86d7e2ccaee923d7a4f)
[task 2023-09-19T16:57:47.617Z] 16:57:47     INFO -     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x37654) (BuildId: f3fde12da095e59f81d7c86d7e2ccaee923d7a4f)
[task 2023-09-19T16:57:47.618Z] 16:57:47     INFO -     #3 mozilla::TaskController::InitializeThreadPool() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:255:10 (libxul.so+0x33818d0) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.618Z] 16:57:47     INFO -     #4 mozilla::TaskController::AddTask(already_AddRefed<mozilla::Task>&&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:423:7 (libxul.so+0x3382295) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.619Z] 16:57:47     INFO -     #5 DispatchOffThreadTask(JS::DispatchReason) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1189:26 (libxul.so+0x3fe441d) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.620Z] 16:57:47     INFO -     #6 dispatch /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:845:5 (libxul.so+0xa1f7ba1) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.621Z] 16:57:47     INFO -     #7 js::GlobalHelperThreadState::submitTask(js::GCParallelTask*, js::AutoLockHelperThreadState const&) /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:1356:3 (libxul.so+0xa1f7ba1)
[task 2023-09-19T16:57:47.621Z] 16:57:47     INFO -     #8 startWithLockHeld /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:55:23 (libxul.so+0xa79e41f) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.622Z] 16:57:47     INFO -     #9 js::GCParallelTask::startOrRunIfIdle(js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:82:3 (libxul.so+0xa79e41f)
[task 2023-09-19T16:57:47.623Z] 16:57:47     INFO -     #10 js::gc::GCRuntime::startBackgroundFree() /builds/worker/checkouts/gecko/js/src/gc/Sweeping.cpp:449:12 (libxul.so+0xa7dd241) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.623Z] 16:57:47     INFO -     #11 startBackgroundFreeAfterMinorGC /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4638:3 (libxul.so+0xa78bf85) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.624Z] 16:57:47     INFO -     #12 js::gc::GCRuntime::collectNursery(JS::GCOptions, JS::GCReason, js::gcstats::PhaseKind) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4621:3 (libxul.so+0xa78bf85)
[task 2023-09-19T16:57:47.625Z] 16:57:47     INFO -     #13 js::gc::GCRuntime::minorGC(JS::GCReason, js::gcstats::PhaseKind) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4591:3 (libxul.so+0xa770fd1) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.626Z] 16:57:47     INFO -     #14 void* js::gc::CellAllocator::RetryNurseryAlloc<(js::AllowGC)1>(JS::RootingContext*, JS::TraceKind, js::gc::AllocKind, unsigned long, js::gc::AllocSite*) /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:103:23 (libxul.so+0xa770c7b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.626Z] 16:57:47     INFO -     #15 AllocNurseryOrTenuredCell<(JS::TraceKind)0, (js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/gc/Allocator.h:113:14 (libxul.so+0xa0b8d08) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.627Z] 16:57:47     INFO -     #16 NewObject<js::ArrayObject, (js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/gc/Allocator.h:161:18 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.628Z] 16:57:47     INFO -     #17 NewCell<js::ArrayObject, (js::AllowGC)1, js::gc::AllocKind &, js::gc::Heap &, const JSClass *&, js::gc::AllocSite *&> /builds/worker/checkouts/gecko/js/src/gc/Allocator.h:196:12 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.628Z] 16:57:47     INFO -     #18 newCell<js::ArrayObject, (js::AllowGC)1, js::gc::AllocKind &, js::gc::Heap &, const JSClass *&, js::gc::AllocSite *&> /builds/worker/checkouts/gecko/js/src/vm/JSContext.h:217:12 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.629Z] 16:57:47     INFO -     #19 create /builds/worker/checkouts/gecko/js/src/vm/ArrayObject-inl.h:41:27 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.629Z] 16:57:47     INFO -     #20 NewArrayWithShape<4294967295U> /builds/worker/checkouts/gecko/js/src/builtin/Array.cpp:5029:22 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.630Z] 16:57:47     INFO -     #21 NewArray<4294967295U> /builds/worker/checkouts/gecko/js/src/builtin/Array.cpp:5099:10 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.631Z] 16:57:47     INFO -     #22 js::NewDenseFullyAllocatedArray(JSContext*, unsigned int, js::NewObjectKind, js::gc::AllocSite*) /builds/worker/checkouts/gecko/js/src/builtin/Array.cpp:5199:10 (libxul.so+0xa0b8d08)
[task 2023-09-19T16:57:47.631Z] 16:57:47     INFO -     #23 js::NewArrayObjectBaselineFallback(JSContext*, unsigned int, js::gc::AllocKind, js::gc::AllocSite*) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:5395:24 (libxul.so+0xa110d39) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.632Z] 16:57:47     INFO -     #24 <null> <null> (0x7f3a4323ba06)
[task 2023-09-19T16:57:47.633Z] 16:57:47     INFO -     #25 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2253:17 (libxul.so+0xa0f14e9) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.633Z] 16:57:47     INFO -     #26 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.634Z] 16:57:47     INFO -     #27 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.635Z] 16:57:47     INFO -     #28 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.635Z] 16:57:47     INFO -     #29 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.636Z] 16:57:47     INFO -     #30 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.637Z] 16:57:47     INFO -     #31 js::fun_apply(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:1006:10 (libxul.so+0xa228f84) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.637Z] 16:57:47     INFO -     #32 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:486:13 (libxul.so+0xa0ec959) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.638Z] 16:57:47     INFO -     #33 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xa0ec959)
[task 2023-09-19T16:57:47.639Z] 16:57:47     INFO -     #34 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0fd27b) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.639Z] 16:57:47     INFO -     #35 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.640Z] 16:57:47     INFO -     #36 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3396:16 (libxul.so+0xa0fd27b)
[task 2023-09-19T16:57:47.641Z] 16:57:47     INFO -     #37 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:400:10 (libxul.so+0xa0ebfbc) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.642Z] 16:57:47     INFO -     #38 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:458:13 (libxul.so+0xa0ebfbc)
[task 2023-09-19T16:57:47.642Z] 16:57:47     INFO -     #39 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:612:13 (libxul.so+0xa0eca29) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.643Z] 16:57:47     INFO -     #40 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xa0ed5e7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.644Z] 16:57:47     INFO -     #41 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xa0ed5e7)
[task 2023-09-19T16:57:47.645Z] 16:57:47     INFO -     #42 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:55:10 (libxul.so+0xa18d603) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.646Z] 16:57:47     INFO -     #43 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:918:17 (libxul.so+0x4016024) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.647Z] 16:57:47     INFO -     #44 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x33d3be7) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.647Z] 16:57:47     INFO -     #45 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x33d2f32) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.648Z] 16:57:47     INFO -     #46 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5430:18 (libxul.so+0x9f6e629) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.649Z] 16:57:47     INFO -     #47 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5884:8 (libxul.so+0x9f6f84e) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.650Z] 16:57:47     INFO -     #48 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5940:21 (libxul.so+0x9f6ff21) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.651Z] 16:57:47     INFO -     #49 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x9f7edb2) (BuildId: eb993d2e1a43e30e4768bc625042bf7d1b22b24b)
[task 2023-09-19T16:57:47.651Z] 16:57:47     INFO -     #50 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x134c8e) (BuildId: fa2300ee7f64ade5e4edaf94b22b29ea3068b45c)
[task 2023-09-19T16:57:47.652Z] 16:57:47     INFO -     #51 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x134c8e)
[task 2023-09-19T16:57:47.652Z] 16:57:47     INFO - SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/LinkedList.h:290:12 in isInList
[task 2023-09-19T16:57:47.653Z] 16:57:47     INFO - ==================
[task 2023-09-19T16:57:47.654Z] 16:57:47     INFO - Exiting due to channel error.
[task 2023-09-19T16:57:47.654Z] 16:57:47     INFO - Exiting due to channel error.
[task 2023-09-19T16:57:47.655Z] 16:57:47     INFO - Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=120.876) Exiting due to channel error.
[task 2023-09-19T16:57:47.655Z] 16:57:47     INFO - Exiting due to channel error.
[task 2023-09-19T16:57:47.656Z] 16:57:47     INFO - Exiting due to channel error.
[task 2023-09-19T16:57:47.657Z] 16:57:47     INFO - Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=0.83493) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=77.3253) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=56.6806) Exiting due to channel error.
[task 2023-09-19T16:57:48.489Z] 16:57:48     INFO - Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=50.5212) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=135.931)
[task 2023-09-19T16:57:48.489Z] 16:57:48     INFO - REFTEST TEST-UNEXPECTED-FAIL | file:///builds/worker/workspace/build/tests/reftest/tests/layout/reftests/scrolling/reftest.list | application terminated with exit code -6
[task 2023-09-19T16:57:48.503Z] 16:57:48     INFO - REFTEST INFO | Process mode: e10s
[task 2023-09-19T16:57:48.504Z] 16:57:48     INFO - REFTEST INFO | Running tests in file:///builds/worker/workspace/build/tests/reftest/tests/layout/reftests/native-theme/reftest.list
[task 2023-09-19T16:57:48.516Z] 16:57:48     INFO - REFTEST INFO | Running with e10s: True
[task 2023-09-19T16:57:48.517Z] 16:57:48     INFO - REFTEST INFO | Running with fission: True
[task 2023-09-19T16:57:48.518Z] 16:57:48     INFO - REFTEST INFO | INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2023-09-19T16:57:48.519Z] 16:57:48     INFO - REFTEST INFO | Application command: /builds/worker/workspace/build/application/firefox/firefox -marionette -profile /tmp/tmp9sv4dnvi.mozrunner
[task 2023-09-19T16:57:51.615Z] 16:57:51     INFO - 1695142671614	Marionette	INFO	Marionette enabled
[task 2023-09-19T16:57:51.629Z] 16:57:51     INFO - 1695142671628	Marionette	TRACE	Received observer notification final-ui-startup
[task 2023-09-19T16:57:52.658Z] 16:57:52     INFO - ATTENTION: default value of option mesa_glthread overridden by environment.
[task 2023-09-19T16:57:52.697Z] 16:57:52     INFO - ATTENTION: default value of option mesa_glthread overridden by environment.
[task 2023-09-19T16:57:52.864Z] 16:57:52     INFO - 1695142672863	Marionette	INFO	Listening on port 2828
[task 2023-09-19T16:57:52.881Z] 16:57:52     INFO - 1695142672880	Marionette	DEBUG	Marionette is listening
[task 2023-09-19T16:57:53.008Z] 16:57:53     INFO - 1695142673007	Marionette	DEBUG	Accepted connection 0 from 127.0.0.1:39942
[task 2023-09-19T16:57:53.199Z] 16:57:53     INFO - 1695142673198	Marionette	DEBUG	Closed connection 0
[task 2023-09-19T16:57:53.436Z] 16:57:53     INFO - 1695142673435	Marionette	DEBUG	Accepted connection 1 from 127.0.0.1:39944
[task 2023-09-19T16:57:55.077Z] 16:57:55     INFO - 1695142675076	Marionette	DEBUG	Closed connection 1
[task 2023-09-19T16:57:55.082Z] 16:57:55     INFO - 1695142675078	Marionette	DEBUG	Accepted connection 2 from 127.0.0.1:39946
[task 2023-09-19T16:57:55.278Z] 16:57:55     INFO - 1695142675277	Marionette	DEBUG	2 -> [0,1,"WebDriver:NewSession",{"strictFileInteractability":true}]
[task 2023-09-19T16:57:55.314Z] 16:57:55     INFO - 1695142675313	Marionette	DEBUG	Waiting for initial application window
[task 2023-09-19T16:57:56.174Z] 16:57:56     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:00.298Z] 16:58:00     INFO - console.error: ({})
[task 2023-09-19T16:58:01.031Z] 16:58:01     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:04.551Z] 16:58:04     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:09.764Z] 16:58:09     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:09.767Z] 16:58:09     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:09.770Z] 16:58:09     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:09.772Z] 16:58:09     INFO - console.error: (new Error("Unexpected content-type \"text/plain;charset=US-ASCII\"", "resource://services-settings/Utils.sys.mjs", 399))
[task 2023-09-19T16:58:10.873Z] 16:58:10     INFO - 1695142690871	Marionette	TRACE	Received observer notification browser-idle-startup-tasks-finished
[task 2023-09-19T16:58:10.936Z] 16:58:10     INFO - 1695142690935	RemoteAgent	TRACE	[9] ProgressListener Start: expectNavigation=false resolveWhenStarted=false unloadTimeout=40000 waitForExplicitStart=false
[task 2023-09-19T16:58:10.939Z] 16:58:10     INFO - 1695142690938	RemoteAgent	TRACE	[9] ProgressListener Setting unload timer (40000ms)
[task 2023-09-19T16:58:10.942Z] 16:58:10     INFO - 1695142690939	RemoteAgent	TRACE	[9] Document already finished loading: about:blank
[task 2023-09-19T16:58:10.942Z] 16:58:10     INFO - 1695142690941	RemoteAgent	TRACE	[9] ProgressListener Stop: has error=false
[task 2023-09-19T16:58:11.099Z] 16:58:11     INFO - 1695142691096	Marionette	DEBUG	2 <- [1,1,null,{"sessionId":"40dc8c20-c667-4773-b5ca-bfc86add1add","capabilities":{"browserName":"firefox","browserVersion":"119.0a1","platformName":"linux","acceptInsecureCerts":false,"pageLoadStrategy":"normal","setWindowRect":true,"timeouts":{"implicit":0,"pageLoad":300000,"script":30000},"strictFileInteractability":true,"unhandledPromptBehavior":"dismiss and notify","moz:accessibilityChecks":false,"moz:buildID":"20230919162141","moz:headless":false,"moz:platformVersion":"4.4.0-1014-aws","moz:processID":2730,"moz:profile":"/tmp/tmp9sv4dnvi.mozrunner","moz:shutdownTimeout":360000,"moz:webdriverClick":true,"moz:windowless":false,"proxy":{}}}]
[task 2023-09-19T16:58:11.313Z] 16:58:11     INFO - 1695142691312	Marionette	DEBUG	2 -> [0,2,"Addon:Install",{"path":"/builds/worker/workspace/build/tests/reftest/specialpowers","temporary":true}]
[task 2023-09-19T16:58:11.623Z] 16:58:11     INFO - 1695142691622	Marionette	DEBUG	2 <- [1,2,null,{"value":"special-powers@mozilla.org"}]
[task 2023-09-19T16:58:11.679Z] 16:58:11     INFO - 1695142691678	Marionette	DEBUG	2 -> [0,3,"Addon:Install",{"path":"/builds/worker/workspace/build/tests/reftest/reftest","temporary":true}]
[task 2023-09-19T16:58:11.877Z] 16:58:11     INFO - ATTENTION: default value of option mesa_glthread overridden by environment.
[task 2023-09-19T16:58:12.000Z] 16:58:12     INFO - 1695142691999	RemoteAgent	TRACE	Received observer notification domwindowopened
[task 2023-09-19T16:58:12.019Z] 16:58:12     INFO - 1695142692018	Marionette	DEBUG	2 <- [1,3,null,{"value":"reftest@mozilla.org"}]
[task 2023-09-19T16:58:12.083Z] 16:58:12     INFO - 1695142692082	Marionette	DEBUG	2 -> [0,4,"WebDriver:DeleteSession",{}]
[task 2023-09-19T16:58:12.108Z] 16:58:12     INFO - 1695142692107	Marionette	DEBUG	2 <- [1,4,null,{"value":null}]
[task 2023-09-19T16:58:12.183Z] 16:58:12     INFO - 1695142692181	Marionette	DEBUG	Closed connection 2
[task 2023-09-19T16:58:12.230Z] 16:58:12     INFO - ATTENTION: default value of option mesa_glthread overridden by environment.
```

---

## Comment 1 by continuation@gmail.com
*2023-09-19T22:31:27Z*

Bug 1851938 made this a linked list.

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2023-09-19T22:42:32Z*

Set release status flags based on info from the regressing bug 1851938

---

## Comment 3 by continuation@gmail.com
*2023-09-19T22:53:09Z*

I don't think LinkedList is threadsafe. ~LinkedListElement can call remove, and remove can touch elements before and after it in the list.

---

## Comment 4 by arai.unmht@gmail.com
*2023-09-20T01:15:49Z*

Thanks!
Backed out the bug 1851938 patch.

---

## Comment 5 by continuation@gmail.com
*2023-09-20T15:22:02Z*

Fixed by backout.

---

## Comment 6 by continuation@gmail.com
*2023-09-20T15:24:17Z*

I'll mark this sec-high. I assume this could happen in the content process, too.

---

## Comment 7 by continuation@gmail.com
*2023-09-20T18:43:23Z*

This patch never made it to m-c, so I'll just go ahead and unhide this.

---

## Comment 8 by orangefactor@bots.tld
*2023-09-25T06:40:46Z*

1 failures in 3850 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1853971&startday=2023-09-18&endday=2023-09-24&tree=all

---
