# Comments for MOZILLA-1809381

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-01-10T06:19:42Z*

**Filed by:** nfay [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=401891568&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/cZDdbr_URvyvZ_XhUMBUDQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2023-01-10T05:20:48.425Z] 05:20:48     INFO -  TEST-START | netwerk/test/unit/test_proxy_pac.js
[task 2023-01-10T05:20:51.319Z] 05:20:51  WARNING -  TEST-UNEXPECTED-FAIL | netwerk/test/unit/test_proxy_pac.js | xpcshell return code: -6
[task 2023-01-10T05:20:51.321Z] 05:20:51     INFO -  TEST-INFO took 2883ms
[task 2023-01-10T05:20:51.321Z] 05:20:51     INFO -  >>>>>>>
[task 2023-01-10T05:20:51.321Z] 05:20:51     INFO -  (xpcshell/head.js) | test MAIN run_test pending (1)
[task 2023-01-10T05:20:51.322Z] 05:20:51     INFO -  (xpcshell/head.js) | test run_next_test 0 pending (2)
[task 2023-01-10T05:20:51.322Z] 05:20:51     INFO -  (xpcshell/head.js) | test MAIN run_test finished (2)
[task 2023-01-10T05:20:51.323Z] 05:20:51     INFO -  running event loop
[task 2023-01-10T05:20:51.323Z] 05:20:51     INFO -  netwerk/test/unit/test_proxy_pac.js | Starting test_bug1724345
[task 2023-01-10T05:20:51.324Z] 05:20:51     INFO -  (xpcshell/head.js) | test test_bug1724345 pending (2)
[task 2023-01-10T05:20:51.324Z] 05:20:51     INFO -  (xpcshell/head.js) | test run_next_test 0 finished (2)
[task 2023-01-10T05:20:51.325Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) No chrome package registered for chrome://branding/locale/brand.properties"
[task 2023-01-10T05:20:51.325Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC file installed from data: URI"
[task 2023-01-10T05:20:51.326Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC resolving: example.org"
[task 2023-01-10T05:20:51.326Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC result: null"
[task 2023-01-10T05:20:51.327Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC isInNet: example.org null false"
[task 2023-01-10T05:20:51.327Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC resolving: mozilla.cloudflare-dns.com"
[task 2023-01-10T05:20:51.328Z] 05:20:51     INFO -  TEST-PASS | netwerk/test/unit/test_proxy_pac.js | test_bug1724345 - [test_bug1724345 : 120] should have proper result PAC-alert: PAC resolving: example.org,PAC-alert: PAC result: null,PAC-alert: PAC isInNet: example.org null false,PAC-alert: PAC resolving: mozilla.cloudflare-dns.com - true == true
[task 2023-01-10T05:20:51.329Z] 05:20:51     INFO -  (xpcshell/head.js) | test run_next_test 1 pending (2)
[task 2023-01-10T05:20:51.329Z] 05:20:51     INFO -  (xpcshell/head.js) | test test_bug1724345 finished (2)
[task 2023-01-10T05:20:51.330Z] 05:20:51     INFO -  (xpcshell/head.js) | test run_next_test 1 finished (1)
[task 2023-01-10T05:20:51.330Z] 05:20:51     INFO -  exiting test
[task 2023-01-10T05:20:51.331Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC result: 104.16.249.249"
[task 2023-01-10T05:20:51.331Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC isInNet: mozilla.cloudflare-dns.com 104.16.249.249 false"
[task 2023-01-10T05:20:51.332Z] 05:20:51     INFO -  "CONSOLE_MESSAGE: (info) PAC-alert: PAC resolving: mozilla.cloudflare-dns.com"
[task 2023-01-10T05:20:51.332Z] 05:20:51     INFO -  PID 5120 | ==================
[task 2023-01-10T05:20:51.333Z] 05:20:51     INFO -  PID 5120 | WARNING: ThreadSanitizer: data race (pid=5120)
[task 2023-01-10T05:20:51.334Z] 05:20:51     INFO -  PID 5120 |   Write of size 1 at 0x7b2400006a68 by main thread:
[task 2023-01-10T05:20:51.334Z] 05:20:51     INFO -  PID 5120 |     #0 mozilla::net::DNSServiceBase::ReadPrefs(char const*) /builds/worker/checkouts/gecko/netwerk/dns/DNSServiceBase.cpp:40:22 (libxul.so+0x449036d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.335Z] 05:20:51     INFO -  PID 5120 |     #1 mozilla::net::ChildDNSService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/dns/ChildDNSService.cpp:466:5 (libxul.so+0x44907d8) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.335Z] 05:20:51     INFO -  PID 5120 |     #2 nsPrefBranch::NotifyObserver(char const*, void*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2894:13 (libxul.so+0x4230025) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.336Z] 05:20:51     INFO -  PID 5120 |     #3 NotifyCallbacks(nsTString<char> const&, PrefWrapper const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1871:9 (libxul.so+0x4251d5d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.337Z] 05:20:51     INFO -  PID 5120 |     #4 mozilla::Preferences::ClearUser(char const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp (libxul.so+0x422ce13) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.338Z] 05:20:51     INFO -  PID 5120 |     #5 nsPrefBranch::ClearUserPref(char const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2655:10 (libxul.so+0x422cb40) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.339Z] 05:20:51     INFO -  PID 5120 |     #6 ClearUserPref /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h:102:3 (libxul.so+0x42afbfa) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.339Z] 05:20:51     INFO -  PID 5120 |     #7 non-virtual thunk to mozilla::Preferences::ClearUserPref(char const*) /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h (libxul.so+0x42afbfa)
[task 2023-01-10T05:20:51.340Z] 05:20:51     INFO -  PID 5120 |     #8 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x4212965) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.341Z] 05:20:51     INFO -  PID 5120 |     #9 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:965:10 (libxul.so+0x507ee8d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.349Z] 05:20:51     INFO -  PID 5120 |     #10 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:459:13 (libxul.so+0xbda604b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.349Z] 05:20:51     INFO -  PID 5120 |     #11 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:547:12 (libxul.so+0xbda604b)
[task 2023-01-10T05:20:51.350Z] 05:20:51     INFO -  PID 5120 |     #12 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbd9c19c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.351Z] 05:20:51     INFO -  PID 5120 |     #13 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.351Z] 05:20:51     INFO -  PID 5120 |     #14 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3362:16 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.352Z] 05:20:51     INFO -  PID 5120 |     #15 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.352Z] 05:20:51     INFO -  PID 5120 |     #16 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:579:13 (libxul.so+0xbda6120) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.353Z] 05:20:51     INFO -  PID 5120 |     #17 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6c26) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.354Z] 05:20:51     INFO -  PID 5120 |     #18 js::CallFromStack(JSContext*, JS::CallArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbda6c26)
[task 2023-01-10T05:20:51.354Z] 05:20:51     INFO -  PID 5120 |     #19 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICFallbackStub*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:1591:10 (libxul.so+0xc643f75) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.355Z] 05:20:51     INFO -  PID 5120 |     #20 <null> <null> (0x7f5904222da9)
[task 2023-01-10T05:20:51.355Z] 05:20:51     INFO -  PID 5120 |     #21 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2219:17 (libxul.so+0xbd9055c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.356Z] 05:20:51     INFO -  PID 5120 |     #22 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.356Z] 05:20:51     INFO -  PID 5120 |     #23 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:812:13 (libxul.so+0xbda7dc5) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.357Z] 05:20:51     INFO -  PID 5120 |     #24 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:844:10 (libxul.so+0xbda7f72) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.357Z] 05:20:51     INFO -  PID 5120 |     #25 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:537:10 (libxul.so+0xbe53612) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.358Z] 05:20:51     INFO -  PID 5120 |     #26 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:545:10 (libxul.so+0xbe53612)
[task 2023-01-10T05:20:51.358Z] 05:20:51     INFO -  PID 5120 |     #27 ProcessArgs(mozilla::dom::AutoJSAPI&, char**, int, XPCShellDirProvider*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1014:11 (libxul.so+0x5069ad0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.359Z] 05:20:51     INFO -  PID 5120 |     #28 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1414:16 (libxul.so+0x5068184) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.360Z] 05:20:51     INFO -  PID 5120 |     #29 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0xbb6b6be) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.360Z] 05:20:51     INFO -  PID 5120 |     #30 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:81:27 (xpcshell+0x133c90) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.361Z] 05:20:51     INFO -  PID 5120 |   Previous read of size 1 at 0x7b2400006a68 by thread T17:
[task 2023-01-10T05:20:51.362Z] 05:20:51     INFO -  PID 5120 |     #0 mozilla::net::ChildDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/ChildDNSService.cpp:113:7 (libxul.so+0x448d9d4) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.362Z] 05:20:51     INFO -  PID 5120 |     #1 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/ChildDNSService.cpp:214:10 (libxul.so+0x448f227) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.363Z] 05:20:51     INFO -  PID 5120 |     #2 non-virtual thunk to mozilla::net::ChildDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/ChildDNSService.cpp (libxul.so+0x448f227)
[task 2023-01-10T05:20:51.364Z] 05:20:51     INFO -  PID 5120 |     #3 DNSServiceWrapper::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.h:30:3 (libxul.so+0x44eee61) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.364Z] 05:20:51     INFO -  PID 5120 |     #4 mozilla::net::ProxyAutoConfig::ResolveAddress(nsTSubstring<char> const&, mozilla::net::NetAddr*, unsigned int) /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:246:7 (libxul.so+0x4371b11) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.365Z] 05:20:51     INFO -  PID 5120 |     #5 PACResolve /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:222:24 (libxul.so+0x4394e98) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.365Z] 05:20:51     INFO -  PID 5120 |     #6 PACResolveToString /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:289:8 (libxul.so+0x4394e98)
[task 2023-01-10T05:20:51.366Z] 05:20:51     INFO -  PID 5120 |     #7 mozilla::net::PACDnsResolve(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:327:7 (libxul.so+0x4394e98)
[task 2023-01-10T05:20:51.367Z] 05:20:51     INFO -  PID 5120 |     #8 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:459:13 (libxul.so+0xbda604b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.367Z] 05:20:51     INFO -  PID 5120 |     #9 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:547:12 (libxul.so+0xbda604b)
[task 2023-01-10T05:20:51.368Z] 05:20:51     INFO -  PID 5120 |     #10 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbd9c19c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.369Z] 05:20:51     INFO -  PID 5120 |     #11 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.369Z] 05:20:51     INFO -  PID 5120 |     #12 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3362:16 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.370Z] 05:20:51     INFO -  PID 5120 |     #13 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.371Z] 05:20:51     INFO -  PID 5120 |     #14 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:579:13 (libxul.so+0xbda6120) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.371Z] 05:20:51     INFO -  PID 5120 |     #15 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6dd3) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.372Z] 05:20:51     INFO -  PID 5120 |     #16 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:646:8 (libxul.so+0xbda6dd3)
[task 2023-01-10T05:20:51.373Z] 05:20:51     INFO -  PID 5120 |     #17 JS_CallFunctionName(JSContext*, JS::Handle<JSObject*>, char const*, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:101:10 (libxul.so+0xbe391a3) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.374Z] 05:20:51     INFO -  PID 5120 |     #18 mozilla::net::ProxyAutoConfig::GetProxyForURI(nsTSubstring<char> const&, nsTSubstring<char> const&, nsTSubstring<char>&) /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:684:15 (libxul.so+0x43739a0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.375Z] 05:20:51     INFO -  PID 5120 |     #19 mozilla::net::ProxyAutoConfig::GetProxyForURIWithCallback(nsTSubstring<char> const&, nsTSubstring<char> const&, std::function<void (nsresult, nsTSubstring<char> const&)>&&) /builds/worker/checkouts/gecko/netwerk/base/ProxyAutoConfig.cpp:625:21 (libxul.so+0x4373570) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.375Z] 05:20:51     INFO -  PID 5120 |     #20 mozilla::net::nsPACMan::ProcessPending() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:856:11 (libxul.so+0x43e6c25) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.376Z] 05:20:51     INFO -  PID 5120 |     #21 ProcessPendingQ /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:783:10 (libxul.so+0x43e36b7) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.376Z] 05:20:51     INFO -  PID 5120 |     #22 mozilla::net::nsPACMan::PostQuery(mozilla::net::PendingPACQuery*) /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:498:3 (libxul.so+0x43e36b7)
[task 2023-01-10T05:20:51.377Z] 05:20:51     INFO -  PID 5120 |     #23 mozilla::net::PendingPACQuery::Run() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:355:12 (libxul.so+0x43e35b2) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.378Z] 05:20:51     INFO -  PID 5120 |     #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1191:16 (libxul.so+0x41e3704) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.378Z] 05:20:51     INFO -  PID 5120 |     #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:476:10 (libxul.so+0x41ea046) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.379Z] 05:20:51     INFO -  PID 5120 |     #26 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4eccd58) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.379Z] 05:20:51     INFO -  PID 5120 |     #27 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4de2d07) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.380Z] 05:20:51     INFO -  PID 5120 |     #28 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4de2d07)
[task 2023-01-10T05:20:51.380Z] 05:20:51     INFO -  PID 5120 |     #29 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4de2d07)
[task 2023-01-10T05:20:51.381Z] 05:20:51     INFO -  PID 5120 |     #30 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:383:10 (libxul.so+0x41de992) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.381Z] 05:20:51     INFO -  PID 5120 |     #31 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 2d5d6c35f7be8320daec99f3f953dfd0ce0ebe00)
[task 2023-01-10T05:20:51.382Z] 05:20:51     INFO -  PID 5120 |   Location is heap block of size 144 at 0x7b2400006a50 allocated by main thread:
[task 2023-01-10T05:20:51.382Z] 05:20:51     INFO -  PID 5120 |     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:667:5 (xpcshell+0xb1d21) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.382Z] 05:20:51     INFO -  PID 5120 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (xpcshell+0x133e9b) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.382Z] 05:20:51     INFO -  PID 5120 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x448cec8) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.383Z] 05:20:51     INFO -  PID 5120 |     #3 mozilla::net::ChildDNSService::GetSingleton() /builds/worker/checkouts/gecko/netwerk/dns/ChildDNSService.cpp:46:24 (libxul.so+0x448cec8)
[task 2023-01-10T05:20:51.383Z] 05:20:51     INFO -  PID 5120 |     #4 DNSServiceWrapper::GetSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:628:44 (libxul.so+0x44ce737) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.383Z] 05:20:51     INFO -  PID 5120 |     #5 nsDNSService::GetXPCOMSingleton()::$_16::operator()() const /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:709:16 (libxul.so+0x44cf40c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.384Z] 05:20:51     INFO -  PID 5120 |     #6 nsDNSService::GetXPCOMSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x44cf39d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.384Z] 05:20:51     INFO -  PID 5120 |     #7 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11565:36 (libxul.so+0x419f4d7) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.385Z] 05:20:51     INFO -  PID 5120 |     #8 mozilla::xpcom::StaticModule::CreateInstance(nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12910:10 (libxul.so+0x41a2307) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.385Z] 05:20:51     INFO -  PID 5120 |     #9 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:184:46 (libxul.so+0x41ad728) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.386Z] 05:20:51     INFO -  PID 5120 |     #10 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::detail::BaseMonitorAutoLock<mozilla::Monitor>>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:975:17 (libxul.so+0x41ad728)
[task 2023-01-10T05:20:51.386Z] 05:20:51     INFO -  PID 5120 |     #11 nsComponentManagerImpl::GetService(mozilla::xpcom::ModuleID, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1065:10 (libxul.so+0x41adcd1) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.386Z] 05:20:51     INFO -  PID 5120 |     #12 mozilla::xpcom::GetServiceHelper::operator()(nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:13052:50 (libxul.so+0x41a2f7a) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #13 nsCOMPtr_base::assign_from_helper(nsCOMPtr_helper const&, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:109:7 (libxul.so+0x40d73af) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #14 nsCOMPtr /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:999:5 (libxul.so+0x5056708) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #15 GetServiceImpl /builds/worker/checkouts/gecko/js/xpconnect/src/JSServices.cpp:83:32 (libxul.so+0x5056708)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #16 GetService /builds/worker/checkouts/gecko/js/xpconnect/src/JSServices.cpp:130:8 (libxul.so+0x5056708)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #17 xpc::Services_Resolve(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::PropertyKey>, bool*) /builds/worker/checkouts/gecko/js/xpconnect/src/JSServices.cpp:153:25 (libxul.so+0x5056708)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #18 CallResolveOp /builds/worker/checkouts/gecko/js/src/vm/NativeObject-inl.h:626:8 (libxul.so+0xbf45d82) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #19 NativeLookupOwnPropertyInline<(js::AllowGC)1, (js::LookupResolveMode)1> /builds/worker/checkouts/gecko/js/src/vm/NativeObject-inl.h:738:14 (libxul.so+0xbf45d82)
[task 2023-01-10T05:20:51.387Z] 05:20:51     INFO -  PID 5120 |     #20 NativeGetPropertyInline<(js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2176:10 (libxul.so+0xbf45d82)
[task 2023-01-10T05:20:51.390Z] 05:20:51     INFO -  PID 5120 |     #21 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2224:10 (libxul.so+0xbf45d82)
[task 2023-01-10T05:20:51.390Z] 05:20:51     INFO -  PID 5120 |     #22 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:118:10 (libxul.so+0xc23f7f5) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.391Z] 05:20:51     INFO -  PID 5120 |     #23 js::ForwardingProxyHandler::get(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) const /builds/worker/checkouts/gecko/js/src/proxy/Wrapper.cpp:147:10 (libxul.so+0xc23f7f5)
[task 2023-01-10T05:20:51.392Z] 05:20:51     INFO -  PID 5120 |     #24 js::CrossCompartmentWrapper::get(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) const /builds/worker/checkouts/gecko/js/src/proxy/CrossCompartmentWrapper.cpp:179:19 (libxul.so+0xc224759) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.392Z] 05:20:51     INFO -  PID 5120 |     #25 getInternal /builds/worker/checkouts/gecko/js/src/proxy/Proxy.cpp:497:19 (libxul.so+0xc22f73c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #26 js::Proxy::get(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/proxy/Proxy.cpp:505:10 (libxul.so+0xc22f73c)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #27 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:115:12 (libxul.so+0xbdaa4d7) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #28 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:125:10 (libxul.so+0xbdaa4d7)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #29 js::GetProperty(JSContext*, JS::Handle<JS::Value>, JS::Handle<js::PropertyName*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:4720:10 (libxul.so+0xbdaa4d7)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #30 GetPropertyOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:245:10 (libxul.so+0xbd98710) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.393Z] 05:20:51     INFO -  PID 5120 |     #31 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3017:12 (libxul.so+0xbd98710)
[task 2023-01-10T05:20:51.399Z] 05:20:51     INFO -  PID 5120 |     #32 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.400Z] 05:20:51     INFO -  PID 5120 |     #33 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:579:13 (libxul.so+0xbda6120) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.401Z] 05:20:51     INFO -  PID 5120 |     #34 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6dd3) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.402Z] 05:20:51     INFO -  PID 5120 |     #35 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:646:8 (libxul.so+0xbda6dd3)
[task 2023-01-10T05:20:51.402Z] 05:20:51     INFO -  PID 5120 |     #36 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1488:10 (libxul.so+0xc02aad0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.402Z] 05:20:51     INFO -  PID 5120 |     #37 AsyncFunctionResume(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, ResumeKind, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:149:8 (libxul.so+0xbe19212) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.402Z] 05:20:51     INFO -  PID 5120 |     #38 js::AsyncFunctionAwaitedFulfilled(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:190:10 (libxul.so+0xbe18f47) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.402Z] 05:20:51     INFO -  PID 5120 |     #39 AsyncFunctionPromiseReactionJob /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2111:12 (libxul.so+0xbfb377d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.403Z] 05:20:51     INFO -  PID 5120 |     #40 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2174:12 (libxul.so+0xbfb377d)
[task 2023-01-10T05:20:51.404Z] 05:20:51     INFO -  PID 5120 |     #41 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:459:13 (libxul.so+0xbda604b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.404Z] 05:20:51     INFO -  PID 5120 |     #42 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:547:12 (libxul.so+0xbda604b)
[task 2023-01-10T05:20:51.404Z] 05:20:51     INFO -  PID 5120 |     #43 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6dd3) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.405Z] 05:20:51     INFO -  PID 5120 |     #44 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:646:8 (libxul.so+0xbda6dd3)
[task 2023-01-10T05:20:51.405Z] 05:20:51     INFO -  PID 5120 |     #45 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0xbe3966b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.406Z] 05:20:51     INFO -  PID 5120 |     #46 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:83:8 (libxul.so+0x642b0b3) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.406Z] 05:20:51     INFO -  PID 5120 |     #47 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:198:12 (libxul.so+0x40c53dd) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.407Z] 05:20:51     INFO -  PID 5120 |     #48 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:211:12 (libxul.so+0x40c53dd)
[task 2023-01-10T05:20:51.407Z] 05:20:51     INFO -  PID 5120 |     #49 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0x40c53dd)
[task 2023-01-10T05:20:51.408Z] 05:20:51     INFO -  PID 5120 |     #50 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:676:17 (libxul.so+0x40b1d16) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.408Z] 05:20:51     INFO -  PID 5120 |     #51 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:463:3 (libxul.so+0x40b2a87) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.408Z] 05:20:51     INFO -  PID 5120 |     #52 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1479:28 (libxul.so+0x504033b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.408Z] 05:20:51     INFO -  PID 5120 |     #53 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:24 (libxul.so+0x41e3a55) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.409Z] 05:20:51     INFO -  PID 5120 |     #54 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:476:10 (libxul.so+0x41ea046) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.410Z] 05:20:51     INFO -  PID 5120 |     #55 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:646:61)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x41e9902) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.411Z] 05:20:51     INFO -  PID 5120 |     #56 nsThreadManager::SpinEventLoopUntilInternal(nsTSubstring<char> const&, nsINestedEventLoopCondition*, mozilla::ShutdownPhase) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:646:8 (libxul.so+0x41e9902)
[task 2023-01-10T05:20:51.419Z] 05:20:51     INFO -  PID 5120 |     #57 nsThreadManager::SpinEventLoopUntil(nsTSubstring<char> const&, nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:607:10 (libxul.so+0x41e9623) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.419Z] 05:20:51     INFO -  PID 5120 |     #58 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x4212965) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.419Z] 05:20:51     INFO -  PID 5120 |     #59 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:965:10 (libxul.so+0x507ee8d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #60 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:459:13 (libxul.so+0xbda604b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #61 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:547:12 (libxul.so+0xbda604b)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #62 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbd9c19c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #63 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #64 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3362:16 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #65 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #66 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:579:13 (libxul.so+0xbda6120) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #67 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6c26) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #68 js::CallFromStack(JSContext*, JS::CallArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbda6c26)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #69 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICFallbackStub*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:1591:10 (libxul.so+0xc643f75) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #70 <null> <null> (0x7f5904222da9)
[task 2023-01-10T05:20:51.420Z] 05:20:51     INFO -  PID 5120 |     #71 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2219:17 (libxul.so+0xbd9055c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #72 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #73 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:812:13 (libxul.so+0xbda7dc5) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #74 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:844:10 (libxul.so+0xbda7f72) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #75 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:537:10 (libxul.so+0xbe53612) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #76 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:545:10 (libxul.so+0xbe53612)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #77 ProcessArgs(mozilla::dom::AutoJSAPI&, char**, int, XPCShellDirProvider*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1014:11 (libxul.so+0x5069ad0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #78 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1414:16 (libxul.so+0x5068184) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #79 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0xbb6b6be) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #80 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:81:27 (xpcshell+0x133c90) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |   Thread T17 'ProxyResolution' (tid=5147, running) created by main thread at:
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (xpcshell+0xb348d) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.421Z] 05:20:51     INFO -  PID 5120 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4948f) (BuildId: 2d5d6c35f7be8320daec99f3f953dfd0ce0ebe00)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3e2a5) (BuildId: 2d5d6c35f7be8320daec99f3f953dfd0ce0ebe00)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:618:18 (libxul.so+0x41e0557) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:541:12 (libxul.so+0x41e8e7f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:172:57 (libxul.so+0x41f1b75) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #6 NS_NewNamedThread<16UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0x43e4664) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #7 mozilla::net::nsPACMan::DispatchToPAC(already_AddRefed<nsIRunnable>, bool) /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:449:5 (libxul.so+0x43e4664)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #8 mozilla::net::nsPACMan::OnStreamComplete(nsIStreamLoader*, nsISupports*, nsresult, unsigned int, unsigned char const*) /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:924:5 (libxul.so+0x43e7a05) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #9 mozilla::net::nsStreamLoader::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsStreamLoader.cpp:86:20 (libxul.so+0x443a3ee) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #10 nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp:851:16 (libxul.so+0x439181d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #11 non-virtual thunk to nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp (libxul.so+0x4391995) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #12 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:694:15 (libxul.so+0x43beb7b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.422Z] 05:20:51     INFO -  PID 5120 |     #13 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:414:21 (libxul.so+0x43bdaf2) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.423Z] 05:20:51     INFO -  PID 5120 |     #14 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x43bee89) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #15 RunAsyncWaitCallback /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:383:13 (libxul.so+0x415a821) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #16 mozilla::NonBlockingAsyncInputStream::AsyncWaitRunnable::Run() /builds/worker/checkouts/gecko/xpcom/io/NonBlockingAsyncInputStream.cpp:33:14 (libxul.so+0x415a821)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #17 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:539:16 (libxul.so+0x41ca2bf) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #18 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:852:26 (libxul.so+0x41c369d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #18 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:852:26 (libxul.so+0x41c369d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #19 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:684:15 (libxul.so+0x41c1c16) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.426Z] 05:20:51     INFO -  PID 5120 |     #20 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:462:36 (libxul.so+0x41c1ff0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.427Z] 05:20:51     INFO -  PID 5120 |     #21 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:191:37 (libxul.so+0x41cccda) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.427Z] 05:20:51     INFO -  PID 5120 |     #22 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x41cccda)
[task 2023-01-10T05:20:51.427Z] 05:20:51     INFO -  PID 5120 |     #23 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1197:16 (libxul.so+0x41e34a0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.427Z] 05:20:51     INFO -  PID 5120 |     #24 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:476:10 (libxul.so+0x41ea046) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.428Z] 05:20:51     INFO -  PID 5120 |     #25 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:646:61)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x41e9902) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.429Z] 05:20:51     INFO -  PID 5120 |     #26 nsThreadManager::SpinEventLoopUntilInternal(nsTSubstring<char> const&, nsINestedEventLoopCondition*, mozilla::ShutdownPhase) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:646:8 (libxul.so+0x41e9902)
[task 2023-01-10T05:20:51.429Z] 05:20:51     INFO -  PID 5120 |     #27 nsThreadManager::SpinEventLoopUntil(nsTSubstring<char> const&, nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:607:10 (libxul.so+0x41e9623) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.430Z] 05:20:51     INFO -  PID 5120 |     #28 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x4212965) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.430Z] 05:20:51     INFO -  PID 5120 |     #29 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:965:10 (libxul.so+0x507ee8d) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.430Z] 05:20:51     INFO -  PID 5120 |     #30 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:459:13 (libxul.so+0xbda604b) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.431Z] 05:20:51     INFO -  PID 5120 |     #31 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:547:12 (libxul.so+0xbda604b)
[task 2023-01-10T05:20:51.431Z] 05:20:51     INFO -  PID 5120 |     #32 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbd9c19c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.431Z] 05:20:51     INFO -  PID 5120 |     #33 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.432Z] 05:20:51     INFO -  PID 5120 |     #34 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3362:16 (libxul.so+0xbd9c19c)
[task 2023-01-10T05:20:51.432Z] 05:20:51     INFO -  PID 5120 |     #35 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.432Z] 05:20:51     INFO -  PID 5120 |     #36 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:579:13 (libxul.so+0xbda6120) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.433Z] 05:20:51     INFO -  PID 5120 |     #37 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:614:10 (libxul.so+0xbda6c26) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.434Z] 05:20:51     INFO -  PID 5120 |     #38 js::CallFromStack(JSContext*, JS::CallArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:10 (libxul.so+0xbda6c26)
[task 2023-01-10T05:20:51.435Z] 05:20:51     INFO -  PID 5120 |     #39 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICFallbackStub*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:1591:10 (libxul.so+0xc643f75) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.436Z] 05:20:51     INFO -  PID 5120 |     #40 <null> <null> (0x7f5904222da9)
[task 2023-01-10T05:20:51.437Z] 05:20:51     INFO -  PID 5120 |     #41 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2219:17 (libxul.so+0xbd9055c) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.438Z] 05:20:51     INFO -  PID 5120 |     #42 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:431:13 (libxul.so+0xbd8f47f) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.439Z] 05:20:51     INFO -  PID 5120 |     #43 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:812:13 (libxul.so+0xbda7dc5) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.440Z] 05:20:51     INFO -  PID 5120 |     #44 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:844:10 (libxul.so+0xbda7f72) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.441Z] 05:20:51     INFO -  PID 5120 |     #45 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:537:10 (libxul.so+0xbe53612) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.442Z] 05:20:51     INFO -  PID 5120 |     #46 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:545:10 (libxul.so+0xbe53612)
[task 2023-01-10T05:20:51.444Z] 05:20:51     INFO -  PID 5120 |     #47 ProcessArgs(mozilla::dom::AutoJSAPI&, char**, int, XPCShellDirProvider*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1014:11 (libxul.so+0x5069ad0) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  PID 5120 |     #48 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1414:16 (libxul.so+0x5068184) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  PID 5120 |     #49 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0xbb6b6be) (BuildId: 18c72d0584365f112da9e0d2742bebb8102ba91f)
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  PID 5120 |     #50 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:81:27 (xpcshell+0x133c90) (BuildId: dffa4558feb4c9e68695a9145d283b3285951bec)
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  PID 5120 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/dns/DNSServiceBase.cpp:40:22 in mozilla::net::DNSServiceBase::ReadPrefs(char const*)
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  PID 5120 | ==================
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  <<<<<<<
[task 2023-01-10T05:20:51.445Z] 05:20:51     INFO -  TEST-START | netwerk/test/unit/test_http3_early_hint_listener.js

```

---

## Comment 1 by continuation@gmail.com
*2023-01-10T23:51:13Z*

It looks like this is a race on the field DNSServiceBase::mDisablePrefetch, when the main thread sets the network.dns.disablePrefetch pref. I don't think this really needs to be hidden.

---

## Comment 2 by continuation@gmail.com
*2023-01-12T19:23:08Z*

*** Bug 1809744 has been marked as a duplicate of this bug. ***

---

## Comment 3 by imoraru@mozilla.com
*2023-01-14T16:52:46Z*

First occurrence, so far: [backfill range and retriggers](https://treeherder.mozilla.org/jobs?repo=autoland&searchStr=Linux%2C18.04%2Cx64%2CWebRender%2Ctsan%2Copt%2CXpcshell%2Ctests%2Cwith%2Cnetworking%2Con%2Csocket%2Cprocess%2Cwithout%2Cfission%2Cenabled%2Ctest-linux1804-64-tsan-qr%2Fopt-xpcshell-spi-nw-nofis%2CX3&group_state=expanded&tochange=23d84f02c22bd0c6783b847073526fa536407daa&fromchange=6428a9bdae344e012e5fca3e8d570c8771a055a1&selectedTaskRun=QGbi-ysXQpekxh6DHaziNQ.0).

---

## Comment 4 by orangefactor@bots.tld
*2023-01-16T06:22:40Z*

3 failures in 3530 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1809381&startday=2023-01-09&endday=2023-01-15&tree=all

---

## Comment 5 by valentin.gosu@gmail.com
*2023-01-24T09:53:53Z*

Created attachment 9313738
Bug 1809381 - Make DNSServiceBase::mDisablePrefetch atomic r=#necko

---

## Comment 6 by pulsebot@bmo.tld
*2023-01-24T15:13:41Z*

Pushed by valentin.gosu@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/3835f012298f
Make DNSServiceBase::mDisablePrefetch atomic r=necko-reviewers,kershaw

---

## Comment 7 by abutkovits@mozilla.com
*2023-01-25T16:35:06Z*

https://hg.mozilla.org/mozilla-central/rev/3835f012298f

---

## Comment 8 by kershaw@mozilla.com
*2023-05-12T08:17:51Z*

*** Bug 1808235 has been marked as a duplicate of this bug. ***

---
