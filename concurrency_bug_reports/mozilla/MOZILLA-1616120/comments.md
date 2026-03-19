# Comments for MOZILLA-1616120

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-02-17T20:34:52Z*

**Filed by:** apavel [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=289262244&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/W7iXe9POTDi4M8eXMTKtqg/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-02-17T20:14:45.330Z] 20:14:45     INFO -  TEST-START | xpcshell.ini:toolkit/components/search/tests/xpcshell/test_searchSuggest.js
[task 2020-02-17T20:14:57.660Z] 20:14:57  WARNING -  TEST-UNEXPECTED-FAIL | xpcshell.ini:toolkit/components/search/tests/xpcshell/test_searchSuggest.js | xpcshell return code: -6
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  TEST-INFO took 12332ms
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  >>>>>>>
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  (xpcshell/head.js) | test MAIN run_test pending (1)
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  (xpcshell/head.js) | test run_next_test 0 pending (2)
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  (xpcshell/head.js) | test MAIN run_test finished (2)
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  running event loop
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  xpcshell.ini:toolkit/components/search/tests/xpcshell/test_searchSuggest.js | Starting setup
[task 2020-02-17T20:14:57.660Z] 20:14:57     INFO -  (xpcshell/head.js) | test setup pending (2)
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | 1581970487272	addons.xpi	WARN	List of valid built-in add-ons could not be parsed.: [Exception... "Component returned failure code: 0xc1f30001 (NS_ERROR_NOT_INITIALIZED) [nsIXPCComponents_Utils.readUTF8URI]"  nsresult: "0xc1f30001 (NS_ERROR_NOT_INITIALIZED)"  location: "JS frame :: resource://gre/modules/addons/XPIProvider.jsm :: startup :: line 2372"  data: no] Stack trace: startup()@resource://gre/modules/addons/XPIProvider.jsm:2372
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | callProvider()@resource://gre/modules/AddonManager.jsm:215
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | _startProvider()@resource://gre/modules/AddonManager.jsm:587
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | startup()@resource://gre/modules/AddonManager.jsm:811
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | startup()@resource://gre/modules/AddonManager.jsm:3482
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | observe()@resource://gre/modules/addonManager.js:87
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | promiseStartupManager()@resource://testing-common/AddonTestUtils.jsm:1003
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | setup()@/builds/worker/workspace/build/tests/xpcshell/tests/toolkit/components/search/tests/xpcshell/test_searchSuggest.js:37
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | run_next_test/_run_next_test/<()@/builds/worker/workspace/build/tests/xpcshell/head.js:1567
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | _run_next_test()@/builds/worker/workspace/build/tests/xpcshell/head.js:1567
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | run()@/builds/worker/workspace/build/tests/xpcshell/head.js:735
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | _do_main()@/builds/worker/workspace/build/tests/xpcshell/head.js:246
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | _execute_test()@/builds/worker/workspace/build/tests/xpcshell/head.js:573
[task 2020-02-17T20:14:57.663Z] 20:14:57     INFO -  PID 12698 | -e:1
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  "CONSOLE_MESSAGE: (info) 1581970487272	addons.xpi	WARN	List of valid built-in add-ons could not be parsed.: [Exception... "Component returned failure code: 0xc1f30001 (NS_ERROR_NOT_INITIALIZED) [nsIXPCComponents_Utils.readUTF8URI]"  nsresult: "0xc1f30001 (NS_ERROR_NOT_INITIALIZED)"  location: "JS frame :: resource://gre/modules/addons/XPIProvider.jsm :: startup :: line 2372"  data: no] Stack trace: startup()@resource://gre/modules/addons/XPIProvider.jsm:2372
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  callProvider()@resource://gre/modules/AddonManager.jsm:215
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  _startProvider()@resource://gre/modules/AddonManager.jsm:587
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  startup()@resource://gre/modules/AddonManager.jsm:811
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  startup()@resource://gre/modules/AddonManager.jsm:3482
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  observe()@resource://gre/modules/addonManager.js:87
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  promiseStartupManager()@resource://testing-common/AddonTestUtils.jsm:1003
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  setup()@/builds/worker/workspace/build/tests/xpcshell/tests/toolkit/components/search/tests/xpcshell/test_searchSuggest.js:37
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  run_next_test/_run_next_test/<()@/builds/worker/workspace/build/tests/xpcshell/head.js:1567
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  _run_next_test()@/builds/worker/workspace/build/tests/xpcshell/head.js:1567
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  run()@/builds/worker/workspace/build/tests/xpcshell/head.js:735
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  _do_main()@/builds/worker/workspace/build/tests/xpcshell/head.js:246
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  _execute_test()@/builds/worker/workspace/build/tests/xpcshell/head.js:573
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  -e:1"
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  (xpcshell/head.js) | test run_next_test 0 finished (2)
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  (xpcshell/head.js) | test run_next_test 1 pending (2)
[task 2020-02-17T20:14:57.668Z] 20:14:57     INFO -  (xpcshell/head.js) | test setup finished (2)

