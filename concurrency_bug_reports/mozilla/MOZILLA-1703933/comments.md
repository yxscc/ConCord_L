# Comments for MOZILLA-1703933

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-04-08T20:04:13Z*

**Filed by:** malexandru [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=335866837&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ZRfiJmOZTn2eD0vy0P-E6g/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-04-08T18:37:29.281Z] 18:37:29     INFO - TEST-OK | /html/infrastructure/urls/resolving-urls/query-encoding/windows-1251.html?include=eventsource | took 1246ms
[task 2021-04-08T18:37:29.283Z] 18:37:29     INFO - TEST-START | /html/infrastructure/urls/resolving-urls/query-encoding/windows-1251.html?include=loading
[task 2021-04-08T18:37:29.291Z] 18:37:29     INFO - Closing window 167
[task 2021-04-08T18:37:31.765Z] 18:37:31     INFO - PID 9623 | ==================
[task 2021-04-08T18:37:31.765Z] 18:37:31     INFO - PID 9623 | WARNING: ThreadSanitizer: data race (pid=9623)
[task 2021-04-08T18:37:31.765Z] 18:37:31     INFO - PID 9623 |   Read of size 1 at 0x7b64001b9fff by main thread:
[task 2021-04-08T18:37:31.769Z] 18:37:31     INFO - PID 9623 |     #0 IsHttp3Used /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1067:48 (libxul.so+0x12f77d9)
[task 2021-04-08T18:37:31.770Z] 18:37:31     INFO - PID 9623 |     #1 non-virtual thunk to mozilla::net::nsHttpTransaction::IsHttp3Used() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp (libxul.so+0x12f77d9)
[task 2021-04-08T18:37:31.771Z] 18:37:31     INFO - PID 9623 |     #2 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7383:24 (libxul.so+0x12a4cfe)
[task 2021-04-08T18:37:31.772Z] 18:37:31     INFO - PID 9623 |     #3 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x12a5ee8)
[task 2021-04-08T18:37:31.774Z] 18:37:31     INFO - PID 9623 |     #4 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:481:21 (libxul.so+0xd408e3)
[task 2021-04-08T18:37:31.776Z] 18:37:31     INFO - PID 9623 |     #5 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:390:21 (libxul.so+0xd4043e)
[task 2021-04-08T18:37:31.778Z] 18:37:31     INFO - PID 9623 |     #6 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xd41629)
[task 2021-04-08T18:37:31.781Z] 18:37:31     INFO - PID 9623 |     #7 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xb9130c)
[task 2021-04-08T18:37:31.783Z] 18:37:31     INFO - PID 9623 |     #8 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:470:16 (libxul.so+0xbeb837)
[task 2021-04-08T18:37:31.788Z] 18:37:31     INFO - PID 9623 |     #9 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:754:26 (libxul.so+0xbc4f84)
[task 2021-04-08T18:37:31.789Z] 18:37:31     INFO - PID 9623 |     #10 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:609:15 (libxul.so+0xbc36e2)
[task 2021-04-08T18:37:31.790Z] 18:37:31     INFO - PID 9623 |     #11 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:393:36 (libxul.so+0xbc3884)
[task 2021-04-08T18:37:31.791Z] 18:37:31     INFO - PID 9623 |     #12 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbef247)
[task 2021-04-08T18:37:31.792Z] 18:37:31     INFO - PID 9623 |     #13 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbef247)
[task 2021-04-08T18:37:31.792Z] 18:37:31     INFO - PID 9623 |     #14 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbd6cb1)
[task 2021-04-08T18:37:31.793Z] 18:37:31     INFO - PID 9623 |     #15 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbddc62)
[task 2021-04-08T18:37:31.794Z] 18:37:31     INFO - PID 9623 |     #16 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14ef33d)
[task 2021-04-08T18:37:31.794Z] 18:37:31     INFO - PID 9623 |     #17 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.795Z] 18:37:31     INFO - PID 9623 |     #18 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.796Z] 18:37:31     INFO - PID 9623 |     #19 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.797Z] 18:37:31     INFO - PID 9623 |     #20 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b22fb6)
[task 2021-04-08T18:37:31.797Z] 18:37:31     INFO - PID 9623 |     #21 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:273:30 (libxul.so+0x66dd328)
[task 2021-04-08T18:37:31.798Z] 18:37:31     INFO - PID 9623 |     #22 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5348:22 (libxul.so+0x67f8c6f)
[task 2021-04-08T18:37:31.799Z] 18:37:31     INFO - PID 9623 |     #23 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5539:8 (libxul.so+0x67f9ac7)
[task 2021-04-08T18:37:31.800Z] 18:37:31     INFO - PID 9623 |     #24 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5598:21 (libxul.so+0x67f9f14)
[task 2021-04-08T18:37:31.801Z] 18:37:31     INFO - PID 9623 |     #25 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x68048c2)
[task 2021-04-08T18:37:31.801Z] 18:37:31     INFO - PID 9623 |     #26 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.802Z] 18:37:31     INFO - PID 9623 |     #27 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:347:16 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.803Z] 18:37:31     INFO - PID 9623 |   Previous write of size 1 at 0x7b64001b9fff by thread T6 (mutexes: write M1442900):
<...>
[task 2021-04-08T18:37:31.872Z] 18:37:31     INFO - PID 9623 |   Mutex M1442900 (0x7b64001b9e50) created at:
[task 2021-04-08T18:37:31.873Z] 18:37:31     INFO - PID 9623 |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1224:3 (firefox+0x57aed)
[task 2021-04-08T18:37:31.874Z] 18:37:31     INFO - PID 9623 |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x1289a2)
[task 2021-04-08T18:37:31.874Z] 18:37:31     INFO - PID 9623 |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0x12f1762)
[task 2021-04-08T18:37:31.888Z] 18:37:31     INFO - PID 9623 |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0x12f1762)
[task 2021-04-08T18:37:31.888Z] 18:37:31     INFO - PID 9623 |     #4 mozilla::net::nsHttpTransaction::nsHttpTransaction() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:78:7 (libxul.so+0x12f1762)
[task 2021-04-08T18:37:31.888Z] 18:37:31     INFO - PID 9623 |     #5 mozilla::net::nsHttpChannel::SetupTransaction() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1420:24 (libxul.so+0x1283c14)
[task 2021-04-08T18:37:31.888Z] 18:37:31     INFO - PID 9623 |     #6 mozilla::net::nsHttpChannel::DoConnectActual(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:979:17 (libxul.so+0x1282bf5)
[task 2021-04-08T18:37:31.890Z] 18:37:31     INFO - PID 9623 |     #7 mozilla::net::nsHttpChannel::DoConnect(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:971:10 (libxul.so+0x1282a6b)
[task 2021-04-08T18:37:31.891Z] 18:37:31     INFO - PID 9623 |     #8 mozilla::net::nsHttpChannel::ContinueConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:935:10 (libxul.so+0x1280a2a)
[task 2021-04-08T18:37:31.892Z] 18:37:31     INFO - PID 9623 |     #9 mozilla::net::nsHttpChannel::TriggerNetwork() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9801:10 (libxul.so+0x1282194)
[task 2021-04-08T18:37:31.893Z] 18:37:31     INFO - PID 9623 |     #10 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:872:10 (libxul.so+0x127fe63)
[task 2021-04-08T18:37:31.894Z] 18:37:31     INFO - PID 9623 |     #11 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:809:10 (libxul.so+0x127ef24)
[task 2021-04-08T18:37:31.895Z] 18:37:31     INFO - PID 9623 |     #12 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:758:10 (libxul.so+0x127e949)
[task 2021-04-08T18:37:31.896Z] 18:37:31     INFO - PID 9623 |     #13 mozilla::net::nsHttpChannel::MaybeUseHTTPSRRForUpgrade(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x127dc34)
[task 2021-04-08T18:37:31.896Z] 18:37:31     INFO - PID 9623 |     #14 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:613:10 (libxul.so+0x127cace)
[task 2021-04-08T18:37:31.898Z] 18:37:31     INFO - PID 9623 |     #15 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:475:10 (libxul.so+0x127c29b)
[task 2021-04-08T18:37:31.898Z] 18:37:31     INFO - PID 9623 |     #16 mozilla::net::nsHttpChannel::ContinueBeginConnectWithResult() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7063:10 (libxul.so+0x12a1e4f)
[task 2021-04-08T18:37:31.899Z] 18:37:31     INFO - PID 9623 |     #17 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6791:8 (libxul.so+0x12a01c8)
[task 2021-04-08T18:37:31.900Z] 18:37:31     INFO - PID 9623 |     #18 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7161:10 (libxul.so+0x12a35d8)
[task 2021-04-08T18:37:31.901Z] 18:37:31     INFO - PID 9623 |     #19 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x12a375b)
[task 2021-04-08T18:37:31.902Z] 18:37:31     INFO - PID 9623 |     #20 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:408:18 (libxul.so+0xda8379)
[task 2021-04-08T18:37:31.903Z] 18:37:31     INFO - PID 9623 |     #21 Run /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:271:20 (libxul.so+0xda6034)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #22 operator() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:253:14 (libxul.so+0xda6034)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #23 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool)::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:301:9 (libxul.so+0xda6034)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #24 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0xd6476d)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #25 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:602:10 (libxul.so+0xd6476d)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #26 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:512:14 (libxul.so+0xd64352)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #27 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:488:19 (libxul.so+0xd63f48)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #28 mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:262:33 (libxul.so+0xd6ba6e)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #29 mozilla::net::nsProtocolProxyService::AsyncResolveInternal(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsICancelable**, bool, nsISerialEventTarget*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1571:15 (libxul.so+0xd6ac51)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #30 mozilla::net::nsProtocolProxyService::AsyncResolve2(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsISerialEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1589:10 (libxul.so+0xd6bae7)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #31 mozilla::net::nsHttpChannel::ResolveProxy() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3129:16 (libxul.so+0x129135c)
[task 2021-04-08T18:37:31.904Z] 18:37:31     INFO - PID 9623 |     #32 MaybeResolveProxyAndBeginConnect /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6487:7 (libxul.so+0x12cd754)
[task 2021-04-08T18:37:31.905Z] 18:37:31     INFO - PID 9623 |     #33 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6448:23 (libxul.so+0x12cd754)
[task 2021-04-08T18:37:31.905Z] 18:37:31     INFO - PID 9623 |     #34 std::_Function_handler<void (), mozilla::net::nsHttpChannel::AsyncOpenFinal(mozilla::TimeStamp)::$_45>::_M_invoke(std::_Any_data const&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:316:2 (libxul.so+0x12cd754)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #35 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0x13c09f4)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #36 Exec /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:533:23 (libxul.so+0x13c09f4)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #37 CompleteClassification /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:757:20 (libxul.so+0x13c09f4)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #38 operator() /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:914:38 (libxul.so+0x13c09f4)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #39 mozilla::detail::RunnableFunction<mozilla::net::AsyncUrlChannelClassifier::CheckChannel(nsIChannel*, std::function<void ()>&&)::$_0::operator()() const::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0x13c09f4)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #40 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:470:16 (libxul.so+0xbeb837)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #41 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:754:26 (libxul.so+0xbc4f84)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #42 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:609:15 (libxul.so+0xbc36e2)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #43 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:393:36 (libxul.so+0xbc3884)
[task 2021-04-08T18:37:31.906Z] 18:37:31     INFO - PID 9623 |     #44 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:136:37 (libxul.so+0xbef2aa)
[task 2021-04-08T18:37:31.907Z] 18:37:31     INFO - PID 9623 |     #45 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbef2aa)
[task 2021-04-08T18:37:31.908Z] 18:37:31     INFO - PID 9623 |     #46 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbd6cb1)
[task 2021-04-08T18:37:31.908Z] 18:37:31     INFO - PID 9623 |     #47 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbddc62)
[task 2021-04-08T18:37:31.909Z] 18:37:31     INFO - PID 9623 |     #48 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:109:5 (libxul.so+0x14ef3b0)
[task 2021-04-08T18:37:31.910Z] 18:37:31     INFO - PID 9623 |     #49 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.911Z] 18:37:31     INFO - PID 9623 |     #50 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.911Z] 18:37:31     INFO - PID 9623 |     #51 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147a27c)
[task 2021-04-08T18:37:31.912Z] 18:37:31     INFO - PID 9623 |     #52 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b22fb6)
[task 2021-04-08T18:37:31.912Z] 18:37:31     INFO - PID 9623 |     #53 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:273:30 (libxul.so+0x66dd328)
[task 2021-04-08T18:37:31.913Z] 18:37:31     INFO - PID 9623 |     #54 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5348:22 (libxul.so+0x67f8c6f)
[task 2021-04-08T18:37:31.914Z] 18:37:31     INFO - IOError on command, setting status to CRASH
[task 2021-04-08T18:37:31.916Z] 18:37:31     INFO - TEST-UNEXPECTED-CRASH | /html/infrastructure/urls/resolving-urls/query-encoding/windows-1251.html?include=loading | expected OK
[task 2021-04-08T18:37:31.916Z] 18:37:31     INFO - TEST-INFO took 2598ms
[task 2021-04-08T18:37:31.917Z] 18:37:31     INFO - PID 9623 |     #55 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5539:8 (libxul.so+0x67f9ac7)
[task 2021-04-08T18:37:31.918Z] 18:37:31     INFO - PID 9623 |     #56 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5598:21 (libxul.so+0x67f9f14)
[task 2021-04-08T18:37:31.919Z] 18:37:31     INFO - PID 9623 |     #57 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x68048c2)
[task 2021-04-08T18:37:31.920Z] 18:37:31     INFO - PID 9623 |     #58 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.921Z] 18:37:31     INFO - PID 9623 |     #59 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:347:16 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.922Z] 18:37:31     INFO - PID 9623 |   Thread T6 'Socket Thread' (tid=9637, running) created by main thread at:
[task 2021-04-08T18:37:31.922Z] 18:37:31     INFO - PID 9623 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5667b)
[task 2021-04-08T18:37:31.923Z] 18:37:31     INFO - PID 9623 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2021-04-08T18:37:31.924Z] 18:37:31     INFO - PID 9623 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2021-04-08T18:37:31.925Z] 18:37:31     INFO - PID 9623 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:613:18 (libxul.so+0xbd49ce)
[task 2021-04-08T18:37:31.926Z] 18:37:31     INFO - PID 9623 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xbdcada)
[task 2021-04-08T18:37:31.927Z] 18:37:31     INFO - PID 9623 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbe4537)
[task 2021-04-08T18:37:31.928Z] 18:37:31     INFO - PID 9623 |     #6 NS_NewNamedThread<14> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0xd89b5f)
[task 2021-04-08T18:37:31.928Z] 18:37:31     INFO - PID 9623 |     #7 mozilla::net::nsSocketTransportService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:770:7 (libxul.so+0xd89b5f)
[task 2021-04-08T18:37:31.929Z] 18:37:31     INFO - PID 9623 |     #8 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:8880:7 (libxul.so+0xb978ea)
[task 2021-04-08T18:37:31.930Z] 18:37:31     INFO - PID 9623 |     #9 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12235:10 (libxul.so+0xb97293)
[task 2021-04-08T18:37:31.931Z] 18:37:31     INFO - PID 9623 |     #10 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:177:46 (libxul.so+0xbae481)
[task 2021-04-08T18:37:31.932Z] 18:37:31     INFO - PID 9623 |     #11 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::MonitorAutoLock>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1276:17 (libxul.so+0xbae481)
[task 2021-04-08T18:37:31.933Z] 18:37:31     INFO - PID 9623 |     #12 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1465:10 (libxul.so+0xbaf107)
[task 2021-04-08T18:37:31.934Z] 18:37:31     INFO - PID 9623 |     #13 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xbb1fbd)
[task 2021-04-08T18:37:31.934Z] 18:37:31     INFO - PID 9623 |     #14 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:253:21 (libxul.so+0xbb1fbd)
[task 2021-04-08T18:37:31.935Z] 18:37:31     INFO - PID 9623 |     #15 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0xaf0be7)
[task 2021-04-08T18:37:31.936Z] 18:37:31     INFO - PID 9623 |     #16 operator= /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:774:5 (libxul.so+0xd2eea1)
[task 2021-04-08T18:37:31.937Z] 18:37:31     INFO - PID 9623 |     #17 InitializeSocketTransportService /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:436:29 (libxul.so+0xd2eea1)
[task 2021-04-08T18:37:31.938Z] 18:37:31     INFO - PID 9623 |     #18 mozilla::net::nsIOService::SetOffline(bool) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1306:7 (libxul.so+0xd2eea1)
[task 2021-04-08T18:37:31.939Z] 18:37:31     INFO - PID 9623 |     #19 mozilla::net::nsIOService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:319:3 (libxul.so+0xd2e0ad)
[task 2021-04-08T18:37:31.939Z] 18:37:31     INFO - PID 9623 |     #20 mozilla::net::nsIOService::GetInstance() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:493:9 (libxul.so+0xd2fc61)
[task 2021-04-08T18:37:31.940Z] 18:37:31     INFO - PID 9623 |     #21 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:9521:48 (libxul.so+0xb981f1)
[task 2021-04-08T18:37:31.941Z] 18:37:31     INFO - PID 9623 |     #22 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12235:10 (libxul.so+0xb97293)
[task 2021-04-08T18:37:31.942Z] 18:37:31     INFO - PID 9623 |     #23 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:177:46 (libxul.so+0xbae481)
[task 2021-04-08T18:37:31.943Z] 18:37:31     INFO - PID 9623 |     #24 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::MonitorAutoLock>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1276:17 (libxul.so+0xbae481)
[task 2021-04-08T18:37:31.944Z] 18:37:31     INFO - PID 9623 |     #25 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1465:10 (libxul.so+0xbaf107)
[task 2021-04-08T18:37:31.945Z] 18:37:31     INFO - PID 9623 |     #26 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xbb1acd)
[task 2021-04-08T18:37:31.946Z] 18:37:31     INFO - PID 9623 |     #27 CallGetService<nsIIOService> /builds/worker/workspace/obj-build/dist/include/nsServiceManagerUtils.h:52:10 (libxul.so+0x1bdc823)
[task 2021-04-08T18:37:31.947Z] 18:37:31     INFO - PID 9623 |     #28 nsScriptSecurityManager::Init() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1424:17 (libxul.so+0x1bdc823)
[task 2021-04-08T18:37:31.948Z] 18:37:31     INFO - PID 9623 |     #29 nsScriptSecurityManager::InitStatics() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1485:28 (libxul.so+0x1bdce11)
[task 2021-04-08T18:37:31.949Z] 18:37:31     INFO - PID 9623 |     #30 nsXPConnect::InitStatics() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:154:3 (libxul.so+0x1a9ef63)
[task 2021-04-08T18:37:31.950Z] 18:37:31     INFO - PID 9623 |     #31 xpcModuleCtor() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x1a73112)
[task 2021-04-08T18:37:31.951Z] 18:37:31     INFO - PID 9623 |     #32 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:100:7 (libxul.so+0x5328fb7)
[task 2021-04-08T18:37:31.952Z] 18:37:31     INFO - PID 9623 |     #33 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:408:5 (libxul.so+0xba9efb)
[task 2021-04-08T18:37:31.953Z] 18:37:31     INFO - PID 9623 |     #34 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:445:51 (libxul.so+0xc1289a)
[task 2021-04-08T18:37:31.954Z] 18:37:31     INFO - PID 9623 |     #35 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1702:8 (libxul.so+0x67ef09d)
[task 2021-04-08T18:37:31.954Z] 18:37:31     INFO - PID 9623 |     #36 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5535:22 (libxul.so+0x67f9ab1)
[task 2021-04-08T18:37:31.956Z] 18:37:31     INFO - PID 9623 |     #37 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5598:21 (libxul.so+0x67f9f14)
[task 2021-04-08T18:37:31.957Z] 18:37:31     INFO - PID 9623 |     #38 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x68048c2)
[task 2021-04-08T18:37:31.957Z] 18:37:31     INFO - PID 9623 |     #39 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:220:22 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.958Z] 18:37:31     INFO - PID 9623 |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:347:16 (firefox+0xc7c60)
[task 2021-04-08T18:37:31.959Z] 18:37:31     INFO - PID 9623 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1067:48 in IsHttp3Used
[task 2021-04-08T18:37:31.960Z] 18:37:31     INFO - PID 9623 | ==================
[task 2021-04-08T18:37:31.961Z] 18:37:31     INFO - PID 9623 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=11.1681) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2021-04-08T18:37:31.962Z] 18:37:31     INFO - PID 9623 | Exiting due to channel error.
[task 2021-04-08T18:37:31.963Z] 18:37:31     INFO - PID 9623 | Exiting due to channel error.
[task 2021-04-08T18:37:31.963Z] 18:37:31     INFO - PID 9623 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=5.73572) Exiting due to channel error.
[task 2021-04-08T18:37:31.964Z] 18:37:31     INFO - PID 9623 | Exiting due to channel error.
[task 2021-04-08T18:37:32.921Z] 18:37:32     INFO - PID 9623 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=165.74) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=164.221) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=11.1681) |[C1][GFX1-]: ClientLayerManager::BeginTransaction with IPC channel down. GPU process may have died. (t=11.283)
[task 2021-04-08T18:37:32.921Z] 18:37:32     INFO - Browser exited with return code -6
[task 2021-04-08T18:37:32.922Z] 18:37:32     INFO - PROCESS LEAKS None
[task 2021-04-08T18:37:32.924Z] 18:37:32     INFO - Closing logging queue
[task 2021-04-08T18:37:32.926Z] 18:37:32     INFO - queue closed
[task 2021-04-08T18:37:32.965Z] 18:37:32     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2021-04-08T18:37:32.966Z] 18:37:32     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox --marionette about:blank -profile /tmp/tmpneykh2_j
[task 2021-04-08T18:37:32.973Z] 18:37:32     INFO - PID 9763 | 1617906893446	Marionette	INFO	Marionette enabled
[task 2021-04-08T18:37:32.974Z] 18:37:32     INFO - PID 9763 | console.warn: SearchSettings: "get: No settings file exists, new profile?" (new NotFoundError("Could not open the file at /tmp/tmp70q_qe5p/search.json.mozlz4", (void 0)))
[task 2021-04-08T18:37:32.975Z] 18:37:32     INFO - PID 9763 | 1617906917805	Marionette	INFO	Listening on port 54082
[task 2021-04-08T18:37:32.976Z] 18:37:32     INFO - Starting runner
[task 2021-04-08T18:37:35.252Z] 18:37:35     INFO - TEST-START | /html/infrastructure/urls/resolving-urls/query-encoding/windows-1251.html?include=workers```

---

## Comment 1 by orangefactor@bots.tld
*2021-04-12T06:32:52Z*

1 failures in 3854 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-04-05&endday=2021-04-11&tree=all

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2021-05-04T17:03:39Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 3 by orangefactor@bots.tld
*2021-05-10T06:19:28Z*

1 failures in 3279 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-05-03&endday=2021-05-09&tree=all

---

## Comment 4 by dluca@mozilla.com
*2021-06-01T08:05:31Z*

Recent log:
https://treeherder.mozilla.org/logviewer?job_id=341371227&repo=mozilla-central&lineNumber=4392

---

## Comment 5 by orangefactor@bots.tld
*2021-06-07T06:14:47Z*

2 failures in 3065 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-05-31&endday=2021-06-06&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2021-06-21T06:31:38Z*

1 failures in 2888 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-06-14&endday=2021-06-20&tree=all

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2021-07-13T17:03:43Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 8 by orangefactor@bots.tld
*2021-07-19T06:16:52Z*

1 failures in 2224 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-07-12&endday=2021-07-18&tree=all

---

## Comment 9 by malexandru@mozilla.com
*2021-07-20T14:59:12Z*

Recent failure log: https://treeherder.mozilla.org/logviewer?job_id=345725020&repo=mozilla-central&lineNumber=5436

---

## Comment 10 by orangefactor@bots.tld
*2021-07-26T06:19:28Z*

1 failures in 2940 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-07-19&endday=2021-07-25&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2021-08-16T06:27:53Z*

1 failures in 3025 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-08-09&endday=2021-08-15&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2021-08-23T06:37:14Z*

1 failures in 2899 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-08-16&endday=2021-08-22&tree=all

---

## Comment 13 by release-mgmt-account-bot@mozilla.tld
*2021-09-14T17:02:58Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 14 by malexandru@mozilla.com
*2021-10-17T23:09:00Z*

Recent failure log: https://treeherder.mozilla.org/logviewer?job_id=355095260&repo=autoland&lineNumber=11485

---

## Comment 15 by orangefactor@bots.tld
*2021-10-18T06:41:15Z*

1 failures in 3315 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-10-11&endday=2021-10-17&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2021-11-01T06:34:23Z*

1 failures in 2845 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1703933&startday=2021-10-25&endday=2021-10-31&tree=all

---

## Comment 17 by jstutte@mozilla.com
*2021-11-01T08:21:44Z*

Hi Kershaw, I assume you might want to take a look here?

---

## Comment 18 by kershaw@mozilla.com
*2021-11-01T09:20:52Z*

Created attachment 9248600
Bug 1703933 - Avoid racing on mIsHttp3Used, r=#necko

---

## Comment 19 by pulsebot@bmo.tld
*2021-11-01T11:54:10Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0c49cf0b629b
Avoid racing on mIsHttp3Used, r=necko-reviewers,valentin

---

## Comment 20 by aryx.bugmail@gmx-topmail.de
*2021-11-01T22:03:13Z*

https://hg.mozilla.org/mozilla-central/rev/0c49cf0b629b

---

## Comment 21 by valentin.gosu@gmail.com
*2021-12-08T16:36:39Z*

*** Bug 1727005 has been marked as a duplicate of this bug. ***

---
