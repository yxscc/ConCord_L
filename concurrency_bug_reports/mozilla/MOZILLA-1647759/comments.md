# Comments for MOZILLA-1647759

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-06-23T15:36:28Z*

**Filed by:** ccoroiu [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=307257942&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/CcglIGH0Trq0sGtdxPo54w/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  TEST-PASS | netwerk/test/unit_ipc/test_trr_httpssvc_wrap.js | testHTTPSSVC - [testHTTPSSVC : 206] 0 == 0
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  (xpcshell/head.js) | test run_next_test 1 pending (2)
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  (xpcshell/head.js) | test testHTTPSSVC finished (2)
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  (xpcshell/head.js) | test run_next_test 1 finished (1)
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  exiting test
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  CHILD-TEST-COMPLETED
[task 2020-06-23T15:08:25.363Z] 15:08:25     INFO -  (xpcshell/head.js) | test finished (1)
[task 2020-06-23T15:08:25.364Z] 15:08:25     INFO -  exiting test
[task 2020-06-23T15:08:25.364Z] 15:08:25     INFO -  PID 14653 | ==================
[task 2020-06-23T15:08:25.364Z] 15:08:25     INFO -  PID 14653 | WARNING: ThreadSanitizer: data race (pid=14653)
[task 2020-06-23T15:08:25.370Z] 15:08:25     INFO -  PID 14653 |   Write of size 1 at 0x7b4c00000750 by main thread:
[task 2020-06-23T15:08:25.370Z] 15:08:25     INFO -  PID 14653 |     #0 mozilla::net::nsIOService::SetOffline(bool) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1280:16 (libxul.so+0xc68418)
[task 2020-06-23T15:08:25.371Z] 15:08:25     INFO -  PID 14653 |     #1 mozilla::net::nsIOService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1599:7 (libxul.so+0xc6ddd2)
[task 2020-06-23T15:08:25.372Z] 15:08:25     INFO -  PID 14653 |     #2 non-virtual thunk to mozilla::net::nsIOService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp (libxul.so+0xc6e639)
[task 2020-06-23T15:08:25.372Z] 15:08:25     INFO -  PID 14653 |     #3 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:65:19 (libxul.so+0xa7d023)
[task 2020-06-23T15:08:25.373Z] 15:08:25     INFO -  PID 14653 |     #4 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:288:19 (libxul.so+0xa7feec)
[task 2020-06-23T15:08:25.373Z] 15:08:25     INFO -  PID 14653 |     #5 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xb38485)
[task 2020-06-23T15:08:25.374Z] 15:08:25     INFO -  PID 14653 |     #6 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:946:10 (libxul.so+0x196c041)
[task 2020-06-23T15:08:25.375Z] 15:08:25     INFO -  PID 14653 |     #7 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x65bdc89)
[task 2020-06-23T15:08:25.375Z] 15:08:25     INFO -  PID 14653 |     #8 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x65bdc89)
[task 2020-06-23T15:08:25.376Z] 15:08:25     INFO -  PID 14653 |     #9 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x65bef67)
[task 2020-06-23T15:08:25.376Z] 15:08:25     INFO -  PID 14653 |     #10 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x65bef67)
[task 2020-06-23T15:08:25.377Z] 15:08:25     INFO -  PID 14653 |     #11 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:2992:10 (libxul.so+0x6df2c54)
[task 2020-06-23T15:08:25.378Z] 15:08:25     INFO -  PID 14653 |     #12 <null> <null> (0x7efe97d5fbc8)
[task 2020-06-23T15:08:25.378Z] 15:08:25     INFO -  PID 14653 |     #13 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2214:17 (libxul.so+0x65a678e)
[task 2020-06-23T15:08:25.379Z] 15:08:25     INFO -  PID 14653 |     #14 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x65a566f)
[task 2020-06-23T15:08:25.379Z] 15:08:25     INFO -  PID 14653 |     #15 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x65c05ea)
[task 2020-06-23T15:08:25.379Z] 15:08:25     INFO -  PID 14653 |     #16 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x65c0903)
[task 2020-06-23T15:08:25.380Z] 15:08:25     INFO -  PID 14653 |     #17 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:497:10 (libxul.so+0x673444b)
[task 2020-06-23T15:08:25.388Z] 15:08:25     INFO -  PID 14653 |     #18 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:505:10 (libxul.so+0x673444b)
[task 2020-06-23T15:08:25.389Z] 15:08:25     INFO -  PID 14653 |     #19 ProcessArgs /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:958:11 (libxul.so+0x195886e)
[task 2020-06-23T15:08:25.389Z] 15:08:25     INFO -  PID 14653 |     #20 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1347:14 (libxul.so+0x195886e)
[task 2020-06-23T15:08:25.390Z] 15:08:25     INFO -  PID 14653 |     #21 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x64982ab)
[task 2020-06-23T15:08:25.391Z] 15:08:25     INFO -  PID 14653 |     #22 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-06-23T15:08:25.392Z] 15:08:25     INFO -  PID 14653 |   Previous read of size 1 at 0x7b4c00000750 by thread T25:
[task 2020-06-23T15:08:25.392Z] 15:08:25     INFO -  PID 14653 |     #0 mozilla::net::nsIOService::GetOffline(bool*) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp (libxul.so+0xc6c9b5)
[task 2020-06-23T15:08:25.393Z] 15:08:25     INFO -  PID 14653 |     #1 GetOffline /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:807:9 (libxul.so+0xd50c75)
[task 2020-06-23T15:08:25.393Z] 15:08:25     INFO -  PID 14653 |     #2 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, nsTSubstring<char> const&, unsigned short, unsigned int, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:903:7 (libxul.so+0xd50c75)
[task 2020-06-23T15:08:25.394Z] 15:08:25     INFO -  PID 14653 |     #3 nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, unsigned int, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:990:10 (libxul.so+0xd517c0)
[task 2020-06-23T15:08:25.395Z] 15:08:25     INFO -  PID 14653 |     #4 nsDNSPrefetch::Prefetch(unsigned int) /builds/worker/checkouts/gecko/netwerk/base/nsDNSPrefetch.cpp:78:30 (libxul.so+0xc5fe1d)
[task 2020-06-23T15:08:25.395Z] 15:08:25     INFO -  PID 14653 |     #5 nsDNSPrefetch::PrefetchHigh(bool) /builds/worker/checkouts/gecko/netwerk/base/nsDNSPrefetch.cpp:109:10 (libxul.so+0xc5ff8b)
[task 2020-06-23T15:08:25.396Z] 15:08:25     INFO -  PID 14653 |     #6 mozilla::net::TRRServiceChannel::MaybeStartDNSPrefetch() /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:777:17 (libxul.so+0x114955b)
[task 2020-06-23T15:08:25.396Z] 15:08:25     INFO -  PID 14653 |     #7 mozilla::net::TRRServiceChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:494:3 (libxul.so+0x1148ada)
[task 2020-06-23T15:08:25.397Z] 15:08:25     INFO -  PID 14653 |     #8 mozilla::net::TRRServiceChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:335:10 (libxul.so+0x11490a6)
[task 2020-06-23T15:08:25.398Z] 15:08:25     INFO -  PID 14653 |     #9 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/TRRServiceChannel.cpp:306:40 (libxul.so+0x116b975)
[task 2020-06-23T15:08:25.398Z] 15:08:25     INFO -  PID 14653 |     #10 mozilla::detail::RunnableFunction<mozilla::net::TRRServiceChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult)::$_20>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:575:5 (libxul.so+0x116b975)
[task 2020-06-23T15:08:25.399Z] 15:08:25     INFO -  PID 14653 |     #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb16202)
[task 2020-06-23T15:08:25.399Z] 15:08:25     INFO -  PID 14653 |     #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:501:10 (libxul.so+0xb1b452)
[task 2020-06-23T15:08:25.400Z] 15:08:25     INFO -  PID 14653 |     #13 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:332:5 (libxul.so+0x13e93c8)
[task 2020-06-23T15:08:25.401Z] 15:08:25     INFO -  PID 14653 |     #14 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x13742bc)
[task 2020-06-23T15:08:25.401Z] 15:08:25     INFO -  PID 14653 |     #15 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x13742bc)
[task 2020-06-23T15:08:25.402Z] 15:08:25     INFO -  PID 14653 |     #16 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x13742bc)
[task 2020-06-23T15:08:25.403Z] 15:08:25     INFO -  PID 14653 |     #17 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xb12255)
[task 2020-06-23T15:08:25.403Z] 15:08:25     INFO -  PID 14653 |     #18 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
[task 2020-06-23T15:08:25.404Z] 15:08:25     INFO -  PID 14653 |   Location is heap block of size 432 at 0x7b4c00000700 allocated by main thread:
[task 2020-06-23T15:08:25.404Z] 15:08:25     INFO -  PID 14653 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (xpcshell+0x56ba4)
[task 2020-06-23T15:08:25.405Z] 15:08:25     INFO -  PID 14653 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (xpcshell+0xc9ec8)
[task 2020-06-23T15:08:25.406Z] 15:08:25     INFO -  PID 14653 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xc6934e)
[task 2020-06-23T15:08:25.406Z] 15:08:25     INFO -  PID 14653 |     #3 mozilla::net::nsIOService::GetInstance() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:481:31 (libxul.so+0xc6934e)
[task 2020-06-23T15:08:25.407Z] 15:08:25     INFO -  PID 14653 |     #4 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:9469:48 (libxul.so+0xad876f)
[task 2020-06-23T15:08:25.408Z] 15:08:25     INFO -  PID 14653 |     #5 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11522:10 (libxul.so+0xad5150)
[task 2020-06-23T15:08:25.408Z] 15:08:25     INFO -  PID 14653 |     #6 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xaeba53)
[task 2020-06-23T15:08:25.409Z] 15:08:25     INFO -  PID 14653 |     #7 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xaeba53)
[task 2020-06-23T15:08:25.410Z] 15:08:25     INFO -  PID 14653 |     #8 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xae6ad3)
[task 2020-06-23T15:08:25.410Z] 15:08:25     INFO -  PID 14653 |     #9 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xaeea5d)
[task 2020-06-23T15:08:25.411Z] 15:08:25     INFO -  PID 14653 |     #10 CallGetService<nsIIOService> /builds/worker/workspace/obj-build/dist/include/nsServiceManagerUtils.h:72:10 (libxul.so+0x1c45573)
[task 2020-06-23T15:08:25.412Z] 15:08:25     INFO -  PID 14653 |     #11 nsScriptSecurityManager::Init() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1369:17 (libxul.so+0x1c45573)
[task 2020-06-23T15:08:25.412Z] 15:08:25     INFO -  PID 14653 |     #12 nsScriptSecurityManager::InitStatics() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1430:28 (libxul.so+0x1c45e3e)
[task 2020-06-23T15:08:25.413Z] 15:08:25     INFO -  PID 14653 |     #13 nsXPConnect::InitStatics() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:153:3 (libxul.so+0x1974340)
[task 2020-06-23T15:08:25.413Z] 15:08:25     INFO -  PID 14653 |     #14 xpcModuleCtor() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x1949aaf)
[task 2020-06-23T15:08:25.414Z] 15:08:25     INFO -  PID 14653 |     #15 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:108:7 (libxul.so+0x50254a7)
[task 2020-06-23T15:08:25.415Z] 15:08:25     INFO -  PID 14653 |     #16 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:482:5 (libxul.so+0xae75b1)
[task 2020-06-23T15:08:25.415Z] 15:08:25     INFO -  PID 14653 |     #17 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:447:51 (libxul.so+0xb4b056)
[task 2020-06-23T15:08:25.416Z] 15:08:25     INFO -  PID 14653 |     #18 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1204:10 (libxul.so+0x1957c55)
[task 2020-06-23T15:08:25.417Z] 15:08:25     INFO -  PID 14653 |     #19 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x64982ab)
[task 2020-06-23T15:08:25.417Z] 15:08:25     INFO -  PID 14653 |     #20 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-06-23T15:08:25.418Z] 15:08:25     INFO -  PID 14653 |   Thread T25 'TRR Background' (tid=14702, running) created by main thread at:
[task 2020-06-23T15:08:25.419Z] 15:08:25     INFO -  PID 14653 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (xpcshell+0x5848b)
[task 2020-06-23T15:08:25.420Z] 15:08:25     INFO -  PID 14653 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3bfb3)
[task 2020-06-23T15:08:25.420Z] 15:08:25     INFO -  PID 14653 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x308e2)
[task 2020-06-23T15:08:25.421Z] 15:08:25     INFO -  PID 14653 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:659:8 (libxul.so+0xb1381e)
[task 2020-06-23T15:08:25.421Z] 15:08:25     INFO -  PID 14653 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:623:12 (libxul.so+0xb1ab4a)
[task 2020-06-23T15:08:25.422Z] 15:08:25     INFO -  PID 14653 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:157:57 (libxul.so+0xb20fa8)
[task 2020-06-23T15:08:25.423Z] 15:08:25     INFO -  PID 14653 |     #6 NS_NewNamedThread<15> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:83:10 (libxul.so+0xd46f5e)
[task 2020-06-23T15:08:25.423Z] 15:08:25     INFO -  PID 14653 |     #7 mozilla::net::TRRService::Init() /builds/worker/checkouts/gecko/netwerk/dns/TRRService.cpp:159:9 (libxul.so+0xd46f5e)
[task 2020-06-23T15:08:25.424Z] 15:08:25     INFO -  PID 14653 |     #8 nsDNSService::Init() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:768:7 (libxul.so+0xd50176)
[task 2020-06-23T15:08:25.424Z] 15:08:25     INFO -  PID 14653 |     #9 operator() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:601:11 (libxul.so+0xd4f31f)
[task 2020-06-23T15:08:25.425Z] 15:08:25     INFO -  PID 14653 |     #10 nsDNSService::GetSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:619:7 (libxul.so+0xd4f31f)
[task 2020-06-23T15:08:25.425Z] 15:08:25     INFO -  PID 14653 |     #11 nsDNSService::GetXPCOMSingleton() /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0xd4f090)
[task 2020-06-23T15:08:25.426Z] 15:08:25     INFO -  PID 14653 |     #12 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:10088:36 (libxul.so+0xad6c07)
[task 2020-06-23T15:08:25.427Z] 15:08:25     INFO -  PID 14653 |     #13 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11522:10 (libxul.so+0xad5150)
[task 2020-06-23T15:08:25.427Z] 15:08:25     INFO -  PID 14653 |     #14 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xaeba53)
[task 2020-06-23T15:08:25.428Z] 15:08:25     INFO -  PID 14653 |     #15 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xaeba53)
[task 2020-06-23T15:08:25.428Z] 15:08:25     INFO -  PID 14653 |     #16 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xae6ad3)
[task 2020-06-23T15:08:25.429Z] 15:08:25     INFO -  PID 14653 |     #17 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xaeef4a)
[task 2020-06-23T15:08:25.430Z] 15:08:25     INFO -  PID 14653 |     #18 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:253:21 (libxul.so+0xaeef4a)
[task 2020-06-23T15:08:25.430Z] 15:08:25     INFO -  PID 14653 |     #19 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0xa36947)
[task 2020-06-23T15:08:25.431Z] 15:08:25     INFO -  PID 14653 |     #20 nsCOMPtr /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:623:5 (libxul.so+0xd3709d)
[task 2020-06-23T15:08:25.431Z] 15:08:25     INFO -  PID 14653 |     #21 mozilla::net::DNSRequestHandler::DoAsyncResolve(nsTSubstring<char> const&, nsTSubstring<char> const&, unsigned short, mozilla::OriginAttributes const&, unsigned int) /builds/worker/checkouts/gecko/netwerk/dns/DNSRequestParent.cpp:46:33 (libxul.so+0xd3709d)
[task 2020-06-23T15:08:25.432Z] 15:08:25     INFO -  PID 14653 |     #22 mozilla::net::NeckoParent::RecvPDNSRequestConstructor(mozilla::net::PDNSRequestParent*, nsTString<char> const&, nsTString<char> const&, unsigned short const&, mozilla::OriginAttributes const&, unsigned int const&) /builds/worker/checkouts/gecko/netwerk/ipc/NeckoParent.cpp:519:12 (libxul.so+0x127361c)
[task 2020-06-23T15:08:25.433Z] 15:08:25     INFO -  PID 14653 |     #23 mozilla::net::PNeckoParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PNeckoParent.cpp:2225:55 (libxul.so+0x165ba43)
[task 2020-06-23T15:08:25.433Z] 15:08:25     INFO -  PID 14653 |     #24 mozilla::dom::PContentParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentParent.cpp:6224:32 (libxul.so+0x150c39a)
[task 2020-06-23T15:08:25.434Z] 15:08:25     INFO -  PID 14653 |     #25 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2168:25 (libxul.so+0x13e5006)
[task 2020-06-23T15:08:25.434Z] 15:08:25     INFO -  PID 14653 |     #26 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2092:9 (libxul.so+0x13e3494)
[task 2020-06-23T15:08:25.435Z] 15:08:25     INFO -  PID 14653 |     #27 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1940:3 (libxul.so+0x13e4061)
[task 2020-06-23T15:08:25.436Z] 15:08:25     INFO -  PID 14653 |     #28 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1971:13 (libxul.so+0x13e4599)
[task 2020-06-23T15:08:25.436Z] 15:08:25     INFO -  PID 14653 |     #29 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb16202)
[task 2020-06-23T15:08:25.437Z] 15:08:25     INFO -  PID 14653 |     #30 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:501:10 (libxul.so+0xb1b452)
[task 2020-06-23T15:08:25.437Z] 15:08:25     INFO -  PID 14653 |     #31 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:696:36)> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:360:25 (libxul.so+0xb1aed2)
[task 2020-06-23T15:08:25.438Z] 15:08:25     INFO -  PID 14653 |     #32 nsThreadManager::SpinEventLoopUntilInternal(nsINestedEventLoopCondition*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:696:8 (libxul.so+0xb1aed2)
[task 2020-06-23T15:08:25.438Z] 15:08:25     INFO -  PID 14653 |     #33 nsThreadManager::SpinEventLoopUntil(nsINestedEventLoopCondition*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:675:10 (libxul.so+0xb1ad57)
[task 2020-06-23T15:08:25.439Z] 15:08:25     INFO -  PID 14653 |     #34 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xb38485)
[task 2020-06-23T15:08:25.440Z] 15:08:25     INFO -  PID 14653 |     #35 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:946:10 (libxul.so+0x196c041)
[task 2020-06-23T15:08:25.440Z] 15:08:25     INFO -  PID 14653 |     #36 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0x65bdc89)
[task 2020-06-23T15:08:25.441Z] 15:08:25     INFO -  PID 14653 |     #37 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0x65bdc89)
[task 2020-06-23T15:08:25.441Z] 15:08:25     INFO -  PID 14653 |     #38 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x65b2bcb)
[task 2020-06-23T15:08:25.442Z] 15:08:25     INFO -  PID 14653 |     #39 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x65b2bcb)
[task 2020-06-23T15:08:25.442Z] 15:08:25     INFO -  PID 14653 |     #40 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3298:16 (libxul.so+0x65b2bcb)
[task 2020-06-23T15:08:25.443Z] 15:08:25     INFO -  PID 14653 |     #41 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x65a566f)
[task 2020-06-23T15:08:25.443Z] 15:08:25     INFO -  PID 14653 |     #42 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0x65be636)
[task 2020-06-23T15:08:25.444Z] 15:08:25     INFO -  PID 14653 |     #43 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0x65bef67)
[task 2020-06-23T15:08:25.445Z] 15:08:25     INFO -  PID 14653 |     #44 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0x65bef67)
[task 2020-06-23T15:08:25.445Z] 15:08:25     INFO -  PID 14653 |     #45 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:2992:10 (libxul.so+0x6df2c54)
[task 2020-06-23T15:08:25.446Z] 15:08:25     INFO -  PID 14653 |     #46 <null> <null> (0x7efe97d5fbc8)
[task 2020-06-23T15:08:25.446Z] 15:08:25     INFO -  PID 14653 |     #47 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2214:17 (libxul.so+0x65a678e)
[task 2020-06-23T15:08:25.446Z] 15:08:25     INFO -  PID 14653 |     #48 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0x65a566f)
[task 2020-06-23T15:08:25.447Z] 15:08:25     INFO -  PID 14653 |     #49 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::Handle<JS::Value>, js::AbstractFramePtr, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:831:13 (libxul.so+0x65c05ea)
[task 2020-06-23T15:08:25.448Z] 15:08:25     INFO -  PID 14653 |     #50 js::Execute(JSContext*, JS::Handle<JSScript*>, JS::Handle<JSObject*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:863:10 (libxul.so+0x65c0903)
[task 2020-06-23T15:08:25.449Z] 15:08:25     INFO -  PID 14653 |     #51 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:497:10 (libxul.so+0x673444b)
[task 2020-06-23T15:08:25.449Z] 15:08:25     INFO -  PID 14653 |     #52 JS::Evaluate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:505:10 (libxul.so+0x673444b)
[task 2020-06-23T15:08:25.450Z] 15:08:25     INFO -  PID 14653 |     #53 ProcessArgs /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:958:11 (libxul.so+0x195886e)
[task 2020-06-23T15:08:25.450Z] 15:08:25     INFO -  PID 14653 |     #54 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCShellImpl.cpp:1347:14 (libxul.so+0x195886e)
[task 2020-06-23T15:08:25.451Z] 15:08:25     INFO -  PID 14653 |     #55 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x64982ab)
[task 2020-06-23T15:08:25.451Z] 15:08:25     INFO -  PID 14653 |     #56 main /builds/worker/checkouts/gecko/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc9be6)
[task 2020-06-23T15:08:25.452Z] 15:08:25     INFO -  PID 14653 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1280:16 in mozilla::net::nsIOService::SetOffline(bool)
[task 2020-06-23T15:08:25.453Z] 15:08:25     INFO -  PID 14653 | ==================
[task 2020-06-23T15:08:25.453Z] 15:08:25     INFO -  PID 14653 | Exiting due to channel error.
[task 2020-06-23T15:08:25.454Z] 15:08:25     INFO -  PID 14653 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=1.88304)
[task 2020-06-23T15:08:25.454Z] 15:08:25     INFO -  <<<<<<<
[task 2020-06-23T15:08:25.455Z] 15:08:25     INFO -  TEST-START | xpcshell.ini:toolkit/mozapps/extensions/test/xpcshell/test_dependencies.js
[task 2020-06-23T15:08:35.729Z] 15:08:35     INFO -  TEST-PASS | xpcshell.ini:toolkit/mozapps/extensions/test/xpcshell/test_dependencies.js | took 10345ms
[task 2020-06-23T15:08:35.733Z] 15:08:35     INFO -  INFO | Result summary:
[task 2020-06-23T15:08:35.734Z] 15:08:35     INFO -  INFO | Passed: 476
[task 2020-06-23T15:08:35.734Z] 15:08:35  WARNING -  INFO | Failed: 1
[task 2020-06-23T15:08:35.735Z] 15:08:35  WARNING -  One or more unittests failed.
[task 2020-06-23T15:08:35.735Z] 15:08:35     INFO -  INFO | Todo: 4
[task 2020-06-23T15:08:35.735Z] 15:08:35     INFO -  INFO | Retried: 5
[task 2020-06-23T15:08:35.736Z] 15:08:35     INFO -  SUITE-END | took 2042s
[task 2020-06-23T15:08:35.737Z] 15:08:35     INFO -  Node moz-http2 server shutting down ...
[task 2020-06-23T15:08:35.761Z] 15:08:35    ERROR - Return code: 1
[task 2020-06-23T15:08:35.762Z] 15:08:35     INFO - TinderboxPrint: xpcshell-xpcshell<br/>476/<em class="testfail">1</em>/4
[task 2020-06-23T15:08:35.762Z] 15:08:35  WARNING - # TBPL FAILURE #
[task 2020-06-23T15:08:35.762Z] 15:08:35  WARNING - setting return code to 2
[task 2020-06-23T15:08:35.762Z] 15:08:35  WARNING - The xpcshell suite: xpcshell ran with return status: FAILURE
[task 2020-06-23T15:08:35.763Z] 15:08:35     INFO - Running post-action listener: _package_coverage_data
[task 2020-06-23T15:08:35.763Z] 15:08:35     INFO - Running post-action listener: _resource_record_post_action
[task 2020-06-23T15:08:35.763Z] 15:08:35     INFO - Running post-action listener: process_java_coverage_data
[task 2020-06-23T15:08:35.764Z] 15:08:35     INFO - [mozharness: 2020-06-23 15:08:35.763432Z] Finished run-tests step (success)
[task 2020-06-23T15:08:35.764Z] 15:08:35     INFO - Running post-run listener: _resource_record_post_run
[task 2020-06-23T15:08:35.906Z] 15:08:35     INFO - Validating Perfherder data against /builds/worker/workspace/mozharness/external_tools/performance-artifact-schema.json
[task 2020-06-23T15:08:35.910Z] 15:08:35     INFO - PERFHERDER_DATA: {"framework": {"name": "job_resource_usage"}, "suites": [{"subtests": [{"name": "cpu_percent", "value": 98.13317261330761}, {"name": "io_write_bytes", "value": 9103298560}, {"name": "io.read_bytes", "value": 99328000}, {"name": "io_write_time", "value": 550496}, {"name": "io_read_time", "value": 2360}], "extraOptions": ["e10s", "taskcluster-m5.large"], "name": "xpcshell.xpcshell.overall"}, {"subtests": [{"name": "time", "value": 0.03794384002685547}], "name": "xpcshell.xpcshell.start-pulseaudio"}, {"subtests": [{"name": "time", "value": 32.82481288909912}, {"name": "cpu_percent", "value": 50.45967741935484}], "name": "xpcshell.xpcshell.install"}, {"subtests": [{"name": "time", "value": 0.01583099365234375}], "name": "xpcshell.xpcshell.stage-files"}, {"subtests": [{"name": "time", "value": 2044.0092680454254}, {"name": "cpu_percent", "value": 98.90222929936304}], "name": "xpcshell.xpcshell.run-tests"}]}
[task 2020-06-23T15:08:35.910Z] 15:08:35     INFO - Total resource usage - Wall time: 2077s; CPU: 99.0%; Read bytes: 99328000; Write bytes: 9103298560; Read time: 2360; Write time: 550496
[task 2020-06-23T15:08:35.911Z] 15:08:35     INFO - TinderboxPrint: CPU usage<br/>98.9%
[task 2020-06-23T15:08:35.911Z] 15:08:35     INFO - TinderboxPrint: I/O read bytes / time<br/>99,328,000 / 2,360
[task 2020-06-23T15:08:35.912Z] 15:08:35     INFO - TinderboxPrint: I/O write bytes / time<br/>9,103,298,560 / 550,496
[task 2020-06-23T15:08:35.912Z] 15:08:35     INFO - TinderboxPrint: CPU idle<br/>70.6 (1.7%)
[task 2020-06-23T15:08:35.912Z] 15:08:35     INFO - TinderboxPrint: CPU system<br/>408.5 (9.8%)
[task 2020-06-23T15:08:35.912Z] 15:08:35     INFO - TinderboxPrint: CPU user<br/>3,666.3 (88.3%)
[task 2020-06-23T15:08:35.912Z] 15:08:35     INFO - TinderboxPrint: Swap in / out<br/>0 / 0
[task 2020-06-23T15:08:35.913Z] 15:08:35     INFO - start-pulseaudio - Wall time: 0s; CPU: Can't collect data; Read bytes: 0; Write bytes: 0; Read time: 0; Write time: 0
[task 2020-06-23T15:08:35.914Z] 15:08:35     INFO - install - Wall time: 33s; CPU: 50.0%; Read bytes: 0; Write bytes: 1184792576; Read time: 0; Write time: 129260
[task 2020-06-23T15:08:35.916Z] 15:08:35     INFO - stage-files - Wall time: 0s; CPU: Can't collect data; Read bytes: 0; Write bytes: 0; Read time: 0; Write time: 0
[task 2020-06-23T15:08:35.926Z] 15:08:35     INFO - run-tests - Wall time: 2044s; CPU: 99.0%; Read bytes: 99315712; Write bytes: 7649284096; Read time: 2360; Write time: 380672
[task 2020-06-23T15:08:36.197Z] 15:08:36  WARNING - returning nonzero exit status 2