[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  "CONSOLE_MESSAGE: (info) getSubmission: Out data: "delayed+""
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 | ==================
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 | WARNING: ThreadSanitizer: data race (pid=12698)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |   Read of size 1 at 0x7b5c000a3ae6 by thread T4:
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #0 OnMsgInputClosed /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:1974:12 (libxul.so+0xbcad6d)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #1 mozilla::net::nsSocketTransport::OnInputClosed(nsresult) /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.h:424:7 (libxul.so+0xbcad6d)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #2 mozilla::net::nsSocketInputStream::CloseWithStatus(nsresult) /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:441:34 (libxul.so+0xbcb529)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #3 mozilla::net::nsSocketInputStream::Close() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:304:39 (libxul.so+0xbca483)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #4 mozilla::net::nsSocketInputStream::Release() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:299:29 (libxul.so+0xbca35f)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #5 assign_assuming_AddRef /builds/worker/workspace/build/src/obj-firefox/dist/include/nsCOMPtr.h:366:7 (libxul.so+0xa2ea4c)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #6 assign_assuming_AddRef /builds/worker/workspace/build/src/obj-firefox/dist/include/nsCOMPtr.h:389:20 (libxul.so+0xa2ea4c)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #7 operator= /builds/worker/workspace/build/src/obj-firefox/dist/include/nsCOMPtr.h:685:5 (libxul.so+0xa2ea4c)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #8 nsAStreamCopier::Process() /builds/worker/workspace/build/src/xpcom/io/nsStreamUtils.cpp:345:17 (libxul.so+0xa2ea4c)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #9 Run /builds/worker/workspace/build/src/xpcom/io/nsStreamUtils.cpp:417:5 (libxul.so+0xa2cb51)
[task 2020-02-17T20:14:57.802Z] 20:14:57     INFO -  PID 12698 |     #10 non-virtual thunk to nsAStreamCopier::Run() /builds/worker/workspace/build/src/xpcom/io/nsStreamUtils.cpp (libxul.so+0xa2cb51)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xa6d673)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/workspace/build/src/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xa72272)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #13 mozilla::net::nsSocketTransportService::Run() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp:1135:11 (libxul.so+0xbde6b3)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #14 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0xbdfbc9)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #15 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xa6d673)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #16 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/workspace/build/src/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xa72272)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #17 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/workspace/build/src/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x12adbbe)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #18 RunInternal /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #19 RunHandler /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #20 MessageLoop::Run() /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #21 nsThread::ThreadFunc(void*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:464:10 (libxul.so+0xa69db5)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #22 _pt_root /builds/worker/workspace/build/src/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x46a4f)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |   Previous write of size 1 at 0x7b5c000a3ae6 by main thread:
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #0 mozilla::net::nsSocketTransport::OpenOutputStream(unsigned int, unsigned int, unsigned int, nsIOutputStream**) /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:2646:17 (libxul.so+0xbd55d3)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #1 non-virtual thunk to mozilla::net::nsSocketTransport::OpenOutputStream(unsigned int, unsigned int, unsigned int, nsIOutputStream**) /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp (libxul.so+0xbd5716)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #2 NS_InvokeByIndex /builds/worker/workspace/build/src/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xa8df65)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #3 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:947:10 (libxul.so+0x188b5f1)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #4 CallJSNative /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:477:13 (libxul.so+0x64567e8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #5 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:569:12 (libxul.so+0x64567e8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #6 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:632:10 (libxul.so+0x64577fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #7 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:636:10 (libxul.so+0x64576d0)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #8 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/workspace/build/src/js/src/jit/BaselineIC.cpp:2910:10 (libxul.so+0x6ca0cbe)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #9 <null> <null> (0x7ff441be5e88)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #10 js::RunScript(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:434:32 (libxul.so+0x6439874)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #11 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:604:13 (libxul.so+0x6456c4e)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #12 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:632:10 (libxul.so+0x64577fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #13 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:649:8 (libxul.so+0x64578aa)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #14 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/workspace/build/src/js/src/jsapi.cpp:2734:10 (libxul.so+0x650a95d)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #15 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCWrappedJSClass.cpp:959:17 (libxul.so+0x18826b8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #16 PrepareAndDispatch /builds/worker/workspace/build/src/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:125:37 (libxul.so+0xa8efb4)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #17 SharedStub <null> (libxul.so+0xa8e262)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #18 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xa6d673)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #19 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/workspace/build/src/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xa72272)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #20 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/workspace/build/src/xpcom/threads/nsThreadManager.cpp:694:36)> /builds/worker/workspace/build/src/obj-firefox/dist/include/nsThreadUtils.h:342:25 (libxul.so+0xa71cf2)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #21 nsThreadManager::SpinEventLoopUntilInternal(nsINestedEventLoopCondition*, bool) /builds/worker/workspace/build/src/xpcom/threads/nsThreadManager.cpp:694:8 (libxul.so+0xa71cf2)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #22 nsThreadManager::SpinEventLoopUntil(nsINestedEventLoopCondition*) /builds/worker/workspace/build/src/xpcom/threads/nsThreadManager.cpp:673:10 (libxul.so+0xa71b77)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #23 NS_InvokeByIndex /builds/worker/workspace/build/src/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xa8df65)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #24 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:947:10 (libxul.so+0x188b5f1)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #25 CallJSNative /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:477:13 (libxul.so+0x64567e8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #26 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:569:12 (libxul.so+0x64567e8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #27 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:632:10 (libxul.so+0x64577fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #28 CallFromStack /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:636:10 (libxul.so+0x64496a8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #29 Interpret(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:3049:16 (libxul.so+0x64496a8)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #30 js::RunScript(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:449:10 (libxul.so+0x64398fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #31 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:604:13 (libxul.so+0x6456c4e)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #32 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:632:10 (libxul.so+0x64577fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #33 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:636:10 (libxul.so+0x64576d0)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #34 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/workspace/build/src/js/src/jit/BaselineIC.cpp:2910:10 (libxul.so+0x6ca0cbe)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #35 <null> <null> (0x7ff441be5e88)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #36 Interpret(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:1935:17 (libxul.so+0x643ae61)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #37 js::RunScript(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:449:10 (libxul.so+0x64398fb)
[task 2020-02-17T20:14:57.803Z] 20:14:57     INFO -  PID 12698 |     #38 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value const&, js::AbstractFramePtr, JS::Value*) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:825:13 (libxul.so+0x6458f47)
[task 2020-02-17T20:14:57.805Z] 20:14:57     INFO -  PID 12698 |     #39 js::Execute(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value*) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:858:10 (libxul.so+0x645929d)
[task 2020-02-17T20:14:57.814Z] 20:14:57     INFO -  PID 12698 |     #40 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/workspace/build/src/js/src/vm/CompilationAndEvaluation.cpp:568:10 (libxul.so+0x65c0ba0)
[task 2020-02-17T20:14:57.814Z] 20:14:57     INFO -  PID 12698 |     #41 JS::EvaluateDontInflate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/workspace/build/src/js/src/vm/CompilationAndEvaluation.cpp:600:10 (libxul.so+0x65c0ba0)
[task 2020-02-17T20:14:57.814Z] 20:14:57     INFO -  PID 12698 |     #42 ProcessArgs /builds/worker/workspace/build/src/js/xpconnect/src/XPCShellImpl.cpp:1001:11 (libxul.so+0x1877c67)
[task 2020-02-17T20:14:57.814Z] 20:14:57     INFO -  PID 12698 |     #43 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCShellImpl.cpp:1401:14 (libxul.so+0x1877c67)
[task 2020-02-17T20:14:57.814Z] 20:14:57     INFO -  PID 12698 |     #44 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x632f65b)
[task 2020-02-17T20:14:57.815Z] 20:14:57     INFO -  PID 12698 |     #45 main /builds/worker/workspace/build/src/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc82d6)
[task 2020-02-17T20:14:57.815Z] 20:14:57     INFO -  PID 12698 |   Location is heap block of size 792 at 0x7b5c000a3a00 allocated by thread T4:
[task 2020-02-17T20:14:57.815Z] 20:14:57     INFO -  PID 12698 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (xpcshell+0x55864)
[task 2020-02-17T20:14:57.815Z] 20:14:57     INFO -  PID 12698 |     #1 moz_xmalloc /builds/worker/workspace/build/src/memory/mozalloc/mozalloc.cpp:52:15 (xpcshell+0xc85b8)
[task 2020-02-17T20:14:57.815Z] 20:14:57     INFO -  PID 12698 |     #2 operator new /builds/worker/workspace/build/src/obj-firefox/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xbc2e97)
[task 2020-02-17T20:14:57.816Z] 20:14:57     INFO -  PID 12698 |     #3 mozilla::net::nsServerSocket::CreateClientTransport(PRFileDesc*, mozilla::net::NetAddr const&) /builds/worker/workspace/build/src/netwerk/base/nsServerSocket.cpp:141:37 (libxul.so+0xbc2e97)
[task 2020-02-17T20:14:57.816Z] 20:14:57     INFO -  PID 12698 |     #4 mozilla::net::nsServerSocket::OnSocketReady(PRFileDesc*, short) /builds/worker/workspace/build/src/netwerk/base/nsServerSocket.cpp:191:3 (libxul.so+0xbc3321)
[task 2020-02-17T20:14:57.816Z] 20:14:57     INFO -  PID 12698 |     #5 mozilla::net::nsSocketTransportService::DoPollIteration(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator>*) /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0xbdf27f)
[task 2020-02-17T20:14:57.816Z] 20:14:57     INFO -  PID 12698 |     #6 mozilla::net::nsSocketTransportService::Run() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp:1095:7 (libxul.so+0xbde424)
[task 2020-02-17T20:14:57.816Z] 20:14:57     INFO -  PID 12698 |     #7 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0xbdfbc9)
[task 2020-02-17T20:14:57.818Z] 20:14:57     INFO -  PID 12698 |     #8 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xa6d673)
[task 2020-02-17T20:14:57.818Z] 20:14:57     INFO -  PID 12698 |     #9 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/workspace/build/src/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xa72272)
[task 2020-02-17T20:14:57.818Z] 20:14:57     INFO -  PID 12698 |     #10 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/workspace/build/src/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x12adbbe)
[task 2020-02-17T20:14:57.818Z] 20:14:57     INFO -  PID 12698 |     #11 RunInternal /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.818Z] 20:14:57     INFO -  PID 12698 |     #12 RunHandler /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.819Z] 20:14:57     INFO -  PID 12698 |     #13 MessageLoop::Run() /builds/worker/workspace/build/src/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x1240f1c)
[task 2020-02-17T20:14:57.826Z] 20:14:57     INFO -  PID 12698 |     #14 nsThread::ThreadFunc(void*) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:464:10 (libxul.so+0xa69db5)
[task 2020-02-17T20:14:57.826Z] 20:14:57     INFO -  PID 12698 |     #15 _pt_root /builds/worker/workspace/build/src/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x46a4f)
[task 2020-02-17T20:14:57.826Z] 20:14:57     INFO -  PID 12698 |   Thread T4 'Socket Thread' (tid=12703, running) created by main thread at:
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (xpcshell+0x5714b)
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #1 _PR_CreateThread /builds/worker/workspace/build/src/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3dc53)
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #2 PR_CreateThread /builds/worker/workspace/build/src/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x32152)
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/workspace/build/src/xpcom/threads/nsThread.cpp:670:8 (libxul.so+0xa6b24a)
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/workspace/build/src/xpcom/threads/nsThreadManager.cpp:621:12 (libxul.so+0xa71975)
[task 2020-02-17T20:14:57.827Z] 20:14:57     INFO -  PID 12698 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, nsIRunnable*, unsigned int) /builds/worker/workspace/build/src/xpcom/threads/nsThreadUtils.cpp:139:57 (libxul.so+0xa73a68)
[task 2020-02-17T20:14:57.828Z] 20:14:57     INFO -  PID 12698 |     #6 NS_NewNamedThread<14> /builds/worker/workspace/build/src/obj-firefox/dist/include/nsThreadUtils.h:65:10 (libxul.so+0xbdd0e6)
[task 2020-02-17T20:14:57.828Z] 20:14:57     INFO -  PID 12698 |     #7 mozilla::net::nsSocketTransportService::Init() /builds/worker/workspace/build/src/netwerk/base/nsSocketTransportService2.cpp:728:7 (libxul.so+0xbdd0e6)
[task 2020-02-17T20:14:57.828Z] 20:14:57     INFO -  PID 12698 |     #8 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/build/src/obj-firefox/xpcom/components/StaticComponents.cpp:8842:7 (libxul.so+0xa32b09)
[task 2020-02-17T20:14:57.828Z] 20:14:57     INFO -  PID 12698 |     #9 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/build/src/obj-firefox/xpcom/components/StaticComponents.cpp:11204:10 (libxul.so+0xa30120)
[task 2020-02-17T20:14:57.829Z] 20:14:57     INFO -  PID 12698 |     #10 CreateInstance /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xa4740d)
[task 2020-02-17T20:14:57.829Z] 20:14:57     INFO -  PID 12698 |     #11 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xa4740d)
[task 2020-02-17T20:14:57.829Z] 20:14:57     INFO -  PID 12698 |     #12 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xa42475)
[task 2020-02-17T20:14:57.829Z] 20:14:57     INFO -  PID 12698 |     #13 CallGetService /builds/worker/workspace/build/src/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xa4a9ca)
[task 2020-02-17T20:14:57.829Z] 20:14:57     INFO -  PID 12698 |     #14 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /builds/worker/workspace/build/src/xpcom/components/nsComponentManagerUtils.cpp:253:21 (libxul.so+0xa4a9ca)
[task 2020-02-17T20:14:57.830Z] 20:14:57     INFO -  PID 12698 |     #15 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /builds/worker/workspace/build/src/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0x9917c7)
[task 2020-02-17T20:14:57.830Z] 20:14:57     INFO -  PID 12698 |     #16 operator= /builds/worker/workspace/build/src/obj-firefox/dist/include/nsCOMPtr.h:763:5 (libxul.so+0xb84db9)
[task 2020-02-17T20:14:57.830Z] 20:14:57     INFO -  PID 12698 |     #17 InitializeSocketTransportService /builds/worker/workspace/build/src/netwerk/base/nsIOService.cpp:359:29 (libxul.so+0xb84db9)
[task 2020-02-17T20:14:57.830Z] 20:14:57     INFO -  PID 12698 |     #18 mozilla::net::nsIOService::SetOffline(bool) /builds/worker/workspace/build/src/netwerk/base/nsIOService.cpp:1208:7 (libxul.so+0xb84db9)
[task 2020-02-17T20:14:57.831Z] 20:14:57     INFO -  PID 12698 |     #19 mozilla::net::nsIOService::Init() /builds/worker/workspace/build/src/netwerk/base/nsIOService.cpp:302:3 (libxul.so+0xb8450e)
[task 2020-02-17T20:14:57.831Z] 20:14:57     INFO -  PID 12698 |     #20 mozilla::net::nsIOService::GetInstance() /builds/worker/workspace/build/src/netwerk/base/nsIOService.cpp:415:9 (libxul.so+0xb85cfe)
[task 2020-02-17T20:14:57.831Z] 20:14:57     INFO -  PID 12698 |     #21 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/build/src/obj-firefox/xpcom/components/StaticComponents.cpp:8084:48 (libxul.so+0xa3066b)
[task 2020-02-17T20:14:57.832Z] 20:14:57     INFO -  PID 12698 |     #22 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/build/src/obj-firefox/xpcom/components/StaticComponents.cpp:11204:10 (libxul.so+0xa30120)
[task 2020-02-17T20:14:57.832Z] 20:14:57     INFO -  PID 12698 |     #23 CreateInstance /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xa4740d)
[task 2020-02-17T20:14:57.832Z] 20:14:57     INFO -  PID 12698 |     #24 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xa4740d)
[task 2020-02-17T20:14:57.832Z] 20:14:57     INFO -  PID 12698 |     #25 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xa42475)
[task 2020-02-17T20:14:57.833Z] 20:14:57     INFO -  PID 12698 |     #26 CallGetService(char const*, nsID const&, void**) /builds/worker/workspace/build/src/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xa4a4dd)
[task 2020-02-17T20:14:57.833Z] 20:14:57     INFO -  PID 12698 |     #27 CallGetService<nsIIOService> /builds/worker/workspace/build/src/obj-firefox/dist/include/nsServiceManagerUtils.h:72:10 (libxul.so+0x1b91f26)
[task 2020-02-17T20:14:57.833Z] 20:14:57     INFO -  PID 12698 |     #28 Init /builds/worker/workspace/build/src/caps/nsScriptSecurityManager.cpp:1374:17 (libxul.so+0x1b91f26)
[task 2020-02-17T20:14:57.833Z] 20:14:57     INFO -  PID 12698 |     #29 nsScriptSecurityManager::InitStatics() /builds/worker/workspace/build/src/caps/nsScriptSecurityManager.cpp:1435:28 (libxul.so+0x1b91f26)
[task 2020-02-17T20:14:57.834Z] 20:14:57     INFO -  PID 12698 |     #30 nsXPConnect::InitStatics() /builds/worker/workspace/build/src/js/xpconnect/src/nsXPConnect.cpp:153:3 (libxul.so+0x1893800)
[task 2020-02-17T20:14:57.834Z] 20:14:57     INFO -  PID 12698 |     #31 xpcModuleCtor() /builds/worker/workspace/build/src/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x1867faf)
[task 2020-02-17T20:14:57.835Z] 20:14:57     INFO -  PID 12698 |     #32 nsLayoutModuleInitialize() /builds/worker/workspace/build/src/layout/build/nsLayoutModule.cpp:108:7 (libxul.so+0x4e91da7)
[task 2020-02-17T20:14:57.835Z] 20:14:57     INFO -  PID 12698 |     #33 nsComponentManagerImpl::Init() /builds/worker/workspace/build/src/xpcom/components/nsComponentManager.cpp:482:5 (libxul.so+0xa42ee1)
[task 2020-02-17T20:14:57.836Z] 20:14:57     INFO -  PID 12698 |     #34 NS_InitXPCOM /builds/worker/workspace/build/src/xpcom/build/XPCOMInit.cpp:447:51 (libxul.so+0xaa0b36)
[task 2020-02-17T20:14:57.836Z] 20:14:57     INFO -  PID 12698 |     #35 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCShellImpl.cpp:1251:10 (libxul.so+0x1876ee3)
[task 2020-02-17T20:14:57.836Z] 20:14:57     INFO -  PID 12698 |     #36 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x632f65b)
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  PID 12698 |     #37 main /builds/worker/workspace/build/src/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc82d6)
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  PID 12698 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/build/src/netwerk/base/nsSocketTransport2.cpp:1974:12 in OnMsgInputClosed
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  PID 12698 | ==================
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  <<<<<<<
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  INFO | Result summary:
[task 2020-02-17T20:14:57.837Z] 20:14:57     INFO -  INFO | Passed: 494
[task 2020-02-17T20:14:57.837Z] 20:14:57  WARNING -  INFO | Failed: 1
[task 2020-02-17T20:14:57.837Z] 20:14:57  WARNING -  One or more unittests failed.
[task 2020-02-17T20:14:57.838Z] 20:14:57     INFO -  INFO | Todo: 4
[task 2020-02-17T20:14:57.838Z] 20:14:57     INFO -  INFO | Retried: 2
[task 2020-02-17T20:14:57.838Z] 20:14:57     INFO -  SUITE-END | took 1861s
[task 2020-02-17T20:14:57.838Z] 20:14:57     INFO -  Node moz-http2 server shutting down ...
[task 2020-02-17T20:14:57.864Z] 20:14:57    ERROR - Return code: 1
[task 2020-02-17T20:14:57.864Z] 20:14:57     INFO - TinderboxPrint: xpcshell-xpcshell<br/>494/<em class="testfail">1</em>/4
[task 2020-02-17T20:14:57.865Z] 20:14:57  WARNING - # TBPL FAILURE #
[task 2020-02-17T20:14:57.865Z] 20:14:57  WARNING - setting return code to 2

