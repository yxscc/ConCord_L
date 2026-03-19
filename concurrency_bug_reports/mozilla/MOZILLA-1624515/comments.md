# Comments for MOZILLA-1624515

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-03-24T03:49:15Z*

**Filed by:** apavel [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=294460666&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/f-LHk5UwSFmIE4UjGvN_ew/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-03-24T03:04:48.496Z] 03:04:48     INFO - TEST-START | layout/style/test/test_css_cross_domain.html
[task 2020-03-24T03:04:54.176Z] 03:04:54     INFO - GECKO(1326) | ==================
[task 2020-03-24T03:04:54.176Z] 03:04:54     INFO - GECKO(1326) | WARNING: ThreadSanitizer: data race (pid=1326)
[task 2020-03-24T03:04:54.177Z] 03:04:54     INFO - GECKO(1326) |   Write of size 4 at 0x7b38001b7b08 by main thread (mutexes: write M1314639):
[task 2020-03-24T03:04:54.177Z] 03:04:54     INFO - GECKO(1326) |     #0 mozilla::net::CacheStorageService::OnMemoryConsumptionChange(mozilla::net::CacheMemoryConsumer*, unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1273:41 (libxul.so+0xf7cc77)
[task 2020-03-24T03:04:54.177Z] 03:04:54     INFO - GECKO(1326) |     #1 mozilla::net::CacheMemoryConsumer::DoMemoryReport(unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:71:34 (libxul.so+0xf7cbd0)
[task 2020-03-24T03:04:54.177Z] 03:04:54     INFO - GECKO(1326) |     #2 EnsureBuffer /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileMetadata.cpp:1011:5 (libxul.so+0xf2dcf1)
[task 2020-03-24T03:04:54.178Z] 03:04:54     INFO - GECKO(1326) |     #3 mozilla::net::CacheFileMetadata::SetElement(char const*, char const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileMetadata.cpp:455:10 (libxul.so+0xf2dcf1)
[task 2020-03-24T03:04:54.178Z] 03:04:54     INFO - GECKO(1326) |     #4 mozilla::net::CacheFile::SetElement(char const*, char const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheFile.cpp:1116:21 (libxul.so+0xf23638)
[task 2020-03-24T03:04:54.178Z] 03:04:54     INFO - GECKO(1326) |     #5 SetMetaDataElement /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1419:17 (libxul.so+0xf73537)
[task 2020-03-24T03:04:54.178Z] 03:04:54     INFO - GECKO(1326) |     #6 mozilla::net::CacheEntryHandle::SetMetaDataElement(char const*, char const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:500:20 (libxul.so+0xf73537)
[task 2020-03-24T03:04:54.179Z] 03:04:54     INFO - GECKO(1326) |     #7 mozilla::net::DoAddCacheEntryHeaders(mozilla::net::nsHttpChannel*, nsICacheEntry*, mozilla::net::nsHttpRequestHead*, mozilla::net::nsHttpResponseHead*, nsISupports*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5639:15 (libxul.so+0x10f5034)
[task 2020-03-24T03:04:54.179Z] 03:04:54     INFO - GECKO(1326) |     #8 AddCacheEntryHeaders /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5653:10 (libxul.so+0x10e8bce)
[task 2020-03-24T03:04:54.179Z] 03:04:54     INFO - GECKO(1326) |     #9 mozilla::net::nsHttpChannel::InitCacheEntry() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5492:8 (libxul.so+0x10e8bce)
[task 2020-03-24T03:04:54.180Z] 03:04:54     INFO - GECKO(1326) |     #10 mozilla::net::nsHttpChannel::ContinueProcessNormal(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3056:10 (libxul.so+0x10e8f57)
[task 2020-03-24T03:04:54.188Z] 03:04:54     INFO - GECKO(1326) |     #11 mozilla::net::nsHttpChannel::ProcessNormal() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3023:10 (libxul.so+0x10e6664)
[task 2020-03-24T03:04:54.189Z] 03:04:54     INFO - GECKO(1326) |     #12 mozilla::net::nsHttpChannel::ContinueProcessResponse3(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x10e5dc8)
[task 2020-03-24T03:04:54.190Z] 03:04:54     INFO - GECKO(1326) |     #13 mozilla::net::nsHttpChannel::ContinueProcessResponse2(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2687:10 (libxul.so+0x10e579f)
[task 2020-03-24T03:04:54.190Z] 03:04:54     INFO - GECKO(1326) |     #14 mozilla::net::nsHttpChannel::ContinueProcessResponse1() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2660:10 (libxul.so+0x10e4164)
[task 2020-03-24T03:04:54.191Z] 03:04:54     INFO - GECKO(1326) |     #15 mozilla::net::nsHttpChannel::ProcessResponse() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2553:10 (libxul.so+0x10e3d40)
[task 2020-03-24T03:04:54.194Z] 03:04:54     INFO - GECKO(1326) |     #16 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7794:31 (libxul.so+0x1101b58)
[task 2020-03-24T03:04:54.195Z] 03:04:54     INFO - GECKO(1326) |     #17 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1102295)
[task 2020-03-24T03:04:54.196Z] 03:04:54     INFO - GECKO(1326) |     #18 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:518:21 (libxul.so+0xbfc674)
[task 2020-03-24T03:04:54.197Z] 03:04:54     INFO - GECKO(1326) |     #19 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:427:21 (libxul.so+0xbfc215)
[task 2020-03-24T03:04:54.199Z] 03:04:54     INFO - GECKO(1326) |     #20 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xbfd3a9)
[task 2020-03-24T03:04:54.200Z] 03:04:54     INFO - GECKO(1326) |     #21 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:93:20 (libxul.so+0xa685ac)
[task 2020-03-24T03:04:54.204Z] 03:04:54     INFO - GECKO(1326) |     #22 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xaaafc1)
[task 2020-03-24T03:04:54.205Z] 03:04:54     INFO - GECKO(1326) |     #23 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xaafa62)
[task 2020-03-24T03:04:54.205Z] 03:04:54     INFO - GECKO(1326) |     #24 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x132cb09)
[task 2020-03-24T03:04:54.206Z] 03:04:54     INFO - GECKO(1326) |     #25 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.207Z] 03:04:54     INFO - GECKO(1326) |     #26 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.207Z] 03:04:54     INFO - GECKO(1326) |     #27 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.208Z] 03:04:54     INFO - GECKO(1326) |     #28 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x47883e3)
[task 2020-03-24T03:04:54.208Z] 03:04:54     INFO - GECKO(1326) |     #29 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x62cf9a5)
[task 2020-03-24T03:04:54.208Z] 03:04:54     INFO - GECKO(1326) |     #30 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4614:22 (libxul.so+0x63e25da)
[task 2020-03-24T03:04:54.209Z] 03:04:54     INFO - GECKO(1326) |     #31 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4749:8 (libxul.so+0x63e31c3)
[task 2020-03-24T03:04:54.209Z] 03:04:54     INFO - GECKO(1326) |     #32 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4800:21 (libxul.so+0x63e3514)
[task 2020-03-24T03:04:54.209Z] 03:04:54     INFO - GECKO(1326) |     #33 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x63ee002)
[task 2020-03-24T03:04:54.210Z] 03:04:54     INFO - GECKO(1326) |     #34 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.211Z] 03:04:54     INFO - GECKO(1326) |     #35 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.212Z] 03:04:54     INFO - GECKO(1326) |   Previous read of size 4 at 0x7b38001b7b08 by thread T16:
[task 2020-03-24T03:04:54.216Z] 03:04:54     INFO - GECKO(1326) |     [failed to restore the stack]
[task 2020-03-24T03:04:54.218Z] 03:04:54     INFO - GECKO(1326) |   Location is heap block of size 216 at 0x7b38001b7b00 allocated by main thread:
[task 2020-03-24T03:04:54.218Z] 03:04:54     INFO - GECKO(1326) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (firefox+0x558c4)
[task 2020-03-24T03:04:54.219Z] 03:04:54     INFO - GECKO(1326) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xc9e78)
[task 2020-03-24T03:04:54.220Z] 03:04:54     INFO - GECKO(1326) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xf1bd96)
[task 2020-03-24T03:04:54.220Z] 03:04:54     INFO - GECKO(1326) |     #3 mozilla::net::CacheFile::Init(nsTSubstring<char> const&, bool, bool, bool, bool, bool, mozilla::net::CacheFileListener*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheFile.cpp:237:19 (libxul.so+0xf1bd96)
[task 2020-03-24T03:04:54.221Z] 03:04:54     INFO - GECKO(1326) |     #4 mozilla::net::CacheEntry::Load(bool, bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:433:19 (libxul.so+0xf1a90d)
[task 2020-03-24T03:04:54.222Z] 03:04:54     INFO - GECKO(1326) |     #5 Open /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:334:7 (libxul.so+0xf19458)
[task 2020-03-24T03:04:54.222Z] 03:04:54     INFO - GECKO(1326) |     #6 mozilla::net::CacheEntry::AsyncOpen(nsICacheEntryOpenCallback*, unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:314:8 (libxul.so+0xf19458)
[task 2020-03-24T03:04:54.223Z] 03:04:54     INFO - GECKO(1326) |     #7 mozilla::net::CacheStorage::AsyncOpenURI(nsIURI*, nsTSubstring<char> const&, unsigned int, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorage.cpp:104:19 (libxul.so+0xf16b45)
[task 2020-03-24T03:04:54.225Z] 03:04:54     INFO - GECKO(1326) |     #8 mozilla::net::nsHttpChannel::OpenCacheEntryInternal(bool, nsIApplicationCache*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4163:24 (libxul.so+0x10eed6b)
[task 2020-03-24T03:04:54.226Z] 03:04:54     INFO - GECKO(1326) |     #9 mozilla::net::nsHttpChannel::OpenCacheEntry(bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3966:10 (libxul.so+0x10d8de3)
[task 2020-03-24T03:04:54.226Z] 03:04:54     INFO - GECKO(1326) |     #10 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:773:8 (libxul.so+0x10d8668)
[task 2020-03-24T03:04:54.227Z] 03:04:54     INFO - GECKO(1326) |     #11 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:761:10 (libxul.so+0x10d7969)
[task 2020-03-24T03:04:54.229Z] 03:04:54     INFO - GECKO(1326) |     #12 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:710:10 (libxul.so+0x10d6e09)
[task 2020-03-24T03:04:54.230Z] 03:04:54     INFO - GECKO(1326) |     #13 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:636:10 (libxul.so+0x10d56dd)
[task 2020-03-24T03:04:54.230Z] 03:04:54     INFO - GECKO(1326) |     #14 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:513:10 (libxul.so+0x10d511c)
[task 2020-03-24T03:04:54.232Z] 03:04:54     INFO - GECKO(1326) |     #15 mozilla::net::nsHttpChannel::ContinueBeginConnectWithResult() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7085:10 (libxul.so+0x10fde2e)
[task 2020-03-24T03:04:54.233Z] 03:04:54     INFO - GECKO(1326) |     #16 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6882:8 (libxul.so+0x10fc0e2)
[task 2020-03-24T03:04:54.233Z] 03:04:54     INFO - GECKO(1326) |     #17 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7183:10 (libxul.so+0x10ff185)
[task 2020-03-24T03:04:54.234Z] 03:04:54     INFO - GECKO(1326) |     #18 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x10ff2fb)
[task 2020-03-24T03:04:54.235Z] 03:04:54     INFO - GECKO(1326) |     #19 mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)::operator()(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool) const /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:364:26 (libxul.so+0xc62e0d)
[task 2020-03-24T03:04:54.237Z] 03:04:54     INFO - GECKO(1326) |     #20 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:301:9 (libxul.so+0xc62f5e)
[task 2020-03-24T03:04:54.237Z] 03:04:54     INFO - GECKO(1326) |     #21 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0xc20e2d)
[task 2020-03-24T03:04:54.238Z] 03:04:54     INFO - GECKO(1326) |     #22 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:597:10 (libxul.so+0xc20e2d)
[task 2020-03-24T03:04:54.239Z] 03:04:54     INFO - GECKO(1326) |     #23 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:507:14 (libxul.so+0xc20a52)
[task 2020-03-24T03:04:54.239Z] 03:04:54     INFO - GECKO(1326) |     #24 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:483:19 (libxul.so+0xc20648)
[task 2020-03-24T03:04:54.240Z] 03:04:54     INFO - GECKO(1326) |     #25 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:373:30 (libxul.so+0xc628aa)
[task 2020-03-24T03:04:54.241Z] 03:04:54     INFO - GECKO(1326) |     #26 OnQueryComplete /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:319:5 (libxul.so+0xc5da2f)
[task 2020-03-24T03:04:54.242Z] 03:04:54     INFO - GECKO(1326) |     #27 non-virtual thunk to mozilla::net::nsAsyncResolveRequest::OnQueryComplete(nsresult, nsTSubstring<char> const&, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp (libxul.so+0xc5da2f)
[task 2020-03-24T03:04:54.243Z] 03:04:54     INFO - GECKO(1326) |     #28 mozilla::net::ExecuteCallback::Run() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:118:16 (libxul.so+0xc1ada4)
[task 2020-03-24T03:04:54.244Z] 03:04:54     INFO - GECKO(1326) |     #29 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xaaafc1)
[task 2020-03-24T03:04:54.244Z] 03:04:54     INFO - GECKO(1326) |     #30 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xaafa62)
[task 2020-03-24T03:04:54.244Z] 03:04:54     INFO - GECKO(1326) |     #31 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x132cb09)
[task 2020-03-24T03:04:54.246Z] 03:04:54     INFO - GECKO(1326) |     #32 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.247Z] 03:04:54     INFO - GECKO(1326) |     #33 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.247Z] 03:04:54     INFO - GECKO(1326) |     #34 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.247Z] 03:04:54     INFO - GECKO(1326) |     #35 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x47883e3)
[task 2020-03-24T03:04:54.249Z] 03:04:54     INFO - GECKO(1326) |     #36 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x62cf9a5)
[task 2020-03-24T03:04:54.249Z] 03:04:54     INFO - GECKO(1326) |     #37 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4614:22 (libxul.so+0x63e25da)
[task 2020-03-24T03:04:54.251Z] 03:04:54     INFO - GECKO(1326) |     #38 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4749:8 (libxul.so+0x63e31c3)
[task 2020-03-24T03:04:54.252Z] 03:04:54     INFO - GECKO(1326) |     #39 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4800:21 (libxul.so+0x63e3514)
[task 2020-03-24T03:04:54.252Z] 03:04:54     INFO - GECKO(1326) |     #40 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x63ee002)
[task 2020-03-24T03:04:54.252Z] 03:04:54     INFO - GECKO(1326) |     #41 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.253Z] 03:04:54     INFO - GECKO(1326) |     #42 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.253Z] 03:04:54     INFO - GECKO(1326) |   Mutex M1314639 (0x7b44001a7ae8) created at:
[task 2020-03-24T03:04:54.253Z] 03:04:54     INFO - GECKO(1326) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:1225:3 (firefox+0x5868d)
[task 2020-03-24T03:04:54.255Z] 03:04:54     INFO - GECKO(1326) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:96:3 (firefox+0x1211c2)
[task 2020-03-24T03:04:54.255Z] 03:04:54     INFO - GECKO(1326) |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0xf26619)
[task 2020-03-24T03:04:54.256Z] 03:04:54     INFO - GECKO(1326) |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0xf26619)
[task 2020-03-24T03:04:54.257Z] 03:04:54     INFO - GECKO(1326) |     #4 mozilla::net::CacheFile::CacheFile() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFile.cpp:161:7 (libxul.so+0xf26619)
[task 2020-03-24T03:04:54.258Z] 03:04:54     INFO - GECKO(1326) |     #5 mozilla::net::CacheEntry::Load(bool, bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:409:15 (libxul.so+0xf1a6f9)
[task 2020-03-24T03:04:54.258Z] 03:04:54     INFO - GECKO(1326) |     #6 Open /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:334:7 (libxul.so+0xf19458)
[task 2020-03-24T03:04:54.260Z] 03:04:54     INFO - GECKO(1326) |     #7 mozilla::net::CacheEntry::AsyncOpen(nsICacheEntryOpenCallback*, unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:314:8 (libxul.so+0xf19458)
[task 2020-03-24T03:04:54.260Z] 03:04:54     INFO - GECKO(1326) |     #8 mozilla::net::CacheStorage::AsyncOpenURI(nsIURI*, nsTSubstring<char> const&, unsigned int, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorage.cpp:104:19 (libxul.so+0xf16b45)
[task 2020-03-24T03:04:54.261Z] 03:04:54     INFO - GECKO(1326) |     #9 mozilla::net::nsHttpChannel::OpenCacheEntryInternal(bool, nsIApplicationCache*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4163:24 (libxul.so+0x10eed6b)
[task 2020-03-24T03:04:54.262Z] 03:04:54     INFO - GECKO(1326) |     #10 mozilla::net::nsHttpChannel::OpenCacheEntry(bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3966:10 (libxul.so+0x10d8de3)
[task 2020-03-24T03:04:54.262Z] 03:04:54     INFO - GECKO(1326) |     #11 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:773:8 (libxul.so+0x10d8668)
[task 2020-03-24T03:04:54.263Z] 03:04:54     INFO - GECKO(1326) |     #12 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:761:10 (libxul.so+0x10d7969)
[task 2020-03-24T03:04:54.264Z] 03:04:54     INFO - GECKO(1326) |     #13 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:710:10 (libxul.so+0x10d6e09)
[task 2020-03-24T03:04:54.265Z] 03:04:54     INFO - GECKO(1326) |     #14 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:636:10 (libxul.so+0x10d56dd)
[task 2020-03-24T03:04:54.266Z] 03:04:54     INFO - GECKO(1326) |     #15 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:513:10 (libxul.so+0x10d511c)
[task 2020-03-24T03:04:54.266Z] 03:04:54     INFO - GECKO(1326) |     #16 mozilla::net::nsHttpChannel::ContinueBeginConnectWithResult() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7085:10 (libxul.so+0x10fde2e)
[task 2020-03-24T03:04:54.267Z] 03:04:54     INFO - GECKO(1326) |     #17 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6882:8 (libxul.so+0x10fc0e2)
[task 2020-03-24T03:04:54.267Z] 03:04:54     INFO - GECKO(1326) |     #18 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7183:10 (libxul.so+0x10ff185)
[task 2020-03-24T03:04:54.268Z] 03:04:54     INFO - GECKO(1326) |     #19 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x10ff2fb)
[task 2020-03-24T03:04:54.269Z] 03:04:54     INFO - GECKO(1326) |     #20 mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)::operator()(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool) const /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:364:26 (libxul.so+0xc62e0d)
[task 2020-03-24T03:04:54.270Z] 03:04:54     INFO - GECKO(1326) |     #21 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:301:9 (libxul.so+0xc62f5e)
[task 2020-03-24T03:04:54.270Z] 03:04:54     INFO - GECKO(1326) |     #22 operator() /builds/worker/fetches/clang/bin/../lib/gcc/x86_64-unknown-linux-gnu/7.4.0/../../../../include/c++/7.4.0/bits/std_function.h:706:14 (libxul.so+0xc20e2d)
[task 2020-03-24T03:04:54.272Z] 03:04:54     INFO - GECKO(1326) |     #23 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:597:10 (libxul.so+0xc20e2d)
[task 2020-03-24T03:04:54.272Z] 03:04:54     INFO - GECKO(1326) |     #24 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:507:14 (libxul.so+0xc20a52)
[task 2020-03-24T03:04:54.273Z] 03:04:54     INFO - GECKO(1326) |     #25 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:483:19 (libxul.so+0xc20648)
[task 2020-03-24T03:04:54.273Z] 03:04:54     INFO - GECKO(1326) |     #26 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:373:30 (libxul.so+0xc628aa)
[task 2020-03-24T03:04:54.275Z] 03:04:54     INFO - GECKO(1326) |     #27 OnQueryComplete /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:319:5 (libxul.so+0xc5da2f)
[task 2020-03-24T03:04:54.275Z] 03:04:54     INFO - GECKO(1326) |     #28 non-virtual thunk to mozilla::net::nsAsyncResolveRequest::OnQueryComplete(nsresult, nsTSubstring<char> const&, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp (libxul.so+0xc5da2f)
[task 2020-03-24T03:04:54.278Z] 03:04:54     INFO - GECKO(1326) |     #29 mozilla::net::ExecuteCallback::Run() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:118:16 (libxul.so+0xc1ada4)
[task 2020-03-24T03:04:54.278Z] 03:04:54     INFO - GECKO(1326) |     #30 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xaaafc1)
[task 2020-03-24T03:04:54.278Z] 03:04:54     INFO - GECKO(1326) |     #31 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xaafa62)
[task 2020-03-24T03:04:54.278Z] 03:04:54     INFO - GECKO(1326) |     #32 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x132cb09)
[task 2020-03-24T03:04:54.285Z] 03:04:54     INFO - GECKO(1326) |     #33 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.286Z] 03:04:54     INFO - GECKO(1326) |     #34 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.287Z] 03:04:54     INFO - GECKO(1326) |     #35 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12bdc2c)
[task 2020-03-24T03:04:54.288Z] 03:04:54     INFO - GECKO(1326) |     #36 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x47883e3)
[task 2020-03-24T03:04:54.289Z] 03:04:54     INFO - GECKO(1326) |     #37 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x62cf9a5)
[task 2020-03-24T03:04:54.289Z] 03:04:54     INFO - GECKO(1326) |     #38 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4614:22 (libxul.so+0x63e25da)
[task 2020-03-24T03:04:54.290Z] 03:04:54     INFO - GECKO(1326) |     #39 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4749:8 (libxul.so+0x63e31c3)
[task 2020-03-24T03:04:54.291Z] 03:04:54     INFO - GECKO(1326) |     #40 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4800:21 (libxul.so+0x63e3514)
[task 2020-03-24T03:04:54.291Z] 03:04:54     INFO - GECKO(1326) |     #41 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x63ee002)
[task 2020-03-24T03:04:54.291Z] 03:04:54     INFO - GECKO(1326) |     #42 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.291Z] 03:04:54     INFO - GECKO(1326) |     #43 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.292Z] 03:04:54     INFO - GECKO(1326) |   Thread T16 'Cache2 I/O' (tid=1354, running) created by main thread at:
[task 2020-03-24T03:04:54.292Z] 03:04:54     INFO - GECKO(1326) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (firefox+0x571ab)
[task 2020-03-24T03:04:54.293Z] 03:04:54     INFO - GECKO(1326) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c383)
[task 2020-03-24T03:04:54.293Z] 03:04:54     INFO - GECKO(1326) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x308c2)
[task 2020-03-24T03:04:54.294Z] 03:04:54     INFO - GECKO(1326) |     #3 Init /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:252:7 (libxul.so+0xf42005)
[task 2020-03-24T03:04:54.294Z] 03:04:54     INFO - GECKO(1326) |     #4 mozilla::net::CacheFileIOManager::InitInternal() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1144:19 (libxul.so+0xf42005)
[task 2020-03-24T03:04:54.295Z] 03:04:54     INFO - GECKO(1326) |     #5 mozilla::net::CacheFileIOManager::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1132:24 (libxul.so+0xf41b46)
[task 2020-03-24T03:04:54.296Z] 03:04:54     INFO - GECKO(1326) |     #6 mozilla::net::CacheObserver::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheObserver.cpp:301:5 (libxul.so+0xf728f4)
[task 2020-03-24T03:04:54.296Z] 03:04:54     INFO - GECKO(1326) |     #7 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:65:19 (libxul.so+0xa14a23)
[task 2020-03-24T03:04:54.297Z] 03:04:54     INFO - GECKO(1326) |     #8 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:292:19 (libxul.so+0xa178c0)
[task 2020-03-24T03:04:54.297Z] 03:04:54     INFO - GECKO(1326) |     #9 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:930:13 (libxul.so+0x63f14d0)
[task 2020-03-24T03:04:54.298Z] 03:04:54     INFO - GECKO(1326) |     #10 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4401:16 (libxul.so+0x63e1f92)
[task 2020-03-24T03:04:54.300Z] 03:04:54     INFO - GECKO(1326) |     #11 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4749:8 (libxul.so+0x63e31c3)
[task 2020-03-24T03:04:54.300Z] 03:04:54     INFO - GECKO(1326) |     #12 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4800:21 (libxul.so+0x63e3514)
[task 2020-03-24T03:04:54.301Z] 03:04:54     INFO - GECKO(1326) |     #13 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x63ee002)
[task 2020-03-24T03:04:54.302Z] 03:04:54     INFO - GECKO(1326) |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.303Z] 03:04:54     INFO - GECKO(1326) |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xc8b63)
[task 2020-03-24T03:04:54.303Z] 03:04:54     INFO - GECKO(1326) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1273:41 in mozilla::net::CacheStorageService::OnMemoryConsumptionChange(mozilla::net::CacheMemoryConsumer*, unsigned int)
[task 2020-03-24T03:04:54.304Z] 03:04:54     INFO - GECKO(1326) | ==================
[task 2020-03-24T03:04:54.324Z] 03:04:54     INFO - GECKO(1326) | Exiting due to channel error.
[task 2020-03-24T03:04:54.324Z] 03:04:54     INFO - GECKO(1326) | Exiting due to channel error.
[task 2020-03-24T03:04:54.325Z] 03:04:54     INFO - GECKO(1326) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=176.252) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=197.389) Exiting due to channel error.
[task 2020-03-24T03:04:54.326Z] 03:04:54     INFO - GECKO(1326) | Exiting due to channel error.
[task 2020-03-24T03:04:55.495Z] 03:04:55     INFO - GECKO(1326) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=183.429) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=195.627)
[task 2020-03-24T03:04:55.544Z] 03:04:55     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2020-03-24T03:04:55.544Z] 03:04:55     INFO - Buffered messages finished
[task 2020-03-24T03:04:55.545Z] 03:04:55    ERROR - TEST-UNEXPECTED-FAIL | layout/style/test/test_css_cross_domain.html | application terminated with exit code -6
[task 2020-03-24T03:04:55.545Z] 03:04:55     INFO - runtests.py | Application ran for: 0:03:35.390372
[task 2020-03-24T03:04:55.546Z] 03:04:55     INFO - zombiecheck | Reading PID log: /tmp/tmpLoHhVHpidlog
[task 2020-03-24T03:04:55.546Z] 03:04:55     INFO - ==> process 1326 launched child process 1341
[task 2020-03-24T03:04:55.547Z] 03:04:55     INFO - ==> process 1326 launched child process 1383
[task 2020-03-24T03:04:55.547Z] 03:04:55     INFO - ==> process 1326 launched child process 1440
[task 2020-03-24T03:04:55.548Z] 03:04:55     INFO - ==> process 1326 launched child process 1495
[task 2020-03-24T03:04:55.548Z] 03:04:55     INFO - ==> process 1326 launched child process 1519
[task 2020-03-24T03:04:55.549Z] 03:04:55     INFO - zombiecheck | Checking for orphan process with PID: 1440
[task 2020-03-24T03:04:55.549Z] 03:04:55     INFO - zombiecheck | Checking for orphan process with PID: 1519
[task 2020-03-24T03:04:55.550Z] 03:04:55     INFO - zombiecheck | Checking for orphan process with PID: 1495
[task 2020-03-24T03:04:55.551Z] 03:04:55     INFO - zombiecheck | Checking for orphan process with PID: 1341
[task 2020-03-24T03:04:55.551Z] 03:04:55     INFO - zombiecheck | Checking for orphan process with PID: 1383
[task 2020-03-24T03:04:55.552Z] 03:04:55     INFO - runtests.py | Running with scheme: https
[task 2020-03-24T03:04:55.553Z] 03:04:55     INFO - runtests.py | Running with e10s: True
[task 2020-03-24T03:04:55.553Z] 03:04:55     INFO - runtests.py | Running with fission: False
[task 2020-03-24T03:04:55.553Z] 03:04:55     INFO - runtests.py | Running with serviceworker_e10s: True
[task 2020-03-24T03:04:55.553Z] 03:04:55     INFO - runtests.py | Running with socketprocess_e10s: False
[task 2020-03-24T03:04:55.555Z] 03:04:55     INFO - runtests.py | Running tests: start.
[task 2020-03-24T03:04:55.555Z] 03:04:55     INFO - 
[task 2020-03-24T03:04:55.571Z] 03:04:55     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox -marionette -foreground -profile /tmp/tmpBg9uoE.mozrunner
[task 2020-03-24T03:04:55.571Z] 03:04:55     INFO - runtests.py | Application pid: 1578
[task 2020-03-24T03:04:55.571Z] 03:04:55     INFO - TEST-INFO | started process GECKO(1578)