---

## Comment 1 by orangefactor@bots.tld
*2020-06-24T06:03:20Z*

17 failures in 1020 pushes (0.017 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 16
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-23&endday=2020-06-23&tree=all

---

## Comment 2 by orangefactor@bots.tld
*2020-06-25T06:01:39Z*

20 failures in 1046 pushes (0.019 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 16
* try: 2
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 20

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-24&endday=2020-06-24&tree=all

---

## Comment 3 by csabou@mozilla.com
*2020-06-25T19:34:57Z*

*** Bug 1648264 has been marked as a duplicate of this bug. ***

---

## Comment 4 by orangefactor@bots.tld
*2020-06-26T06:01:24Z*

20 failures in 1151 pushes (0.017 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 15
* mozilla-central: 3
* try: 2

Platform breakdown:
* linux1804-64-tsan: 20

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-25&endday=2020-06-25&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2020-06-27T06:01:03Z*

16 failures in 806 pushes (0.02 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 15
* try: 1

Platform breakdown:
* linux1804-64-tsan: 16

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-26&endday=2020-06-26&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2020-06-29T06:27:04Z*

89 failures in 5252 pushes (0.017 failures/push) were associated with this bug in the last 7 days.

This is the #11 most frequent failure this week.

** This failure happened more than 75 times this week! Resolving this bug is a very high priority. ** 

** Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled. ** 

Repository breakdown:
* autoland: 75
* mozilla-central: 7
* try: 7

Platform breakdown:
* linux1804-64-tsan: 89

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-22&endday=2020-06-28&tree=all

---

## Comment 7 by rmaries@mozilla.com
*2020-06-29T08:05:19Z*

*** Bug 1649067 has been marked as a duplicate of this bug. ***

---

## Comment 8 by orangefactor@bots.tld
*2020-06-30T06:01:20Z*

17 failures in 769 pushes (0.022 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 9
* try: 2
* mozilla-beta: 4
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 16
* linux1804-64-asan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-29&endday=2020-06-29&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2020-07-01T06:01:31Z*

21 failures in 954 pushes (0.022 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 17
* mozilla-central: 3
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 21

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-30&endday=2020-06-30&tree=all

---

## Comment 10 by csabou@mozilla.com
*2020-07-03T08:31:23Z*

*** Bug 1649875 has been marked as a duplicate of this bug. ***

---

## Comment 11 by orangefactor@bots.tld
*2020-07-06T06:02:41Z*

61 failures in 4516 pushes (0.014 failures/push) were associated with this bug in the last 7 days.

This is the #21 most frequent failure this week.

** This test has failed more than 150 times in the last 21 days. It should be disabled until it can be fixed. ** 

Repository breakdown:
* autoland: 41
* try: 5
* mozilla-beta: 8
* mozilla-central: 7

Platform breakdown:
* linux1804-64-tsan: 60
* linux1804-64-asan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-06-29&endday=2020-07-05&tree=all

---

## Comment 12 by kershaw@mozilla.com
*2020-07-06T12:18:51Z*

Created attachment 9161577
Bug 1647759 - P1: Make nsIOService::mOffline and nsIOService::mConnectivity atomic

---

## Comment 13 by kershaw@mozilla.com
*2020-07-06T12:19:04Z*

Created attachment 9161578
Bug 1647759 - P2: Send connectivity status to socket process



Depends on D82351

---

## Comment 14 by kershaw@mozilla.com
*2020-07-06T12:19:17Z*

Created attachment 9161579
Bug 1647759 - P3: Send init attributes to socket process



Depends on D82352

---

## Comment 15 by kershaw@mozilla.com
*2020-07-09T10:15:49Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=85d4509c59c8f67b333d83d972a96a6ee201de77&selectedTaskRun=eXngVPVMQ5uCbWJoJN7InQ.0

---

## Comment 16 by pulsebot@bmo.tld
*2020-07-09T11:31:57Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2972984413b8
P1: Make nsIOService::mOffline and nsIOService::mConnectivity atomic r=dragana
https://hg.mozilla.org/integration/autoland/rev/e7d8a7d2bdf1
P2: Send connectivity status to socket process r=dragana
https://hg.mozilla.org/integration/autoland/rev/94c175860a86
P3: Send init attributes to socket process r=dragana

---

## Comment 17 by rmaries@mozilla.com
*2020-07-09T12:54:21Z*

Backed out for perma failures.

Push with failure: https://treeherder.mozilla.org/#/jobs?repo=autoland&selectedTaskRun=coutAn9pQhS-w8asyT_IjQ.0&resultStatus=pending%2Crunning%2Csuccess%2Ctestfailed%2Cbusted%2Cexception&searchStr=linux%2C18.04%2Cx64%2Cdebug%2Ctest-linux1804-64%2Fdebug-gtest-1proc%2C%28gtest%29&tochange=94c175860a8622c6762ffed23a67a95a281dcee7&fromchange=3495f968530d66c2d1c59b2bf12f1a63a72bc905

Logs: 
https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=309132570&repo=autoland&lineNumber=7527
https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=309135768&repo=autoland&lineNumber=4141
https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=309135779&repo=autoland&lineNumber=3012

Backout: https://hg.mozilla.org/integration/autoland/rev/64345f5e173938d9cd5393aee208784831921961

---

## Comment 18 by kershaw@mozilla.com
*2020-07-09T15:11:52Z*

Created attachment 9162490
Bug 1647759 - P3: Send init attributes to socket process

---

## Comment 19 by kershaw@mozilla.com
*2020-07-09T15:17:09Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=d2483ee3ffe2b91b04a2cded79325c4336805c04

---

## Comment 20 by pulsebot@bmo.tld
*2020-07-09T16:05:29Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2eb298935dee
P1: Make nsIOService::mOffline and nsIOService::mConnectivity atomic r=dragana
https://hg.mozilla.org/integration/autoland/rev/8f9c3460cec6
P2: Send connectivity status to socket process r=dragana
https://hg.mozilla.org/integration/autoland/rev/1b5c91e5c1d0
P3: Send init attributes to socket process r=dragana

---

## Comment 21 by abutkovits@mozilla.com
*2020-07-09T21:42:35Z*

https://hg.mozilla.org/mozilla-central/rev/2eb298935dee
https://hg.mozilla.org/mozilla-central/rev/8f9c3460cec6
https://hg.mozilla.org/mozilla-central/rev/1b5c91e5c1d0

---

## Comment 22 by orangefactor@bots.tld
*2020-07-13T06:14:36Z*

17 failures in 5265 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-beta: 8
* mozilla-central: 1
* try: 4

Platform breakdown:
* linux1804-64-tsan: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1647759&startday=2020-07-06&endday=2020-07-12&tree=all

---