---

## Comment 1 by apavel@mozilla.com
*2020-02-17T20:35:32Z*

Christian is this something you can look into? happens on linux64-tsan opt

---

## Comment 2 by choller@mozilla.com
*2020-02-18T10:11:42Z*

This is an automated crash issue comment:

Summary: ThreadSanitizer: data race [@ OnMsgInputClosed] vs. [@ mozilla::net::nsSocketTransport::OpenOutputStream]
Build version: autoland revision 517de066cc6f8b6823b64b694204ee423511613b

For detailed crash information, see attachment.

This looks like a race on `mOutputClosed` between closing an output stream and opening one.

---

## Comment 3 by choller@mozilla.com
*2020-02-18T10:11:43Z*

Created attachment 9127227
Detailed Crash Information

---

## Comment 4 by orangefactor@bots.tld
*2020-02-24T06:11:42Z*

4 failures in 4045 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4

Platform breakdown:
* linux64-tsan: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-02-17&endday=2020-02-23&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2020-03-02T06:02:47Z*

6 failures in 5233 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* try: 1

Platform breakdown:
* linux64-tsan: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-02-24&endday=2020-03-01&tree=all

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2020-03-03T12:10:14Z*

The priority flag is not set for this bug.
:mayhemer, could you have a look please?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#workflow.2Fno_priority.py).

