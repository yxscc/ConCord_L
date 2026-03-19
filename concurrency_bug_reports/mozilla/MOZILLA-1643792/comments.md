# Comments for MOZILLA-1643792

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-06-05T19:25:42Z*

**Filed by:** btara [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=305250647&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Z6h3gWMgSM6tOxVb_qMqZQ/runs/0/artifacts/public/logs/live_backing.log

---

```
[task 2020-06-05T18:38:42.605Z] 18:38:42     INFO - TEST-START | toolkit/components/url-classifier/tests/mochitest/test_bug1254766.html
[task 2020-06-05T18:38:44.097Z] 18:38:44     INFO - GECKO(4210) | ==================
[task 2020-06-05T18:38:44.098Z] 18:38:44     INFO - GECKO(4210) | WARNING: ThreadSanitizer: data race (pid=4210)
[task 2020-06-05T18:38:44.098Z] 18:38:44     INFO - GECKO(4210) |   Read of size 8 at 0x7b60004a6c88 by main thread:
[task 2020-06-05T18:38:44.098Z] 18:38:44     INFO - GECKO(4210) |     #0 get /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:1112:68 (libxul.so+0x11e5a96)
[task 2020-06-05T18:38:44.098Z] 18:38:44     INFO - GECKO(4210) |     #1 operator nsISupports * /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:1120:42 (libxul.so+0x11e5a96)
[task 2020-06-05T18:38:44.099Z] 18:38:44     INFO - GECKO(4210) |     #2 SecurityInfo /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1008:57 (libxul.so+0x11e5a96)
[task 2020-06-05T18:38:44.099Z] 18:38:44     INFO - GECKO(4210) |     #3 non-virtual thunk to mozilla::net::nsHttpTransaction::SecurityInfo() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp (libxul.so+0x11e5a96)
[task 2020-06-05T18:38:44.100Z] 18:38:44     INFO - GECKO(4210) |     #4 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7540:37 (libxul.so+0x11944ac)
[task 2020-06-05T18:38:44.100Z] 18:38:44     INFO - GECKO(4210) |     #5 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1194db5)
[task 2020-06-05T18:38:44.101Z] 18:38:44     INFO - GECKO(4210) |     #6 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:518:21 (libxul.so+0xc6eaf4)
[task 2020-06-05T18:38:44.102Z] 18:38:44     INFO - GECKO(4210) |     #7 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:427:21 (libxul.so+0xc6e695)
[task 2020-06-05T18:38:44.102Z] 18:38:44     INFO - GECKO(4210) |     #8 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xc6f829)
[task 2020-06-05T18:38:44.102Z] 18:38:44     INFO - GECKO(4210) |     #9 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xaca93c)
[task 2020-06-05T18:38:44.102Z] 18:38:44     INFO - GECKO(4210) |     #10 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1236:14 (libxul.so+0xb100eb)
[task 2020-06-05T18:38:44.102Z] 18:38:44     INFO - GECKO(4210) |     #11 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:501:10 (libxul.so+0xb14eb2)
[task 2020-06-05T18:38:44.103Z] 18:38:44     INFO - GECKO(4210) |     #12 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x13de4a9)
[task 2020-06-05T18:38:44.103Z] 18:38:44     INFO - GECKO(4210) |     #13 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.103Z] 18:38:44     INFO - GECKO(4210) |     #14 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.104Z] 18:38:44     INFO - GECKO(4210) |     #15 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.105Z] 18:38:44     INFO - GECKO(4210) |     #16 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x483a5e3)
[task 2020-06-05T18:38:44.106Z] 18:38:44     INFO - GECKO(4210) |     #17 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x631a0b5)
[task 2020-06-05T18:38:44.107Z] 18:38:44     INFO - GECKO(4210) |     #18 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4664:22 (libxul.so+0x643601a)
[task 2020-06-05T18:38:44.108Z] 18:38:44     INFO - GECKO(4210) |     #19 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4811:8 (libxul.so+0x6436c03)
[task 2020-06-05T18:38:44.109Z] 18:38:44     INFO - GECKO(4210) |     #20 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4865:21 (libxul.so+0x6436f64)
[task 2020-06-05T18:38:44.109Z] 18:38:44     INFO - GECKO(4210) |     #21 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6441a42)
[task 2020-06-05T18:38:44.110Z] 18:38:44     INFO - GECKO(4210) |     #22 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xca433)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #23 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xca433)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |   Previous write of size 8 at 0x7b60004a6c88 by thread T6:
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #0 assign_assuming_AddRef /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.h:361:13 (libxul.so+0xa3132b)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #1 nsCOMPtr_base::begin_assignment() /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:116:3 (libxul.so+0xa3132b)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #2 StartAssignment /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:1141:44 (libxul.so+0x11e421c)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #3 operator nsISupports ** /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:1343:53 (libxul.so+0x11e421c)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #4 mozilla::net::nsHttpTransaction::ReadSegments(mozilla::net::nsAHttpSegmentReader*, unsigned int, unsigned int*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:769:34 (libxul.so+0x11e421c)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #5 mozilla::net::nsAHttpTransaction::ReadSegmentsAgain(mozilla::net::nsAHttpSegmentReader*, unsigned int, unsigned int*, bool*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsAHttpTransaction.h:99:12 (libxul.so+0x1077887)
[task 2020-06-05T18:38:44.114Z] 18:38:44     INFO - GECKO(4210) |     #6 mozilla::net::nsHttpConnection::OnSocketWritable() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp:1993:26 (libxul.so+0x11a7a1d)
[task 2020-06-05T18:38:44.117Z] 18:38:44     INFO - GECKO(4210) |     #7 OnOutputStreamReady /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp:2526:17 (libxul.so+0x11a8bab)
[task 2020-06-05T18:38:44.118Z] 18:38:44     INFO - GECKO(4210) |     #8 mozilla::net::nsHttpConnection::Activate(mozilla::net::nsAHttpTransaction*, unsigned int, int) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp:872:8 (libxul.so+0x11a8bab)
[task 2020-06-05T18:38:44.118Z] 18:38:44     INFO - GECKO(4210) |     #9 mozilla::net::nsHttpConnectionMgr::DispatchAbstractTransaction(mozilla::net::nsHttpConnectionMgr::nsConnectionEntry*, mozilla::net::nsAHttpTransaction*, unsigned int, mozilla::net::HttpConnectionBase*, int) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:1909:14 (libxul.so+0x11c6ed5)
[task 2020-06-05T18:38:44.118Z] 18:38:44     INFO - GECKO(4210) |     #10 mozilla::net::nsHttpConnectionMgr::DispatchTransaction(mozilla::net::nsHttpConnectionMgr::nsConnectionEntry*, mozilla::net::nsHttpTransaction*, mozilla::net::HttpConnectionBase*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:1835:8 (libxul.so+0x11c6279)
[task 2020-06-05T18:38:44.118Z] 18:38:44     INFO - GECKO(4210) |     #11 mozilla::net::nsHttpConnectionMgr::nsHalfOpenSocket::SetupConn(nsIAsyncOutputStream*, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:5020:35 (libxul.so+0x11d2b57)
[task 2020-06-05T18:38:44.118Z] 18:38:44     INFO - GECKO(4210) |     #12 mozilla::net::nsHttpConnectionMgr::nsHalfOpenSocket::OnOutputStreamReady(nsIAsyncOutputStream*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnectionMgr.cpp:4575:17 (libxul.so+0x11d1da5)
[task 2020-06-05T18:38:44.119Z] 18:38:44     INFO - GECKO(4210) |     #13 mozilla::net::nsSocketOutputStream::OnSocketReady(nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransport2.cpp:518:27 (libxul.so+0xca70a5)
[task 2020-06-05T18:38:44.119Z] 18:38:44     INFO - GECKO(4210) |     #14 mozilla::net::nsSocketTransport::OnSocketReady(PRFileDesc*, short) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransport2.cpp:2273:15 (libxul.so+0xcaf52e)
[task 2020-06-05T18:38:44.119Z] 18:38:44     INFO - GECKO(4210) |     #15 mozilla::net::nsSocketTransportService::DoPollIteration(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator>*) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0xcba30b)
[task 2020-06-05T18:38:44.120Z] 18:38:44     INFO - GECKO(4210) |     #16 mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:1094:7 (libxul.so+0xcb951c)
[task 2020-06-05T18:38:44.120Z] 18:38:44     INFO - GECKO(4210) |     #17 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0xcbac29)
[task 2020-06-05T18:38:44.121Z] 18:38:44     INFO - GECKO(4210) |     #18 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1236:14 (libxul.so+0xb100eb)
[task 2020-06-05T18:38:44.121Z] 18:38:44     INFO - GECKO(4210) |     #19 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:501:10 (libxul.so+0xb14eb2)
[task 2020-06-05T18:38:44.122Z] 18:38:44     INFO - GECKO(4210) |     #20 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x13defae)
[task 2020-06-05T18:38:44.122Z] 18:38:44     INFO - GECKO(4210) |     #21 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.123Z] 18:38:44     INFO - GECKO(4210) |     #22 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.123Z] 18:38:44     INFO - GECKO(4210) |     #23 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.123Z] 18:38:44     INFO - GECKO(4210) |     #24 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:445:10 (libxul.so+0xb0c315)
[task 2020-06-05T18:38:44.123Z] 18:38:44     INFO - GECKO(4210) |     #25 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
[task 2020-06-05T18:38:44.124Z] 18:38:44     INFO - GECKO(4210) |   Location is heap block of size 912 at 0x7b60004a6c00 allocated by main thread:
[task 2020-06-05T18:38:44.125Z] 18:38:44     INFO - GECKO(4210) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (firefox+0x56bf4)
[task 2020-06-05T18:38:44.125Z] 18:38:44     INFO - GECKO(4210) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xcb768)
[task 2020-06-05T18:38:44.126Z] 18:38:44     INFO - GECKO(4210) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x116fb6d)
[task 2020-06-05T18:38:44.126Z] 18:38:44     INFO - GECKO(4210) |     #3 mozilla::net::nsHttpChannel::SetupTransaction() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1364:20 (libxul.so+0x116fb6d)
[task 2020-06-05T18:38:44.126Z] 18:38:44     INFO - GECKO(4210) |     #4 mozilla::net::nsHttpChannel::DoConnectActual(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:943:17 (libxul.so+0x116ec02)
[task 2020-06-05T18:38:44.126Z] 18:38:44     INFO - GECKO(4210) |     #5 mozilla::net::nsHttpChannel::DoConnect(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:935:10 (libxul.so+0x116ea7e)
[task 2020-06-05T18:38:44.127Z] 18:38:44     INFO - GECKO(4210) |     #6 mozilla::net::nsHttpChannel::ContinueConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:899:10 (libxul.so+0x116cb83)
[task 2020-06-05T18:38:44.127Z] 18:38:44     INFO - GECKO(4210) |     #7 mozilla::net::nsHttpChannel::TriggerNetwork() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9919:10 (libxul.so+0x116e18e)
[task 2020-06-05T18:38:44.128Z] 18:38:44     INFO - GECKO(4210) |     #8 mozilla::net::nsHttpChannel::OnCacheEntryAvailableInternal(nsICacheEntry*, bool, nsIApplicationCache*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4728:10 (libxul.so+0x1185923)
[task 2020-06-05T18:38:44.129Z] 18:38:44     INFO - GECKO(4210) |     #9 mozilla::net::nsHttpChannel::OnCacheEntryAvailable(nsICacheEntry*, bool, nsIApplicationCache*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4641:8 (libxul.so+0x1185474)
[task 2020-06-05T18:38:44.129Z] 18:38:44     INFO - GECKO(4210) |     #10 non-virtual thunk to mozilla::net::nsHttpChannel::OnCacheEntryAvailable(nsICacheEntry*, bool, nsIApplicationCache*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1185a5b)
[task 2020-06-05T18:38:44.129Z] 18:38:44     INFO - GECKO(4210) |     #11 mozilla::net::CacheEntry::InvokeAvailableCallback(mozilla::net::CacheEntry::Callback const&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:888:29 (libxul.so+0xfa4e4b)
[task 2020-06-05T18:38:44.129Z] 18:38:44     INFO - GECKO(4210) |     #12 mozilla::net::CacheEntry::AvailableCallbackRunnable::Run() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:228:15 (libxul.so+0xffeb43)
[task 2020-06-05T18:38:44.130Z] 18:38:44     INFO - GECKO(4210) |     #13 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1236:14 (libxul.so+0xb100eb)
[task 2020-06-05T18:38:44.130Z] 18:38:44     INFO - GECKO(4210) |     #14 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:501:10 (libxul.so+0xb14eb2)
[task 2020-06-05T18:38:44.131Z] 18:38:44     INFO - GECKO(4210) |     #15 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x13de4a9)
[task 2020-06-05T18:38:44.132Z] 18:38:44     INFO - GECKO(4210) |     #16 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.132Z] 18:38:44     INFO - GECKO(4210) |     #17 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.132Z] 18:38:44     INFO - GECKO(4210) |     #18 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x136ab0c)
[task 2020-06-05T18:38:44.132Z] 18:38:44     INFO - GECKO(4210) |     #19 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x483a5e3)
[task 2020-06-05T18:38:44.133Z] 18:38:44     INFO - GECKO(4210) |     #20 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x631a0b5)
[task 2020-06-05T18:38:44.133Z] 18:38:44     INFO - GECKO(4210) |     #21 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4664:22 (libxul.so+0x643601a)
[task 2020-06-05T18:38:44.133Z] 18:38:44     INFO - GECKO(4210) |     #22 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4811:8 (libxul.so+0x6436c03)
[task 2020-06-05T18:38:44.134Z] 18:38:44     INFO - GECKO(4210) |     #23 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4865:21 (libxul.so+0x6436f64)
[task 2020-06-05T18:38:44.134Z] 18:38:44     INFO - GECKO(4210) |     #24 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6441a42)
[task 2020-06-05T18:38:44.135Z] 18:38:44     INFO - GECKO(4210) |     #25 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xca433)
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |     #26 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xca433)
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |   Thread T6 'Socket Thread' (tid=4222, running) created by main thread at:
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (firefox+0x584db)
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3bfb3)
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x308e2)
[task 2020-06-05T18:38:44.136Z] 18:38:44     INFO - GECKO(4210) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:657:8 (libxul.so+0xb0d83b)
[task 2020-06-05T18:38:44.138Z] 18:38:44     INFO - GECKO(4210) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:623:12 (libxul.so+0xb145aa)
[task 2020-06-05T18:38:44.138Z] 18:38:44     INFO - GECKO(4210) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:157:57 (libxul.so+0xb1ab78)
[task 2020-06-05T18:38:44.138Z] 18:38:44     INFO - GECKO(4210) |     #6 NS_NewNamedThread<14> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:82:10 (libxul.so+0xcb818a)
[task 2020-06-05T18:38:44.139Z] 18:38:44     INFO - GECKO(4210) |     #7 mozilla::net::nsSocketTransportService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:729:7 (libxul.so+0xcb818a)
[task 2020-06-05T18:38:44.139Z] 18:38:44     INFO - GECKO(4210) |     #8 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:10308:7 (libxul.so+0xad29ea)
[task 2020-06-05T18:38:44.139Z] 18:38:44     INFO - GECKO(4210) |     #9 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11492:10 (libxul.so+0xacf5f0)
[task 2020-06-05T18:38:44.140Z] 18:38:44     INFO - GECKO(4210) |     #10 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xae5e63)
[task 2020-06-05T18:38:44.140Z] 18:38:44     INFO - GECKO(4210) |     #11 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xae5e63)
[task 2020-06-05T18:38:44.141Z] 18:38:44     INFO - GECKO(4210) |     #12 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xae0ee3)
[task 2020-06-05T18:38:44.141Z] 18:38:44     INFO - GECKO(4210) |     #13 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xae935a)
[task 2020-06-05T18:38:44.141Z] 18:38:44     INFO - GECKO(4210) |     #14 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:253:21 (libxul.so+0xae935a)
[task 2020-06-05T18:38:44.141Z] 18:38:44     INFO - GECKO(4210) |     #15 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0xa31137)
[task 2020-06-05T18:38:44.143Z] 18:38:44     INFO - GECKO(4210) |     #16 operator= /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:762:5 (libxul.so+0xc5f5f9)
[task 2020-06-05T18:38:44.143Z] 18:38:44     INFO - GECKO(4210) |     #17 InitializeSocketTransportService /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:354:29 (libxul.so+0xc5f5f9)
[task 2020-06-05T18:38:44.144Z] 18:38:44     INFO - GECKO(4210) |     #18 mozilla::net::nsIOService::SetOffline(bool) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1217:7 (libxul.so+0xc5f5f9)
[task 2020-06-05T18:38:44.144Z] 18:38:44     INFO - GECKO(4210) |     #19 mozilla::net::nsIOService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:296:3 (libxul.so+0xc5ece6)
[task 2020-06-05T18:38:44.144Z] 18:38:44     INFO - GECKO(4210) |     #20 mozilla::net::nsIOService::GetInstance() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:411:9 (libxul.so+0xc60251)
[task 2020-06-05T18:38:44.144Z] 18:38:44     INFO - GECKO(4210) |     #21 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:8869:48 (libxul.so+0xad0a44)
[task 2020-06-05T18:38:44.145Z] 18:38:44     INFO - GECKO(4210) |     #22 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:11492:10 (libxul.so+0xacf5f0)
[task 2020-06-05T18:38:44.146Z] 18:38:44     INFO - GECKO(4210) |     #23 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0xae5e63)
[task 2020-06-05T18:38:44.146Z] 18:38:44     INFO - GECKO(4210) |     #24 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0xae5e63)
[task 2020-06-05T18:38:44.146Z] 18:38:44     INFO - GECKO(4210) |     #25 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0xae0ee3)
[task 2020-06-05T18:38:44.147Z] 18:38:44     INFO - GECKO(4210) |     #26 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0xae8e6d)
[task 2020-06-05T18:38:44.147Z] 18:38:44     INFO - GECKO(4210) |     #27 CallGetService<nsIIOService> /builds/worker/workspace/obj-build/dist/include/nsServiceManagerUtils.h:72:10 (libxul.so+0x1c35513)
[task 2020-06-05T18:38:44.148Z] 18:38:44     INFO - GECKO(4210) |     #28 nsScriptSecurityManager::Init() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1369:17 (libxul.so+0x1c35513)
[task 2020-06-05T18:38:44.148Z] 18:38:44     INFO - GECKO(4210) |     #29 nsScriptSecurityManager::InitStatics() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1430:28 (libxul.so+0x1c35dde)
[task 2020-06-05T18:38:44.148Z] 18:38:44     INFO - GECKO(4210) |     #30 nsXPConnect::InitStatics() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:153:3 (libxul.so+0x1965e30)
[task 2020-06-05T18:38:44.149Z] 18:38:44     INFO - GECKO(4210) |     #31 xpcModuleCtor() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x193bb0f)
[task 2020-06-05T18:38:44.149Z] 18:38:44     INFO - GECKO(4210) |     #32 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:108:7 (libxul.so+0x4fcdba7)
[task 2020-06-05T18:38:44.149Z] 18:38:44     INFO - GECKO(4210) |     #33 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:482:5 (libxul.so+0xae19c1)
[task 2020-06-05T18:38:44.151Z] 18:38:44     INFO - GECKO(4210) |     #34 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:447:51 (libxul.so+0xb445a6)
[task 2020-06-05T18:38:44.151Z] 18:38:44     INFO - GECKO(4210) |     #35 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1312:8 (libxul.so+0x642e09d)
[task 2020-06-05T18:38:44.151Z] 18:38:44     INFO - GECKO(4210) |     #36 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4807:22 (libxul.so+0x6436bf3)
[task 2020-06-05T18:38:44.152Z] 18:38:44     INFO - GECKO(4210) |     #37 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4865:21 (libxul.so+0x6436f64)
[task 2020-06-05T18:38:44.152Z] 18:38:44     INFO - GECKO(4210) |     #38 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6441a42)
[task 2020-06-05T18:38:44.152Z] 18:38:44     INFO - GECKO(4210) |     #39 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xca433)
[task 2020-06-05T18:38:44.152Z] 18:38:44     INFO - GECKO(4210) |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xca433)
[task 2020-06-05T18:38:44.153Z] 18:38:44     INFO - GECKO(4210) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:1112:68 in get
[task 2020-06-05T18:38:44.153Z] 18:38:44     INFO - GECKO(4210) | ==================
[task 2020-06-05T18:38:44.178Z] 18:38:44     INFO - GECKO(4210) | Exiting due to channel error.
[task 2020-06-05T18:38:44.178Z] 18:38:44     INFO - GECKO(4210) | Exiting due to channel error.
[task 2020-06-05T18:38:44.179Z] 18:38:44     INFO - GECKO(4210) | Exiting due to channel error.
[task 2020-06-05T18:38:44.179Z] 18:38:44     INFO - GECKO(4210) | Exiting due to channel error.
[task 2020-06-05T18:38:45.280Z] 18:38:45     INFO - GECKO(4210) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=19.4444) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=21.6094) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=32.0803) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=32.8811)
[task 2020-06-05T18:38:45.296Z] 18:38:45     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2020-06-05T18:38:45.296Z] 18:38:45     INFO - Buffered messages finished
[task 2020-06-05T18:38:45.296Z] 18:38:45    ERROR - TEST-UNEXPECTED-FAIL | toolkit/components/url-classifier/tests/mochitest/test_bug1254766.html | application terminated with exit code -6
[task 2020-06-05T18:38:45.296Z] 18:38:45     INFO - runtests.py | Application ran for: 0:00:44.368937
```

---

## Comment 1 by orangefactor@bots.tld
*2020-06-08T06:38:50Z*

2 failures in 4949 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-06-01&endday=2020-06-07&tree=all

---

## Comment 2 by orangefactor@bots.tld
*2020-06-22T06:07:22Z*

4 failures in 4035 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* try: 1

Platform breakdown:
* linux1804-64-tsan: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-06-15&endday=2020-06-21&tree=all

---

## Comment 3 by orangefactor@bots.tld
*2020-06-29T06:40:22Z*

3 failures in 5252 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-06-22&endday=2020-06-28&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2020-07-13T06:09:40Z*

1 failures in 5265 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-07-06&endday=2020-07-12&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2020-07-20T06:02:01Z*

2 failures in 4014 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-07-13&endday=2020-07-19&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2020-08-03T06:09:10Z*

2 failures in 4289 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-07-27&endday=2020-08-02&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2020-08-10T06:13:20Z*

2 failures in 4618 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-08-03&endday=2020-08-09&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2020-08-17T06:21:35Z*

3 failures in 3601 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-08-10&endday=2020-08-16&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2020-08-31T06:19:04Z*

2 failures in 4046 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-08-24&endday=2020-08-30&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2020-09-07T06:13:47Z*

1 failures in 2984 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-08-31&endday=2020-09-06&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2020-09-14T06:17:11Z*

1 failures in 3410 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-09-07&endday=2020-09-13&tree=all

---

## Comment 12 by aryx.bugmail@gmx-topmail.de
*2020-09-18T08:04:03Z*

*** Bug 1665808 has been marked as a duplicate of this bug. ***

---

## Comment 13 by orangefactor@bots.tld
*2020-09-21T06:28:45Z*

1 failures in 3760 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-09-14&endday=2020-09-20&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2020-09-28T06:11:15Z*

3 failures in 4019 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* autoland: 1
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-09-21&endday=2020-09-27&tree=all

---

## Comment 15 by orangefactor@bots.tld
*2020-10-12T06:26:35Z*

2 failures in 4130 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-10-05&endday=2020-10-11&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2020-10-26T06:26:00Z*

2 failures in 4230 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-10-19&endday=2020-10-25&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2020-11-02T06:28:47Z*

3 failures in 4275 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3

Platform breakdown:
* linux1804-64-tsan: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-10-26&endday=2020-11-01&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2020-11-09T06:40:30Z*

1 failures in 4128 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1643792&startday=2020-11-02&endday=2020-11-08&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2020-11-16T06:32:05Z*

2 failures in 4040 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* try: 1

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1643792&startday=2020-11-09&endday=2020-11-15&tree=all

---

## Comment 20 by orangefactor@bots.tld
*2020-11-30T06:06:48Z*

1 failures in 1479 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1643792&startday=2020-11-23&endday=2020-11-29&tree=all

---

## Comment 21 by orangefactor@bots.tld
*2021-01-18T06:04:27Z*

1 failures in 3810 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1643792&startday=2021-01-11&endday=2021-01-17&tree=all

---

## Comment 22 by a.beingessner@gmail.com
*2021-02-03T18:18:04Z*

*** Bug 1647411 has been marked as a duplicate of this bug. ***

---