---

## Comment 1 by valentin.gosu@gmail.com
*2020-03-24T15:24:09Z*

Michal, you've done a bunch of these recently. Do you want to take this one too?

---

## Comment 2 by michal.novotny@gmail.com
*2020-03-25T16:05:40Z*

The second callstack is not available and it's not clear to me what's happening just from a single callstack.

---

## Comment 3 by orangefactor@bots.tld
*2020-03-30T06:16:56Z*

1 failures in 4773 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1624515&startday=2020-03-23&endday=2020-03-29&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2020-04-20T06:55:01Z*

2 failures in 4528 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1624515&startday=2020-04-13&endday=2020-04-19&tree=all

---

## Comment 5 by michal.novotny@gmail.com
*2020-04-20T15:54:24Z*

So far, there are 4 reports in this bug and 3 of them are missing complete call stacks. The 4th is different and it is a race on mShutdown between CacheStorageService::Shutdown and CacheStorageService::RegisterEntry (https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=298304587&repo=mozilla-beta&lineNumber=2281). We should either grab the lock in CacheStorageService::RegisterEntry and CacheStorageService::UnregisterEntry or make mShutdown atomic. Honza, what do you prefer?

---

## Comment 6 by honzab.moz@firemni.cz
*2020-04-21T13:05:04Z*

It's a hot path, so better make mShutdown a relaxed atomic.  Thanks.

---

## Comment 7 by michal.novotny@gmail.com
*2020-04-21T15:00:43Z*

Created attachment 9142068
Bug 1624515 - Fix data race on CacheStorageService::mShutdown

---

## Comment 8 by pulsebot@bmo.tld
*2020-04-22T09:09:59Z*

Pushed by mnovotny@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/aff50ea724f9
Fix data race on CacheStorageService::mShutdown r=necko-reviewers,valentin

---

## Comment 9 by ccoroiu@mozilla.com
*2020-04-22T16:37:51Z*

https://hg.mozilla.org/mozilla-central/rev/aff50ea724f9

---