---

## Comment 7 by honzab.moz@firemni.cz
*2020-03-06T16:56:17Z*

This is again the TCP socket DOM API being used.  There are bug 1606864 and bug 1606647 about the same thing.

---

## Comment 8 by orangefactor@bots.tld
*2020-03-16T06:40:14Z*

1 failures in 5336 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-03-09&endday=2020-03-15&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2020-06-01T06:49:29Z*

1 failures in 5458 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-05-25&endday=2020-05-31&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2020-06-15T06:40:15Z*

1 failures in 5211 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-06-08&endday=2020-06-14&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2020-06-29T06:28:59Z*

4 failures in 5252 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-06-22&endday=2020-06-28&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2020-08-17T06:22:51Z*

1 failures in 3601 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-08-10&endday=2020-08-16&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2020-09-07T06:29:41Z*

1 failures in 2984 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-08-31&endday=2020-09-06&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2020-10-05T06:31:14Z*

1 failures in 4195 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-09-28&endday=2020-10-04&tree=all

---

## Comment 15 by orangefactor@bots.tld
*2020-10-19T06:44:14Z*

1 failures in 3694 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616120&startday=2020-10-12&endday=2020-10-18&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2020-11-16T06:43:40Z*

1 failures in 4040 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2020-11-09&endday=2020-11-15&tree=all

