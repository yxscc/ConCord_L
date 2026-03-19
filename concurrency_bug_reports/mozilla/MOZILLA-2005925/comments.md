# Comments for MOZILLA-2005925

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-12-14T10:00:52Z*

**Filed by:** csabou [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=539930771&repo=mozilla-beta&task=biBQBnvkRZ6nBrk5HII9Vw.0
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/biBQBnvkRZ6nBrk5HII9Vw/runs/0/artifacts/public/test/perfherder-data-mozharness-actions.json

---
```
[task 2025-12-14T09:45:44.139+00:00] 09:45:44     INFO - GECKO(23721) |   Thread T105 'DNS Resolver #4' (tid=23988, running) created by main thread at:
[task 2025-12-14T09:45:44.140+00:00] 09:45:44     INFO - GECKO(23721) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1041:3 (firefox-bin+0xc5baa) (BuildId: daa68ce97343695041ab969068951d301a185479)
[task 2025-12-14T09:45:44.140+00:00] 09:45:44     INFO - GECKO(23721) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x425fe) (BuildId: 1360de07cd97acb53066693505ffe9c105284962)
[task 2025-12-14T09:45:44.141+00:00] 09:45:44     INFO - GECKO(23721) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x37974) (BuildId: 1360de07cd97acb53066693505ffe9c105284962)
[task 2025-12-14T09:45:44.142+00:00] 09:45:44     INFO - GECKO(23721) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:622:20 (libxul.so+0x3947887) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.142+00:00] 09:45:44     INFO - GECKO(23721) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:625:22 (libxul.so+0x394f2e4) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.143+00:00] 09:45:44     INFO - GECKO(23721) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:175:57 (libxul.so+0x395696c) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.144+00:00] 09:45:44     INFO - GECKO(23721) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:167:10 (libxul.so+0x3951d3b) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.144+00:00] 09:45:44     INFO - GECKO(23721) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, nsIEventTarget::DispatchFlags, mozilla::detail::BaseAutoLock<mozilla::Mutex&>&) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:208:17 (libxul.so+0x3951d3b)
[task 2025-12-14T09:45:44.145+00:00] 09:45:44     INFO - GECKO(23721) |     #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:473:10 (libxul.so+0x395361b) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.145+00:00] 09:45:44     INFO - GECKO(23721) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, nsIEventTarget::DispatchFlags) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x395361b)
[task 2025-12-14T09:45:44.146+00:00] 09:45:44     INFO - GECKO(23721) |     #10 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:61:14 (libxul.so+0x3ca0167) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.147+00:00] 09:45:44     INFO - GECKO(23721) |     #11 nsHostResolver::ConditionallyCreateThread(nsHostRecord*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:847:27 (libxul.so+0x3ca0167)
[task 2025-12-14T09:45:44.147+00:00] 09:45:44     INFO - GECKO(23721) |     #12 nsHostResolver::NativeLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1014:17 (libxul.so+0x3ca1b22) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.148+00:00] 09:45:44     INFO - GECKO(23721) |     #13 nsHostResolver::NameLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1180:10 (libxul.so+0x3c9fd47) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.149+00:00] 09:45:44     INFO - GECKO(23721) |     #14 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, int, unsigned short, mozilla::OriginAttributes const&, nsIDNSService::DNSFlags, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:609:14 (libxul.so+0x3c94b49) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.149+00:00] 09:45:44     INFO - GECKO(23721) |     #15 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1072:13 (libxul.so+0x3c93511) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.150+00:00] 09:45:44     INFO - GECKO(23721) |     #16 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1142:10 (libxul.so+0x3c95a25) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.151+00:00] 09:45:44     INFO - GECKO(23721) |     #17 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, nsIDNSService::DNSFlags, nsIDNSAdditionalInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x3c95a25)
[task 2025-12-14T09:45:44.151+00:00] 09:45:44     INFO - GECKO(23721) |     #18 mozilla::net::NetworkConnectivityService::RecheckDNS() /builds/worker/checkouts/gecko/netwerk/base/NetworkConnectivityService.cpp:400:15 (libxul.so+0x3b032a1) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.152+00:00] 09:45:44     INFO - GECKO(23721) |     #19 mozilla::net::NetworkConnectivityService::PerformChecks() /builds/worker/checkouts/gecko/netwerk/base/NetworkConnectivityService.cpp:233:3 (libxul.so+0x3b024a6) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.153+00:00] 09:45:44     INFO - GECKO(23721) |     #20 mozilla::net::NetworkConnectivityService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/NetworkConnectivityService.cpp (libxul.so+0x3b03444) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.153+00:00] 09:45:44     INFO - GECKO(23721) |     #21 non-virtual thunk to mozilla::net::NetworkConnectivityService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/NetworkConnectivityService.cpp (libxul.so+0x3b03659) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.154+00:00] 09:45:44     INFO - GECKO(23721) |     #22 NotifyObservers /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0x38b034a) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.155+00:00] 09:45:44     INFO - GECKO(23721) |     #23 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:287:19 (libxul.so+0x38b034a)
[task 2025-12-14T09:45:44.155+00:00] 09:45:44     INFO - GECKO(23721) |     #24 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x39704d5) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.156+00:00] 09:45:44     INFO - GECKO(23721) |     #25 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:966:10 (libxul.so+0x462202a) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.156+00:00] 09:45:44     INFO - GECKO(23721) |     #26 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:490:13 (libxul.so+0xa3017b8) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.157+00:00] 09:45:44     INFO - GECKO(23721) |     #27 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:586:12 (libxul.so+0xa3017b8)
[task 2025-12-14T09:45:44.157+00:00] 09:45:44     INFO - GECKO(23721) |     #28 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:653:10 (libxul.so+0xa31430e) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.158+00:00] 09:45:44     INFO - GECKO(23721) |     #29 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:658:10 (libxul.so+0xa31430e)
[task 2025-12-14T09:45:44.158+00:00] 09:45:44     INFO - GECKO(23721) |     #30 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3272:16 (libxul.so+0xa31430e)
[task 2025-12-14T09:45:44.159+00:00] 09:45:44     INFO - GECKO(23721) |     #31 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:384:10 (libxul.so+0xa301145) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.159+00:00] 09:45:44     INFO - GECKO(23721) |     #32 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:460:13 (libxul.so+0xa301145)
[task 2025-12-14T09:45:44.160+00:00] 09:45:44     INFO - GECKO(23721) |     #33 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:618:13 (libxul.so+0xa3019fc) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.161+00:00] 09:45:44     INFO - GECKO(23721) |     #34 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:653:10 (libxul.so+0xa302552) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.161+00:00] 09:45:44     INFO - GECKO(23721) |     #35 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:685:8 (libxul.so+0xa302552)
[task 2025-12-14T09:45:44.162+00:00] 09:45:44     INFO - GECKO(23721) |     #36 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:119:10 (libxul.so+0xa3afb7a) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.163+00:00] 09:45:44     INFO - GECKO(23721) |     #37 mozilla::dom::IdleRequestCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::IdleDeadline&, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/./WindowBinding.cpp:456:8 (libxul.so+0x647b97c) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.163+00:00] 09:45:44     INFO - GECKO(23721) |     #38 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/WindowBinding.h:392:12 (libxul.so+0x59057b0) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.164+00:00] 09:45:44     INFO - GECKO(23721) |     #39 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/WindowBinding.h:405:12 (libxul.so+0x59057b0)
[task 2025-12-14T09:45:44.164+00:00] 09:45:44     INFO - GECKO(23721) |     #40 mozilla::dom::IdleRequest::IdleRun(nsPIDOMWindowInner*, double, bool) /builds/worker/checkouts/gecko/dom/base/IdleRequest.cpp:70:13 (libxul.so+0x59057b0)
[task 2025-12-14T09:45:44.165+00:00] 09:45:44     INFO - GECKO(23721) |     #41 nsGlobalWindowInner::RunIdleRequest(mozilla::dom::IdleRequest*, double, bool) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:739:12 (libxul.so+0x57347b2) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.166+00:00] 09:45:44     INFO - GECKO(23721) |     #42 nsGlobalWindowInner::ExecuteIdleRequest(mozilla::TimeStamp) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:767:3 (libxul.so+0x5733a9b) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.166+00:00] 09:45:44     INFO - GECKO(23721) |     #43 IdleRequestExecutor::Run() /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:608:13 (libxul.so+0x5733812) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.167+00:00] 09:45:44     INFO - GECKO(23721) |     #44 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:705:16 (libxul.so+0x3934442) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.167+00:00] 09:45:44     INFO - GECKO(23721) |     #45 RunTask /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:228:71 (libxul.so+0x392f6c6) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.168+00:00] 09:45:44     INFO - GECKO(23721) |     #46 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1325:20 (libxul.so+0x392f6c6)
[task 2025-12-14T09:45:44.169+00:00] 09:45:44     INFO - GECKO(23721) |     #47 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1190:15 (libxul.so+0x392e4b6) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.169+00:00] 09:45:44     INFO - GECKO(23721) |     #48 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:641:36 (libxul.so+0x392e62f) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.170+00:00] 09:45:44     INFO - GECKO(23721) |     #49 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:333:37 (libxul.so+0x3936c14) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.171+00:00] 09:45:44     INFO - GECKO(23721) |     #50 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:549:5 (libxul.so+0x3936c14)
[task 2025-12-14T09:45:44.171+00:00] 09:45:44     INFO - GECKO(23721) |     #51 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1164:16 (libxul.so+0x394a163) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.172+00:00] 09:45:44     INFO - GECKO(23721) |     #52 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:461:10 (libxul.so+0x3950564) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.172+00:00] 09:45:44     INFO - GECKO(23721) |     #53 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x44d79dc) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.173+00:00] 09:45:44     INFO - GECKO(23721) |     #54 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:368:10 (libxul.so+0x4456228) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.173+00:00] 09:45:44     INFO - GECKO(23721) |     #55 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:361:3 (libxul.so+0x4456228)
[task 2025-12-14T09:45:44.174+00:00] 09:45:44     INFO - GECKO(23721) |     #56 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:343:3 (libxul.so+0x4456228)
[task 2025-12-14T09:45:44.174+00:00] 09:45:44     INFO - GECKO(23721) |     #57 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:152:27 (libxul.so+0x8f84253) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.175+00:00] 09:45:44     INFO - GECKO(23721) |     #58 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:555:33 (libxul.so+0x909515a) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.176+00:00] 09:45:44     INFO - GECKO(23721) |     #59 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:290:30 (libxul.so+0xa0351bb) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.176+00:00] 09:45:44     INFO - GECKO(23721) |     #60 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5918:22 (libxul.so+0xa19b84d) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.177+00:00] 09:45:44     INFO - GECKO(23721) |     #61 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6173:8 (libxul.so+0xa19c4e3) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.177+00:00] 09:45:44     INFO - GECKO(23721) |     #62 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6246:21 (libxul.so+0xa19cccd) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.178+00:00] 09:45:44     INFO - GECKO(23721) |     #63 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:46:12 (libxul.so+0xa1aab92) (BuildId: deca500e01d449fde852cff11ef4ea12c07c8d3b)
[task 2025-12-14T09:45:44.179+00:00] 09:45:44     INFO - GECKO(23721) |     #64 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:268:22 (firefox-bin+0x148e76) (BuildId: daa68ce97343695041ab969068951d301a185479)
[task 2025-12-14T09:45:44.179+00:00] 09:45:44     INFO - GECKO(23721) |     #65 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:532:16 (firefox-bin+0x148e76)
[task 2025-12-14T09:45:44.180+00:00] 09:45:44     INFO - GECKO(23721) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:133:13 in AssignAssumingAddRef
[task 2025-12-14T09:45:44.180+00:00] 09:45:44     INFO - GECKO(23721) | ==================
[task 2025-12-14T09:45:44.246+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.246+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.247+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.247+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.248+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.248+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:44.249+00:00] 09:45:44     INFO - GECKO(23721) | Exiting due to channel error.
[task 2025-12-14T09:45:45.289+00:00] 09:45:45     INFO - TEST-INFO | Main app process: killed by SIGIOT
```

---

## Comment 1 by continuation@gmail.com
*2025-12-14T18:39:55Z*

Some kind of DNS race. Maybe this is testing-only?

---

## Comment 2 by valentin.gosu@gmail.com
*2025-12-15T14:48:40Z*

This seems to be a race between [mozilla::net::NativeDNSResolverOverride::GetSingleton](https://searchfox.org/firefox-main/rev/bef781bbd7a225c428c2444d7d02e9f6eb327e94/netwerk/dns/GetAddrInfo.cpp#582) and [mozilla::net::GetAddrInfo](https://searchfox.org/firefox-main/rev/bef781bbd7a225c428c2444d7d02e9f6eb327e94/netwerk/dns/GetAddrInfo.cpp#376)

Note that the [mozilla::net::gOverrideService](https://searchfox.org/firefox-main/rev/bef781bbd7a225c428c2444d7d02e9f6eb327e94/netwerk/dns/GetAddrInfo.cpp#39) is only used in tests, so this should never happen for real life users.

---

## Comment 3 by valentin.gosu@gmail.com
*2025-12-15T14:49:26Z*

I've marked it sec-low because it can't be exploited.

---

## Comment 4 by continuation@gmail.com
*2025-12-15T14:52:41Z*

Thanks for the analysis. We can unhide it if it is testing only.

---

## Comment 5 by orangefactor@bots.tld
*2025-12-22T06:32:58Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-central: 1

## Table
| |**swr**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=2005925&startday=2025-12-15&endday=2025-12-21&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2025-12-29T06:25:37Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-central: 1

## Table
| |**swr**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=2005925&startday=2025-12-22&endday=2025-12-28&tree=all

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2026-01-19T12:00:57Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#close_intermittents.py).

---

## Comment 8 by orangefactor@bots.tld
*2026-01-26T06:29:31Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**swr**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=2005925&startday=2026-01-19&endday=2026-01-25&tree=all

---

## Comment 9 by valentin.gosu@gmail.com
*2026-01-27T10:00:54Z*

Created attachment 9540298
Bug 2005925 - Fix race on NativeDNSResolverOverride r=#necko

---

## Comment 10 by orangefactor@bots.tld
*2026-02-02T06:30:00Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**swr**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=2005925&startday=2026-01-26&endday=2026-02-01&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2026-02-09T06:30:54Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**swr**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=2005925&startday=2026-02-02&endday=2026-02-08&tree=all

---

## Comment 12 by pulsebot@bmo.tld
*2026-02-09T11:21:42Z*

Pushed by valentin.gosu@gmail.com:
https://github.com/mozilla-firefox/firefox/commit/76d9baa72ddd
https://hg.mozilla.org/integration/autoland/rev/556ecf259a73
Fix race on NativeDNSResolverOverride r=necko-reviewers,kershaw

---

## Comment 13 by agoloman@mozilla.com
*2026-02-09T21:28:56Z*

https://hg.mozilla.org/mozilla-central/rev/556ecf259a73

---
