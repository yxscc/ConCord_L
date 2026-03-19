# Comments for MOZILLA-1652762

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-07-14T14:57:59Z*

**Filed by:** archaeopteryx [at] coole-files.de
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=309713802&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ITTy6zPUR4qtG57KykSMxA/runs/1/artifacts/public/logs/live_backing.log

---

[task 2020-07-14T11:20:27.689Z] 11:20:27     INFO -  TEST-PASS | netwerk/test/unit/test_trr.js | test16 - [test16 : 175] Checking result for test16.example.com - "127.0.0.1" == "127.0.0.1"
[task 2020-07-14T11:20:27.690Z] 11:20:27     INFO -  (xpcshell/head.js) | test run_next_test 21 pending (2)
[task 2020-07-14T11:20:27.699Z] 11:20:27     INFO -  (xpcshell/head.js) | test test16 finished (2)
[task 2020-07-14T11:20:27.699Z] 11:20:27     INFO -  netwerk/test/unit/test_trr.js | Starting test17
[task 2020-07-14T11:20:27.700Z] 11:20:27     INFO -  (xpcshell/head.js) | test test17 pending (2)
[task 2020-07-14T11:20:27.700Z] 11:20:27     INFO -  PID 18250 | ==================
[task 2020-07-14T11:20:27.701Z] 11:20:27     INFO -  PID 18250 | WARNING: ThreadSanitizer: data race (pid=18250)
[task 2020-07-14T11:20:27.701Z] 11:20:27     INFO -  PID 18250 |   Write of size 1 at 0x7b4c00023399 by main thread:
[task 2020-07-14T11:20:27.702Z] 11:20:27     INFO -  PID 18250 |     #0 CheckURIPrefs /builds/worker/checkouts/gecko/netwerk/dns/TRRServiceBase.cpp:71:22 (libxul.so+0xcad7fb)
[task 2020-07-14T11:20:27.702Z] 11:20:27     INFO -  PID 18250 |     #1 OnTRRURIChange /builds/worker/checkouts/gecko/netwerk/dns/TRRServiceBase.cpp:134:3 (libxul.so+0xcad7fb)
[task 2020-07-14T11:20:27.703Z] 11:20:27     INFO -  PID 18250 |     #2 mozilla::net::TRRService::ReadPrefs(char const*) /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:270:5 (libxul.so+0xcad7fb)
[task 2020-07-14T11:20:27.703Z] 11:20:27     INFO -  PID 18250 |     #3 mozilla::net::TRRService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:502:5 (libxul.so+0xcb0667)
[task 2020-07-14T11:20:27.703Z] 11:20:27     INFO -  PID 18250 |     #4 non-virtual thunk to mozilla::net::TRRService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp (libxul.so+0xcb0db2)
[task 2020-07-14T11:20:27.703Z] 11:20:27     INFO -  PID 18250 |     #5 nsPrefBranch::NotifyObserver(char const*, void*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2770:13 (libxul.so+0xae640f)
[task 2020-07-14T11:20:27.704Z] 11:20:27     INFO -  PID 18250 |     #6 NotifyCallbacks(char const*, PrefWrapper const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1682:9 (libxul.so+0xaff9c2)
[task 2020-07-14T11:20:27.704Z] 11:20:27     INFO -  PID 18250 |     #7 NotifyCallbacks /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1448:3 (libxul.so+0xb26ceb)
[task 2020-07-14T11:20:27.704Z] 11:20:27     INFO -  PID 18250 |     #8 pref_SetPref(char const*, mozilla::PrefType, mozilla::PrefValueKind, PrefValue, bool, bool, bool) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1639:5 (libxul.so+0xb26ceb)
[task 2020-07-14T11:20:27.705Z] 11:20:27     INFO -  PID 18250 |     #9 mozilla::Preferences::SetCString(char const*, nsTSubstring<char> const&, mozilla::PrefValueKind) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:4782:10 (libxul.so+0xae1dc9)
[task 2020-07-14T11:20:27.709Z] 11:20:27     INFO -  PID 18250 |     #10 nsPrefBranch::SetCharPrefNoLengthCheck(char const*, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2227:10 (libxul.so+0xae1c8b)
[task 2020-07-14T11:20:27.709Z] 11:20:27     INFO -  PID 18250 |     #11 nsPrefBranch::SetCharPref(char const*, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2219:10 (libxul.so+0xae1be2)
[task 2020-07-14T11:20:27.709Z] 11:20:27     INFO -  PID 18250 |     #12 SetCharPref /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h:101:3 (libxul.so+0xb2d9eb)
[task 2020-07-14T11:20:27.710Z] 11:20:27     INFO -  PID 18250 |     #13 non-virtual thunk to mozilla::Preferences::SetCharPref(char const*, nsTSubstring<char> const&) /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h (libxul.so+0xb2d9eb)
[task 2020-07-14T11:20:27.710Z] 11:20:27     INFO -  PID 18250 |     #14 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xacae15)
[task 2020-07-14T11:20:27.710Z] 11:20:27     INFO -  PID 18250 |     #15 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:946:10 (libxul.so+0x18749e2)
[task 2020-07-14T11:20:27.711Z] 11:20:27     INFO -  PID 18250 |     #16 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.711Z] 11:20:27     INFO -  PID 18250 |     #17 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.711Z] 11:20:27     INFO -  PID 18250 |     #18 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.712Z] 11:20:27     INFO -  PID 18250 |     #19 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.712Z] 11:20:27     INFO -  PID 18250 |     #20 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.712Z] 11:20:27     INFO -  PID 18250 |     #21 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.713Z] 11:20:27     INFO -  PID 18250 |     #22 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x63eb970)
[task 2020-07-14T11:20:27.713Z] 11:20:27     INFO -  PID 18250 |     #23 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63ec27b)
[task 2020-07-14T11:20:27.714Z] 11:20:27     INFO -  PID 18250 |     #24 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0x63ec27b)
[task 2020-07-14T11:20:27.714Z] 11:20:27     INFO -  PID 18250 |     #25 js::jit::InvokeFunction(JSContext*, JS::Handle<JSObject*>, bool, bool, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/VMFunctions.cpp:269:10 (libxul.so+0x6c6a66d)
[task 2020-07-14T11:20:27.714Z] 11:20:27     INFO -  PID 18250 |     #26 js::jit::InvokeFromInterpreterStub(JSContext*, js::jit::InterpreterStubExitFrameLayout*) /builds/worker/checkouts/gecko/js/src/jit/VMFunctions.cpp:289:8 (libxul.so+0x6c6abaf)
[task 2020-07-14T11:20:27.714Z] 11:20:27     INFO -  PID 18250 |     #27 <null> <null> (0x7fb4a31f7fb4)
[task 2020-07-14T11:20:27.715Z] 11:20:27     INFO -  PID 18250 |     #28 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:441:32 (libxul.so+0x63d237e)
[task 2020-07-14T11:20:27.715Z] 11:20:27     INFO -  PID 18250 |     #29 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x63eb970)
[task 2020-07-14T11:20:27.715Z] 11:20:27     INFO -  PID 18250 |     #30 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63ec27b)
[task 2020-07-14T11:20:27.716Z] 11:20:27     INFO -  PID 18250 |     #31 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0x63ec27b)
[task 2020-07-14T11:20:27.716Z] 11:20:27     INFO -  PID 18250 |     #32 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:2783:10 (libxul.so+0x649f8a2)
[task 2020-07-14T11:20:27.716Z] 11:20:27     INFO -  PID 18250 |     #33 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:963:17 (libxul.so+0x186bd8a)
[task 2020-07-14T11:20:27.717Z] 11:20:27     INFO -  PID 18250 |     #34 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:125:37 (libxul.so+0xacbe64)
[task 2020-07-14T11:20:27.717Z] 11:20:27     INFO -  PID 18250 |     #35 SharedStub <null> (libxul.so+0xacb112)
[task 2020-07-14T11:20:27.718Z] 11:20:27     INFO -  PID 18250 |     #36 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:495:24 (libxul.so+0xa930ef)
[task 2020-07-14T11:20:27.718Z] 11:20:27     INFO -  PID 18250 |     #37 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:371:15 (libxul.so+0xa91e26)
[task 2020-07-14T11:20:27.719Z] 11:20:27     INFO -  PID 18250 |     #38 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:162:36 (libxul.so+0xa920c4)
[task 2020-07-14T11:20:27.719Z] 11:20:27     INFO -  PID 18250 |     #39 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:86:37 (libxul.so+0xa99007)
[task 2020-07-14T11:20:27.720Z] 11:20:27     INFO -  PID 18250 |     #40 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_5>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:577:5 (libxul.so+0xa99007)
[task 2020-07-14T11:20:27.720Z] 11:20:27     INFO -  PID 18250 |     #41 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xaab0be)
[task 2020-07-14T11:20:27.721Z] 11:20:27     INFO -  PID 18250 |     #42 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xab0172)
[task 2020-07-14T11:20:27.721Z] 11:20:27     INFO -  PID 18250 |     #43 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:696:36)> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:362:25 (libxul.so+0xaafc32)
[task 2020-07-14T11:20:27.721Z] 11:20:27     INFO -  PID 18250 |     #44 nsThreadManager::SpinEventLoopUntilInternal(nsINestedEventLoopCondition*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:696:8 (libxul.so+0xaafc32)
[task 2020-07-14T11:20:27.722Z] 11:20:27     INFO -  PID 18250 |     #45 nsThreadManager::SpinEventLoopUntil(nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:675:10 (libxul.so+0xaafab7)
[task 2020-07-14T11:20:27.722Z] 11:20:27     INFO -  PID 18250 |     #46 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xacae15)
[task 2020-07-14T11:20:27.723Z] 11:20:27     INFO -  PID 18250 |     #47 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:946:10 (libxul.so+0x18749e2)
[task 2020-07-14T11:20:27.723Z] 11:20:27     INFO -  PID 18250 |     #48 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.724Z] 11:20:27     INFO -  PID 18250 |     #49 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.724Z] 11:20:27     INFO -  PID 18250 |     #50 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.725Z] 11:20:27     INFO -  PID 18250 |     #51 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.725Z] 11:20:27     INFO -  PID 18250 |     #52 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.726Z] 11:20:27     INFO -  PID 18250 |     #53 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.726Z] 11:20:27     INFO -  PID 18250 |     #54 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x63eb970)
[task 2020-07-14T11:20:27.726Z] 11:20:27     INFO -  PID 18250 |     #55 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.727Z] 11:20:27     INFO -  PID 18250 |     #56 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.727Z] 11:20:27     INFO -  PID 18250 |     #57 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:3100:10 (libxul.so+0x6bf9b0b)
[task 2020-07-14T11:20:27.728Z] 11:20:27     INFO -  PID 18250 |     #58 <null> <null> (0x7fb4a31f9ca8)
[task 2020-07-14T11:20:27.728Z] 11:20:27     INFO -  PID 18250 |     #59 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2213:17 (libxul.so+0x63d344d)
[task 2020-07-14T11:20:27.729Z] 11:20:27     INFO -  PID 18250 |     #60 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.729Z] 11:20:27     INFO -  PID 18250 |     #61 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x63ed4ba)
[task 2020-07-14T11:20:27.730Z] 11:20:27     INFO -  PID 18250 |     #62 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x63ed7d1)
[task 2020-07-14T11:20:27.730Z] 11:20:27     INFO -  PID 18250 |     #63 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:497:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.731Z] 11:20:27     INFO -  PID 18250 |     #64 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:505:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.731Z] 11:20:27     INFO -  PID 18250 |     #65 ProcessArgs /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:958:11 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.732Z] 11:20:27     INFO -  PID 18250 |     #66 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1347:14 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.732Z] 11:20:27     INFO -  PID 18250 |     #67 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x62c305b)
[task 2020-07-14T11:20:27.733Z] 11:20:27     INFO -  PID 18250 |     #68 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-07-14T11:20:27.733Z] 11:20:27     INFO -  PID 18250 |   Previous read of size 1 at 0x7b4c00023399 by thread T11:
[task 2020-07-14T11:20:27.734Z] 11:20:27     INFO -  PID 18250 |     #0 IsUsingAutoDetectedURL /builds/worker/checkouts/gecko/netwerk/dns/TRRService.h:78:42 (libxul.so+0xcac0ba)
[task 2020-07-14T11:20:27.734Z] 11:20:27     INFO -  PID 18250 |     #1 AutoDetectedKey /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:115:35 (libxul.so+0xcac0ba)
[task 2020-07-14T11:20:27.735Z] 11:20:27     INFO -  PID 18250 |     #2 mozilla::net::TRRService::TRRIsOkay(mozilla::net::TRRService::TrrOkay) /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:828:7 (libxul.so+0xcac0ba)
[task 2020-07-14T11:20:27.735Z] 11:20:27     INFO -  PID 18250 |     #3 mozilla::net::TRR::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/TRR.cpp:1448:18 (libxul.so+0xcab9ba)
[task 2020-07-14T11:20:27.736Z] 11:20:27     INFO -  PID 18250 |     #4 non-virtual thunk to mozilla::net::TRR::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/TRR.cpp (libxul.so+0xcac2a8)
[task 2020-07-14T11:20:27.736Z] 11:20:27     INFO -  PID 18250 |     #5 mozilla::net::TRRServiceChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:1210:16 (libxul.so+0x10b9780)
[task 2020-07-14T11:20:27.737Z] 11:20:27     INFO -  PID 18250 |     #6 non-virtual thunk to mozilla::net::TRRServiceChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp (libxul.so+0x10b992b)
[task 2020-07-14T11:20:27.737Z] 11:20:27     INFO -  PID 18250 |     #7 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:649:16 (libxul.so+0xbe1c0d)
[task 2020-07-14T11:20:27.738Z] 11:20:27     INFO -  PID 18250 |     #8 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:397:21 (libxul.so+0xbe0d8c)
[task 2020-07-14T11:20:27.738Z] 11:20:27     INFO -  PID 18250 |     #9 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xbe1e29)
[task 2020-07-14T11:20:27.739Z] 11:20:27     INFO -  PID 18250 |     #10 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xa66fbc)
[task 2020-07-14T11:20:27.739Z] 11:20:27     INFO -  PID 18250 |     #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xaab316)
[task 2020-07-14T11:20:27.740Z] 11:20:27     INFO -  PID 18250 |     #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xab0172)
[task 2020-07-14T11:20:27.740Z] 11:20:27     INFO -  PID 18250 |     #13 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x134559e)
[task 2020-07-14T11:20:27.741Z] 11:20:27     INFO -  PID 18250 |     #14 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x12d6e2c)
[task 2020-07-14T11:20:27.741Z] 11:20:27     INFO -  PID 18250 |     #15 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x12d6e2c)
[task 2020-07-14T11:20:27.742Z] 11:20:27     INFO -  PID 18250 |     #16 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x12d6e2c)
[task 2020-07-14T11:20:27.742Z] 11:20:27     INFO -  PID 18250 |     #17 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xaa78c5)
[task 2020-07-14T11:20:27.743Z] 11:20:27     INFO -  PID 18250 |     #18 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
[task 2020-07-14T11:20:27.743Z] 11:20:27     INFO -  PID 18250 |   Location is heap block of size 440 at 0x7b4c00023380 allocated by main thread:
[task 2020-07-14T11:20:27.743Z] 11:20:27     INFO -  PID 18250 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (xpcshell+0x56ba4)
[task 2020-07-14T11:20:27.744Z] 11:20:27     INFO -  PID 18250 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (xpcshell+0xc9ec8)
[task 2020-07-14T11:20:27.744Z] 11:20:27     INFO -  PID 18250 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xcb63a8)
[task 2020-07-14T11:20:27.745Z] 11:20:27     INFO -  PID 18250 |     #3 nsDNSService::Init() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:770:17 (libxul.so+0xcb63a8)
[task 2020-07-14T11:20:27.745Z] 11:20:27     INFO -  PID 18250 |     #4 operator() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:602:11 (libxul.so+0xcb55a7)
[task 2020-07-14T11:20:27.746Z] 11:20:27     INFO -  PID 18250 |     #5 nsDNSService::GetSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:620:7 (libxul.so+0xcb55a7)
[task 2020-07-14T11:20:27.746Z] 11:20:27     INFO -  PID 18250 |     #6 nsDNSService::GetXPCOMSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0xcb5350)
[task 2020-07-14T11:20:27.747Z] 11:20:27     INFO -  PID 18250 |     #7 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:9023:36 (libxul.so+0xa6cc88)
[task 2020-07-14T11:20:27.747Z] 11:20:27     INFO -  PID 18250 |     #8 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11982:10 (libxul.so+0xa6bcf0)
[task 2020-07-14T11:20:27.748Z] 11:20:27     INFO -  PID 18250 |     #9 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xa81cf3)
[task 2020-07-14T11:20:27.748Z] 11:20:27     INFO -  PID 18250 |     #10 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1368:17 (libxul.so+0xa81cf3)
[task 2020-07-14T11:20:27.749Z] 11:20:27     INFO -  PID 18250 |     #11 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1553:10 (libxul.so+0xa7cece)
[task 2020-07-14T11:20:27.749Z] 11:20:27     INFO -  PID 18250 |     #12 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xa84bfd)
[task 2020-07-14T11:20:27.750Z] 11:20:27     INFO -  PID 18250 |     #13 xpc::CIGSHelper(JSContext*, unsigned int, JS::Value*, bool) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:584:10 (libxul.so+0x1856b4e)
[task 2020-07-14T11:20:27.750Z] 11:20:27     INFO -  PID 18250 |     #14 xpc::CID_GetService(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:609:10 (libxul.so+0x18567e7)
[task 2020-07-14T11:20:27.751Z] 11:20:27     INFO -  PID 18250 |     #15 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.751Z] 11:20:27     INFO -  PID 18250 |     #16 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.752Z] 11:20:27     INFO -  PID 18250 |     #17 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.752Z] 11:20:27     INFO -  PID 18250 |     #18 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.752Z] 11:20:27     INFO -  PID 18250 |     #19 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.753Z] 11:20:27     INFO -  PID 18250 |     #20 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.753Z] 11:20:27     INFO -  PID 18250 |     #21 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x63ed4ba)
[task 2020-07-14T11:20:27.753Z] 11:20:27     INFO -  PID 18250 |     #22 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x63ed7d1)
[task 2020-07-14T11:20:27.754Z] 11:20:27     INFO -  PID 18250 |     #23 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:384:10 (libxul.so+0x654fa53)
[task 2020-07-14T11:20:27.754Z] 11:20:27     INFO -  PID 18250 |     #24 JS_ExecuteScript(JSContext*, JS::Handle<JSScript*>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:417:10 (libxul.so+0x654fb42)
[task 2020-07-14T11:20:27.754Z] 11:20:27     INFO -  PID 18250 |     #25 Load(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:382:12 (libxul.so+0x187f795)
[task 2020-07-14T11:20:27.754Z] 11:20:27     INFO -  PID 18250 |     #26 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.755Z] 11:20:27     INFO -  PID 18250 |     #27 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.755Z] 11:20:27     INFO -  PID 18250 |     #28 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.755Z] 11:20:27     INFO -  PID 18250 |     #29 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.756Z] 11:20:27     INFO -  PID 18250 |     #30 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.756Z] 11:20:27     INFO -  PID 18250 |     #31 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.756Z] 11:20:27     INFO -  PID 18250 |     #32 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x63eb970)
[task 2020-07-14T11:20:27.756Z] 11:20:27     INFO -  PID 18250 |     #33 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.757Z] 11:20:27     INFO -  PID 18250 |     #34 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.757Z] 11:20:27     INFO -  PID 18250 |     #35 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:3100:10 (libxul.so+0x6bf9b0b)
[task 2020-07-14T11:20:27.757Z] 11:20:27     INFO -  PID 18250 |     #36 <null> <null> (0x7fb4a31f9ca8)
[task 2020-07-14T11:20:27.757Z] 11:20:27     INFO -  PID 18250 |     #37 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3378:40 (libxul.so+0x63e062a)
[task 2020-07-14T11:20:27.758Z] 11:20:27     INFO -  PID 18250 |     #38 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.758Z] 11:20:27     INFO -  PID 18250 |     #39 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x63ed4ba)
[task 2020-07-14T11:20:27.758Z] 11:20:27     INFO -  PID 18250 |     #40 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x63ed7d1)
[task 2020-07-14T11:20:27.758Z] 11:20:27     INFO -  PID 18250 |     #41 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:497:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.759Z] 11:20:27     INFO -  PID 18250 |     #42 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:505:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.759Z] 11:20:27     INFO -  PID 18250 |     #43 ProcessArgs /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:958:11 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.759Z] 11:20:27     INFO -  PID 18250 |     #44 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1347:14 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.759Z] 11:20:27     INFO -  PID 18250 |     #45 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x62c305b)
[task 2020-07-14T11:20:27.760Z] 11:20:27     INFO -  PID 18250 |     #46 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-07-14T11:20:27.760Z] 11:20:27     INFO -  PID 18250 |   Thread T11 'TRR Background' (tid=18262, running) created by main thread at:
[task 2020-07-14T11:20:27.760Z] 11:20:27     INFO -  PID 18250 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (xpcshell+0x5848b)
[task 2020-07-14T11:20:27.760Z] 11:20:27     INFO -  PID 18250 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3bfb3)
[task 2020-07-14T11:20:27.761Z] 11:20:27     INFO -  PID 18250 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x308e2)
[task 2020-07-14T11:20:27.761Z] 11:20:27     INFO -  PID 18250 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:659:8 (libxul.so+0xaa8d67)
[task 2020-07-14T11:20:27.761Z] 11:20:27     INFO -  PID 18250 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:623:12 (libxul.so+0xaaf8aa)
[task 2020-07-14T11:20:27.761Z] 11:20:27     INFO -  PID 18250 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:161:57 (libxul.so+0xab51f8)
[task 2020-07-14T11:20:27.762Z] 11:20:27     INFO -  PID 18250 |     #6 NS_NewNamedThread<15> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0xcad53e)
[task 2020-07-14T11:20:27.762Z] 11:20:27     INFO -  PID 18250 |     #7 mozilla::net::TRRService::Init() /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:159:9 (libxul.so+0xcad53e)
[task 2020-07-14T11:20:27.762Z] 11:20:27     INFO -  PID 18250 |     #8 nsDNSService::Init() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:771:7 (libxul.so+0xcb6416)
[task 2020-07-14T11:20:27.762Z] 11:20:27     INFO -  PID 18250 |     #9 operator() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:602:11 (libxul.so+0xcb55a7)
[task 2020-07-14T11:20:27.763Z] 11:20:27     INFO -  PID 18250 |     #10 nsDNSService::GetSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:620:7 (libxul.so+0xcb55a7)
[task 2020-07-14T11:20:27.763Z] 11:20:27     INFO -  PID 18250 |     #11 nsDNSService::GetXPCOMSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0xcb5350)
[task 2020-07-14T11:20:27.763Z] 11:20:27     INFO -  PID 18250 |     #12 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:9023:36 (libxul.so+0xa6cc88)
[task 2020-07-14T11:20:27.763Z] 11:20:27     INFO -  PID 18250 |     #13 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11982:10 (libxul.so+0xa6bcf0)
[task 2020-07-14T11:20:27.764Z] 11:20:27     INFO -  PID 18250 |     #14 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xa81cf3)
[task 2020-07-14T11:20:27.764Z] 11:20:27     INFO -  PID 18250 |     #15 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1368:17 (libxul.so+0xa81cf3)
[task 2020-07-14T11:20:27.764Z] 11:20:27     INFO -  PID 18250 |     #16 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1553:10 (libxul.so+0xa7cece)
[task 2020-07-14T11:20:27.764Z] 11:20:27     INFO -  PID 18250 |     #17 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xa84bfd)
[task 2020-07-14T11:20:27.764Z] 11:20:27     INFO -  PID 18250 |     #18 xpc::CIGSHelper(JSContext*, unsigned int, JS::Value*, bool) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:584:10 (libxul.so+0x1856b4e)
[task 2020-07-14T11:20:27.765Z] 11:20:27     INFO -  PID 18250 |     #19 xpc::CID_GetService(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSID.cpp:609:10 (libxul.so+0x18567e7)
[task 2020-07-14T11:20:27.765Z] 11:20:27     INFO -  PID 18250 |     #20 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.765Z] 11:20:27     INFO -  PID 18250 |     #21 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.765Z] 11:20:27     INFO -  PID 18250 |     #22 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.766Z] 11:20:27     INFO -  PID 18250 |     #23 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.766Z] 11:20:27     INFO -  PID 18250 |     #24 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.766Z] 11:20:27     INFO -  PID 18250 |     #25 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.766Z] 11:20:27     INFO -  PID 18250 |     #26 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x63ed4ba)
[task 2020-07-14T11:20:27.767Z] 11:20:27     INFO -  PID 18250 |     #27 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x63ed7d1)
[task 2020-07-14T11:20:27.767Z] 11:20:27     INFO -  PID 18250 |     #28 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:384:10 (libxul.so+0x654fa53)
[task 2020-07-14T11:20:27.767Z] 11:20:27     INFO -  PID 18250 |     #29 JS_ExecuteScript(JSContext*, JS::Handle<JSScript*>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:417:10 (libxul.so+0x654fb42)
[task 2020-07-14T11:20:27.767Z] 11:20:27     INFO -  PID 18250 |     #30 Load(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:382:12 (libxul.so+0x187f795)
[task 2020-07-14T11:20:27.768Z] 11:20:27     INFO -  PID 18250 |     #31 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.768Z] 11:20:27     INFO -  PID 18250 |     #32 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x63eafc3)
[task 2020-07-14T11:20:27.768Z] 11:20:27     INFO -  PID 18250 |     #33 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.768Z] 11:20:27     INFO -  PID 18250 |     #34 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.768Z] 11:20:27     INFO -  PID 18250 |     #35 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0x63dfe7b)
[task 2020-07-14T11:20:27.769Z] 11:20:27     INFO -  PID 18250 |     #36 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.769Z] 11:20:27     INFO -  PID 18250 |     #37 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x63eb970)
[task 2020-07-14T11:20:27.769Z] 11:20:27     INFO -  PID 18250 |     #38 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.769Z] 11:20:27     INFO -  PID 18250 |     #39 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x63ec0f7)
[task 2020-07-14T11:20:27.770Z] 11:20:27     INFO -  PID 18250 |     #40 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:3100:10 (libxul.so+0x6bf9b0b)
[task 2020-07-14T11:20:27.770Z] 11:20:27     INFO -  PID 18250 |     #41 <null> <null> (0x7fb4a31f9ca8)
[task 2020-07-14T11:20:27.770Z] 11:20:27     INFO -  PID 18250 |     #42 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3378:40 (libxul.so+0x63e062a)
[task 2020-07-14T11:20:27.770Z] 11:20:27     INFO -  PID 18250 |     #43 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x63d2404)
[task 2020-07-14T11:20:27.771Z] 11:20:27     INFO -  PID 18250 |     #44 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x63ed4ba)
[task 2020-07-14T11:20:27.771Z] 11:20:27     INFO -  PID 18250 |     #45 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x63ed7d1)
[task 2020-07-14T11:20:27.772Z] 11:20:27     INFO -  PID 18250 |     #46 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:497:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.772Z] 11:20:27     INFO -  PID 18250 |     #47 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:505:10 (libxul.so+0x65506e2)
[task 2020-07-14T11:20:27.772Z] 11:20:27     INFO -  PID 18250 |     #48 ProcessArgs /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:958:11 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.772Z] 11:20:27     INFO -  PID 18250 |     #49 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1347:14 (libxul.so+0x1861746)
[task 2020-07-14T11:20:27.773Z] 11:20:27     INFO -  PID 18250 |     #50 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x62c305b)
[task 2020-07-14T11:20:27.773Z] 11:20:27     INFO -  PID 18250 |     #51 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-07-14T11:20:27.774Z] 11:20:27     INFO -  PID 18250 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/dns/TRRServiceBase.cpp:71:22 in CheckURIPrefs
[task 2020-07-14T11:20:27.774Z] 11:20:27     INFO -  PID 18250 | ==================

---

## Comment 1 by kershaw@mozilla.com
*2020-07-14T15:32:58Z*

I'll work on this one.

---

## Comment 2 by kershaw@mozilla.com
*2020-07-15T09:00:26Z*

Created attachment 9163720
Bug 1652762 - Make mURISetByDetection an Atomic, r=dragana

---

## Comment 3 by orangefactor@bots.tld
*2020-07-20T06:18:54Z*

3 failures in 4014 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-central: 1
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1652762&startday=2020-07-13&endday=2020-07-19&tree=all

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-20T08:20:37Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/9994bb77c60e
Make mURISetByDetection an Atomic, r=necko-reviewers,valentin

---

## Comment 5 by nbeleuzu@mozilla.com
*2020-07-20T14:17:19Z*

https://hg.mozilla.org/mozilla-central/rev/9994bb77c60e

---