---

## Comment 17 by aryx.bugmail@gmx-topmail.de
*2020-11-20T17:43:33Z*

*** Bug 1633599 has been marked as a duplicate of this bug. ***

---

## Comment 18 by orangefactor@bots.tld
*2020-11-23T06:21:29Z*

6 failures in 4810 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* autoland: 5

Platform breakdown:
* linux1804-64-tsan: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2020-11-16&endday=2020-11-22&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2020-11-30T06:19:52Z*

6 failures in 1479 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 3

Platform breakdown:
* linux1804-64-tsan: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2020-11-23&endday=2020-11-29&tree=all

---

## Comment 20 by orangefactor@bots.tld
*2020-12-07T06:04:37Z*

9 failures in 3712 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 3

Platform breakdown:
* linux1804-64-tsan: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2020-11-30&endday=2020-12-06&tree=all

---

## Comment 21 by orangefactor@bots.tld
*2021-01-11T06:06:59Z*

1 failures in 2956 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2021-01-04&endday=2021-01-10&tree=all

---

## Comment 22 by orangefactor@bots.tld
*2021-01-18T06:16:22Z*

1 failures in 3810 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2021-01-11&endday=2021-01-17&tree=all

---

## Comment 23 by choller@mozilla.com
*2021-01-18T09:54:20Z*

Alexis, can you look into this? Looks like it is happening intermittently on ESR, not sure if Nightly is still affected or if it was fixed in another bug. We might have to add a suppression.

---

## Comment 24 by a.beingessner@gmail.com
*2021-01-19T17:50:26Z*

Created attachment 9197993
Bug 1616120 - add supression for esr78. r?decoder

---

## Comment 25 by a.beingessner@gmail.com
*2021-01-19T17:51:49Z*

Comment on attachment 9197993
Bug 1616120 - add supression for esr78. r?decoder

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Suppressing an intermittent on esr78
* **User impact if declined**: none
* **Fix Landed on Version**: n/a
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: it's just "disabling" a test
* **String or UUID changes made by this patch**:

---

## Comment 26 by jcristau@mozilla.com
*2021-01-28T17:56:03Z*

Comment on attachment 9197993
Bug 1616120 - add supression for esr78. r?decoder

I think we can uplift this as "not part of the build"

---

## Comment 27 by orangefactor@bots.tld
*2021-02-15T06:17:11Z*

2 failures in 4322 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2

Platform and build breakdown:
* linux1804-64-tsan: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1616120&startday=2021-02-08&endday=2021-02-14&tree=all

---

## Comment 28 by ryanvm@gmail.com
*2021-02-16T23:28:17Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/598091ee313c

---
