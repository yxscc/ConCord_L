# Comments for MOZILLA-1818394

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-02-23T00:49:56Z*

**Filed by:** imoraru [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=406585034&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Eh0q2PhyRV2qF5vPzEKEOw/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2023-02-22T23:28:20.783Z] 23:28:20     INFO - TEST-START | /loading/early-hints/redirect-cross-origin-between-early-hints.h2.window.html
[task 2023-02-22T23:28:20.809Z] 23:28:20     INFO - Closing window d798340f-73a2-4713-843f-daecef6cc0d1
[task 2023-02-22T23:28:21.769Z] 23:28:21     INFO - PID 8651 | 1677108501767	Marionette	WARN	Ignoring event 'DOMContentLoaded' because document has an invalid readyState of 'complete'.
[task 2023-02-22T23:28:22.086Z] 23:28:22     INFO - PID 8651 | ==================
[task 2023-02-22T23:28:22.087Z] 23:28:22     INFO - PID 8651 | WARNING: ThreadSanitizer: data race (pid=8651)
[task 2023-02-22T23:28:22.088Z] 23:28:22     INFO - PID 8651 |   Write of size 4 at 0x7b640022c0b0 by thread T7:
[task 2023-02-22T23:28:22.089Z] 23:28:22     INFO - PID 8651 |     #0 mozilla::net::nsHttpTransaction::Restart() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1813:11 (libxul.so+0x4c2557c) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.090Z] 23:28:22     INFO - PID 8651 |     #1 mozilla::net::nsHttpTransaction::Close(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1541:24 (libxul.so+0x4c06983) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.090Z] 23:28:22     INFO - PID 8651 |     #2 mozilla::net::Http2Stream::CloseStream(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/Http2Stream.cpp:43:17 (libxul.so+0x4aa27b9) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.091Z] 23:28:22     INFO - PID 8651 |     #3 mozilla::net::Http2Session::CloseStream(mozilla::net::Http2StreamBase*, nsresult, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/Http2Session.cpp:1313:12 (libxul.so+0x4a886d9) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.092Z] 23:28:22     INFO - PID 8651 |     #4 mozilla::net::Http2Session::CleanupStream(mozilla::net::Http2StreamBase*, nsresult, mozilla::net::Http2Session::errorType) /builds/worker/checkouts/gecko/netwerk/protocol/http/Http2Session.cpp:1228:3 (libxul.so+0x4a8a63c) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.092Z] 23:28:22     INFO - PID 8651 |     #5 mozilla::net::Http2Session::CleanupStream(unsigned int, nsresult, mozilla::net::Http2Session::errorType) /builds/worker/checkouts/gecko/netwerk/protocol/http/Http2Session.cpp:1283:3 (libxul.so+0x4a8eb46) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.093Z] 23:28:22     INFO - PID 8651 |     #6 mozilla::net::Http2Session::WriteSegmentsAgain(mozilla::net::nsAHttpSegmentWriter*, unsigned int, unsigned int*, bool*) /builds/worker/checkouts/gecko/netwerk/protocol/http/Http2Session.cpp:3327:7 (libxul.so+0x4a9bfd6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.094Z] 23:28:22     INFO - PID 8651 |     #7 mozilla::net::nsHttpConnection::OnSocketReadable() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp:1806:26 (libxul.so+0x4bf2706) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.095Z] 23:28:22     INFO - PID 8651 |     #8 mozilla::net::nsHttpConnection::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp:2137:17 (libxul.so+0x4bf3de9) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.095Z] 23:28:22     INFO - PID 8651 |     #9 non-virtual thunk to mozilla::net::nsHttpConnection::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpConnection.cpp (libxul.so+0x4bf411c) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.096Z] 23:28:22     INFO - PID 8651 |     #10 mozilla::net::nsSocketInputStream::OnSocketReady(nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransport2.cpp:283:27 (libxul.so+0x44e2a2d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.097Z] 23:28:22     INFO - PID 8651 |     #11 mozilla::net::nsSocketTransport::OnSocketReady(PRFileDesc*, short) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransport2.cpp:2084:14 (libxul.so+0x44ec1dc) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.097Z] 23:28:22     INFO - PID 8651 |     #12 mozilla::net::nsSocketTransportService::DoPollIteration(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator>*) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x44f8827) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.098Z] 23:28:22     INFO - PID 8651 |     #13 mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:1195:7 (libxul.so+0x44f7a39) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.099Z] 23:28:22     INFO - PID 8651 |     #14 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x44f9109) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.099Z] 23:28:22     INFO - PID 8651 |     #15 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1219:16 (libxul.so+0x42c1898) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.100Z] 23:28:22     INFO - PID 8651 |     #16 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x42c8146) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.101Z] 23:28:22     INFO - PID 8651 |     #17 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x4fe7f9e) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.101Z] 23:28:22     INFO - PID 8651 |     #18 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4efda87) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.102Z] 23:28:22     INFO - PID 8651 |     #19 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.102Z] 23:28:22     INFO - PID 8651 |     #20 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.103Z] 23:28:22     INFO - PID 8651 |     #21 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:384:10 (libxul.so+0x42bca52) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.103Z] 23:28:22     INFO - PID 8651 |     #22 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)
[task 2023-02-22T23:28:22.104Z] 23:28:22     INFO - PID 8651 |   Previous read of size 4 at 0x7b640022c0b0 by main thread:
[task 2023-02-22T23:28:22.104Z] 23:28:22     INFO - PID 8651 |     #0 HasStickyConnection /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:989:10 (libxul.so+0x4c22929) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.105Z] 23:28:22     INFO - PID 8651 |     #1 non-virtual thunk to mozilla::net::nsHttpTransaction::HasStickyConnection() const /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp (libxul.so+0x4c22929)
[task 2023-02-22T23:28:22.105Z] 23:28:22     INFO - PID 8651 |     #2 mozilla::net::nsHttpChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7443:23 (libxul.so+0x4bd8471) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.106Z] 23:28:22     INFO - PID 8651 |     #3 non-virtual thunk to mozilla::net::nsHttpChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x4bdc2eb) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.107Z] 23:28:22     INFO - PID 8651 |     #4 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:695:15 (libxul.so+0x44a249b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.107Z] 23:28:22     INFO - PID 8651 |     #5 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:415:21 (libxul.so+0x44a1412) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.108Z] 23:28:22     INFO - PID 8651 |     #6 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x44a27a9) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.108Z] 23:28:22     INFO - PID 8651 |     #7 operator() /builds/worker/checkouts/gecko/xpcom/io/nsPipe3.cpp:73:47 (libxul.so+0x426d961) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.109Z] 23:28:22     INFO - PID 8651 |     #8 already_AddRefed<mozilla::CancelableRunnable> NS_NewCancelableRunnableFunction<CallbackHolder::CallbackHolder(nsIAsyncInputStream*, nsIInputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()>(char const*, CallbackHolder::CallbackHolder(nsIAsyncInputStream*, nsIInputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()&&)::FuncCancelableRunnable::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:665:9 (libxul.so+0x426d961)
[task 2023-02-22T23:28:22.110Z] 23:28:22     INFO - PID 8651 |     #9 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:541:16 (libxul.so+0x42a766f) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.110Z] 23:28:22     INFO - PID 8651 |     #10 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:855:26 (libxul.so+0x42a04d0) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.111Z] 23:28:22     INFO - PID 8651 |     #11 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:686:15 (libxul.so+0x429ea46) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.111Z] 23:28:22     INFO - PID 8651 |     #12 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:464:36 (libxul.so+0x429ee20) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.112Z] 23:28:22     INFO - PID 8651 |     #13 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:188:37 (libxul.so+0x42aa277) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.112Z] 23:28:22     INFO - PID 8651 |     #14 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_2>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x42aa277)
[task 2023-02-22T23:28:22.113Z] 23:28:22     INFO - PID 8651 |     #15 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1225:16 (libxul.so+0x42c1595) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.113Z] 23:28:22     INFO - PID 8651 |     #16 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x42c8146) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.114Z] 23:28:22     INFO - PID 8651 |     #17 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x4fe737b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.114Z] 23:28:22     INFO - PID 8651 |     #18 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4efda87) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.115Z] 23:28:22     INFO - PID 8651 |     #19 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.115Z] 23:28:22     INFO - PID 8651 |     #20 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.116Z] 23:28:22     INFO - PID 8651 |     #21 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x93d34e6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.116Z] 23:28:22     INFO - PID 8651 |     #22 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0xbdd4b43) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.117Z] 23:28:22     INFO - PID 8651 |     #23 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5650:22 (libxul.so+0xbf36ee6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.117Z] 23:28:22     INFO - PID 8651 |     #24 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5843:8 (libxul.so+0xbf37a5b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.118Z] 23:28:22     INFO - PID 8651 |     #25 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xbf3810a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.118Z] 23:28:22     INFO - PID 8651 |     #26 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbf44f32) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.119Z] 23:28:22     INFO - PID 8651 |     #27 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134bd9) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.119Z] 23:28:22     INFO - PID 8651 |     #28 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134bd9)
[task 2023-02-22T23:28:22.120Z] 23:28:22     INFO - PID 8651 |   Location is heap block of size 1080 at 0x7b640022bf00 allocated by main thread:
[task 2023-02-22T23:28:22.120Z] 23:28:22     INFO - PID 8651 |     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:667:5 (firefox-bin+0xb2601) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.121Z] 23:28:22     INFO - PID 8651 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x136b9b) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.121Z] 23:28:22     INFO - PID 8651 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x4bb1c5f) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.122Z] 23:28:22     INFO - PID 8651 |     #3 mozilla::net::nsHttpChannel::SetupTransaction() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:1329:20 (libxul.so+0x4bb1c5f)
[task 2023-02-22T23:28:22.122Z] 23:28:22     INFO - PID 8651 |     #4 mozilla::net::nsHttpChannel::DoConnectActual(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:928:17 (libxul.so+0x4bb0ae5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.123Z] 23:28:22     INFO - PID 8651 |     #5 mozilla::net::nsHttpChannel::DoConnect(mozilla::net::HttpTransactionShell*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:920:10 (libxul.so+0x4bb098e) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.124Z] 23:28:22     INFO - PID 8651 |     #6 mozilla::net::nsHttpChannel::ContinueConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:884:10 (libxul.so+0x4baedda) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.124Z] 23:28:22     INFO - PID 8651 |     #7 mozilla::net::nsHttpChannel::TriggerNetwork() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9494:10 (libxul.so+0x4bb000d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.125Z] 23:28:22     INFO - PID 8651 |     #8 mozilla::net::nsHttpChannel::OnCacheEntryAvailableInternal(nsICacheEntry*, bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4129:10 (libxul.so+0x4bc80e0) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.125Z] 23:28:22     INFO - PID 8651 |     #9 mozilla::net::nsHttpChannel::OnCacheEntryAvailable(nsICacheEntry*, bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4059:8 (libxul.so+0x4bc7d74) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.126Z] 23:28:22     INFO - PID 8651 |     #10 non-virtual thunk to mozilla::net::nsHttpChannel::OnCacheEntryAvailable(nsICacheEntry*, bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x4bc81c7) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.127Z] 23:28:22     INFO - PID 8651 |     #11 mozilla::net::CacheEntry::InvokeAvailableCallback(mozilla::net::CacheEntry::Callback const&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:897:29 (libxul.so+0x4988e7c) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.127Z] 23:28:22     INFO - PID 8651 |     #12 mozilla::net::CacheEntry::InvokeCallback(mozilla::net::CacheEntry::Callback&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:811:5 (libxul.so+0x498d8dd) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.128Z] 23:28:22     INFO - PID 8651 |     #13 mozilla::net::CacheEntry::InvokeCallbacks(bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:674:30 (libxul.so+0x498d18e) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.128Z] 23:28:22     INFO - PID 8651 |     #14 mozilla::net::CacheEntry::InvokeCallbacks() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:616:7 (libxul.so+0x4989d6d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.129Z] 23:28:22     INFO - PID 8651 |     #15 Open /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:343:3 (libxul.so+0x498848b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.129Z] 23:28:22     INFO - PID 8651 |     #16 mozilla::net::CacheEntry::AsyncOpen(nsICacheEntryOpenCallback*, unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:318:8 (libxul.so+0x498848b)
[task 2023-02-22T23:28:22.130Z] 23:28:22     INFO - PID 8651 |     #17 mozilla::net::CacheStorage::AsyncOpenURI(nsIURI*, nsTSubstring<char> const&, unsigned int, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorage.cpp:67:19 (libxul.so+0x4985733) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.131Z] 23:28:22     INFO - PID 8651 |     #18 mozilla::net::nsHttpChannel::OpenCacheEntryInternal(bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3605:24 (libxul.so+0x4bc40de) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.132Z] 23:28:22     INFO - PID 8651 |     #19 mozilla::net::nsHttpChannel::OpenCacheEntry(bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3472:10 (libxul.so+0x4baea44) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.133Z] 23:28:22     INFO - PID 8651 |     #20 mozilla::net::nsHttpChannel::ConnectOnTailUnblock() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:780:8 (libxul.so+0x4bae369) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.134Z] 23:28:22     INFO - PID 8651 |     #21 mozilla::net::nsHttpChannel::Connect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:768:10 (libxul.so+0x4bad6c2) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.134Z] 23:28:22     INFO - PID 8651 |     #22 operator()<mozilla::net::nsHttpChannel> /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:730:60 (libxul.so+0x4c33f7d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.135Z] 23:28:22     INFO - PID 8651 |     #23 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool)::$_10>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x4c33f7d)
[task 2023-02-22T23:28:22.136Z] 23:28:22     INFO - PID 8651 |     #24 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x4baa4d5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.137Z] 23:28:22     INFO - PID 8651 |     #25 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9010:10 (libxul.so+0x4baa4d5)
[task 2023-02-22T23:28:22.138Z] 23:28:22     INFO - PID 8651 |     #26 mozilla::net::nsHttpChannel::ContinueOnBeforeConnect(bool, nsresult, bool) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:730:10 (libxul.so+0x4bacca2) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.139Z] 23:28:22     INFO - PID 8651 |     #27 mozilla::net::nsHttpChannel::MaybeUseHTTPSRRForUpgrade(bool, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x4babfb1) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.139Z] 23:28:22     INFO - PID 8651 |     #28 mozilla::net::nsHttpChannel::OnBeforeConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:565:10 (libxul.so+0x4bab417) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.140Z] 23:28:22     INFO - PID 8651 |     #29 operator()<mozilla::net::nsHttpChannel> /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:437:37 (libxul.so+0x4c3373d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.141Z] 23:28:22     INFO - PID 8651 |     #30 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::PrepareToConnect()::$_9>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x4c3373d)
[task 2023-02-22T23:28:22.142Z] 23:28:22     INFO - PID 8651 |     #31 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x4baa4d5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.143Z] 23:28:22     INFO - PID 8651 |     #32 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9010:10 (libxul.so+0x4baa4d5)
[task 2023-02-22T23:28:22.143Z] 23:28:22     INFO - PID 8651 |     #33 mozilla::net::nsHttpChannel::PrepareToConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:436:10 (libxul.so+0x4baa302) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.144Z] 23:28:22     INFO - PID 8651 |     #34 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6398:46 (libxul.so+0x4c376ed) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.145Z] 23:28:22     INFO - PID 8651 |     #35 std::_Function_handler<nsresult (mozilla::net::nsHttpChannel*), mozilla::net::nsHttpChannel::BeginConnect()::$_38>::_M_invoke(std::_Any_data const&, mozilla::net::nsHttpChannel*&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x4c376ed)
[task 2023-02-22T23:28:22.146Z] 23:28:22     INFO - PID 8651 |     #36 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x4baa4d5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.147Z] 23:28:22     INFO - PID 8651 |     #37 mozilla::net::nsHttpChannel::CallOrWaitForResume(std::function<nsresult (mozilla::net::nsHttpChannel*)> const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:9010:10 (libxul.so+0x4baa4d5)
[task 2023-02-22T23:28:22.147Z] 23:28:22     INFO - PID 8651 |     #38 mozilla::net::nsHttpChannel::BeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6397:8 (libxul.so+0x4bd0db6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.148Z] 23:28:22     INFO - PID 8651 |     #39 mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6718:10 (libxul.so+0x4bd4b98) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.149Z] 23:28:22     INFO - PID 8651 |     #40 non-virtual thunk to mozilla::net::nsHttpChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x4bd4d1b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.150Z] 23:28:22     INFO - PID 8651 |     #41 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:412:18 (libxul.so+0x4519197) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.151Z] 23:28:22     INFO - PID 8651 |     #42 Run /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:273:20 (libxul.so+0x4516bd5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.151Z] 23:28:22     INFO - PID 8651 |     #43 operator() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:255:14 (libxul.so+0x4516bd5)
[task 2023-02-22T23:28:22.152Z] 23:28:22     INFO - PID 8651 |     #44 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool)::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x4516bd5)
[task 2023-02-22T23:28:22.153Z] 23:28:22     INFO - PID 8651 |     #45 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x44ce1ff) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.154Z] 23:28:22     INFO - PID 8651 |     #46 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:606:10 (libxul.so+0x44ce1ff)
[task 2023-02-22T23:28:22.156Z] 23:28:22     INFO - PID 8651 |     #47 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:516:14 (libxul.so+0x44cdde1) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.157Z] 23:28:22     INFO - PID 8651 |     #48 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:492:19 (libxul.so+0x44cd988) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.158Z] 23:28:22     INFO - PID 8651 |     #49 mozilla::net::nsAsyncResolveRequest::ProcessLocally(mozilla::net::nsProtocolInfo&, nsIProxyInfo*, bool) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:264:33 (libxul.so+0x44d5e71) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.159Z] 23:28:22     INFO - PID 8651 |     #50 mozilla::net::nsProtocolProxyService::AsyncResolveInternal(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsICancelable**, bool, nsISerialEventTarget*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1582:15 (libxul.so+0x44d4fa3) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.160Z] 23:28:22     INFO - PID 8651 |     #51 mozilla::net::nsProtocolProxyService::AsyncResolve2(nsIChannel*, unsigned int, nsIProtocolProxyCallback*, nsISerialEventTarget*, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:1600:10 (libxul.so+0x44d5ee7) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.161Z] 23:28:22     INFO - PID 8651 |     #52 mozilla::net::nsHttpChannel::ResolveProxy() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:3016:16 (libxul.so+0x4bc0d8e) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.161Z] 23:28:22     INFO - PID 8651 |     #53 mozilla::net::nsHttpChannel::MaybeResolveProxyAndBeginConnect() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6058:25 (libxul.so+0x4bcf901) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.162Z] 23:28:22     INFO - PID 8651 |     #54 operator() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:6026:20 (libxul.so+0x4c375aa) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.166Z] 23:28:22     INFO - PID 8651 |     #55 std::_Function_handler<void (), mozilla::net::nsHttpChannel::AsyncOpenFinal(mozilla::TimeStamp)::$_37>::_M_invoke(std::_Any_data const&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:316:2 (libxul.so+0x4c375aa)
[task 2023-02-22T23:28:22.166Z] 23:28:22     INFO - PID 8651 |     #56 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x4e2d8ce) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.167Z] 23:28:22     INFO - PID 8651 |     #57 Exec /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:529:23 (libxul.so+0x4e2d8ce)
[task 2023-02-22T23:28:22.167Z] 23:28:22     INFO - PID 8651 |     #58 CompleteClassification /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:753:20 (libxul.so+0x4e2d8ce)
[task 2023-02-22T23:28:22.167Z] 23:28:22     INFO - PID 8651 |     #59 operator() /builds/worker/checkouts/gecko/netwerk/url-classifier/AsyncUrlChannelClassifier.cpp:910:38 (libxul.so+0x4e2d8ce)
[task 2023-02-22T23:28:22.168Z] 23:28:22     INFO - PID 8651 |     #60 mozilla::detail::RunnableFunction<mozilla::net::AsyncUrlChannelClassifier::CheckChannel(nsIChannel*, std::function<void ()>&&)::$_0::operator()() const::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x4e2d8ce)
[task 2023-02-22T23:28:22.168Z] 23:28:22     INFO - PID 8651 |     #61 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:541:16 (libxul.so+0x42a766f) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.169Z] 23:28:22     INFO - PID 8651 |     #62 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:855:26 (libxul.so+0x42a04d0) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.169Z] 23:28:22     INFO - PID 8651 |     #63 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:686:15 (libxul.so+0x429ea46) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.169Z] 23:28:22     INFO - PID 8651 |     #64 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:464:36 (libxul.so+0x429ee20) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.170Z] 23:28:22     INFO - PID 8651 |     #65 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:188:37 (libxul.so+0x42aa277) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.171Z] 23:28:22     INFO - PID 8651 |     #66 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_2>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x42aa277)
[task 2023-02-22T23:28:22.171Z] 23:28:22     INFO - PID 8651 |     #67 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1225:16 (libxul.so+0x42c1595) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.172Z] 23:28:22     INFO - PID 8651 |     #68 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x42c8146) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.174Z] 23:28:22     INFO - PID 8651 |     #69 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x4fe737b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.174Z] 23:28:22     INFO - PID 8651 |     #70 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4efda87) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.174Z] 23:28:22     INFO - PID 8651 |     #71 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.174Z] 23:28:22     INFO - PID 8651 |     #72 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4efda87)
[task 2023-02-22T23:28:22.175Z] 23:28:22     INFO - PID 8651 |     #73 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x93d34e6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.176Z] 23:28:22     INFO - PID 8651 |     #74 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0xbdd4b43) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.176Z] 23:28:22     INFO - PID 8651 |     #75 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5650:22 (libxul.so+0xbf36ee6) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.176Z] 23:28:22     INFO - PID 8651 |     #76 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5843:8 (libxul.so+0xbf37a5b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.178Z] 23:28:22     INFO - PID 8651 |     #77 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xbf3810a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.178Z] 23:28:22     INFO - PID 8651 |     #78 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbf44f32) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.179Z] 23:28:22     INFO - PID 8651 |     #79 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134bd9) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.179Z] 23:28:22     INFO - PID 8651 |     #80 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134bd9)
[task 2023-02-22T23:28:22.180Z] 23:28:22     INFO - PID 8651 |   Thread T7 'Socket Thread' (tid=8666, running) created by main thread at:
[task 2023-02-22T23:28:22.180Z] 23:28:22     INFO - PID 8651 |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox-bin+0xb3d6d) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.181Z] 23:28:22     INFO - PID 8651 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4948f) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)
[task 2023-02-22T23:28:22.182Z] 23:28:22     INFO - PID 8651 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3e2a5) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)
[task 2023-02-22T23:28:22.182Z] 23:28:22     INFO - PID 8651 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:619:18 (libxul.so+0x42be637) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.183Z] 23:28:22     INFO - PID 8651 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:548:12 (libxul.so+0x42c706f) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.184Z] 23:28:22     INFO - PID 8651 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:173:57 (libxul.so+0x42cff85) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.184Z] 23:28:22     INFO - PID 8651 |     #6 NS_NewNamedThread<14UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0x44f62ac) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.185Z] 23:28:22     INFO - PID 8651 |     #7 mozilla::net::nsSocketTransportService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:790:19 (libxul.so+0x44f62ac)
[task 2023-02-22T23:28:22.186Z] 23:28:22     INFO - PID 8651 |     #8 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12603:7 (libxul.so+0x4277fa5) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.187Z] 23:28:22     INFO - PID 8651 |     #9 mozilla::xpcom::StaticModule::CreateInstance(nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12934:10 (libxul.so+0x427f8f7) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.188Z] 23:28:22     INFO - PID 8651 |     #10 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:184:46 (libxul.so+0x428ac8a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.189Z] 23:28:22     INFO - PID 8651 |     #11 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::detail::BaseMonitorAutoLock<mozilla::Monitor>>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:971:17 (libxul.so+0x428ac8a)
[task 2023-02-22T23:28:22.190Z] 23:28:22     INFO - PID 8651 |     #12 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1160:10 (libxul.so+0x428b943) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.190Z] 23:28:22     INFO - PID 8651 |     #13 CallGetService /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0x428e8fd) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.191Z] 23:28:22     INFO - PID 8651 |     #14 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:250:21 (libxul.so+0x428e8fd)
[task 2023-02-22T23:28:22.192Z] 23:28:22     INFO - PID 8651 |     #15 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /builds/worker/checkouts/gecko/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0x41b50e7) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.193Z] 23:28:22     INFO - PID 8651 |     #16 operator= /builds/worker/workspace/obj-build/dist/include/nsCOMPtr.h:774:5 (libxul.so+0x449499c) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.194Z] 23:28:22     INFO - PID 8651 |     #17 InitializeSocketTransportService /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:431:29 (libxul.so+0x449499c)
[task 2023-02-22T23:28:22.195Z] 23:28:22     INFO - PID 8651 |     #18 mozilla::net::nsIOService::SetOfflineInternal(bool, bool) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1299:7 (libxul.so+0x449499c)
[task 2023-02-22T23:28:22.195Z] 23:28:22     INFO - PID 8651 |     #19 SetOffline /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1238:48 (libxul.so+0x448e92e) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.197Z] 23:28:22     INFO - PID 8651 |     #20 mozilla::net::nsIOService::Init() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:310:3 (libxul.so+0x448e92e)
[task 2023-02-22T23:28:22.197Z] 23:28:22     INFO - PID 8651 |     #21 mozilla::net::nsIOService::GetInstance() /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:488:9 (libxul.so+0x4490631) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.197Z] 23:28:22     INFO - PID 8651 |     #22 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsID const&, void**) /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12075:48 (libxul.so+0x4279e01) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.198Z] 23:28:22     INFO - PID 8651 |     #23 mozilla::xpcom::StaticModule::CreateInstance(nsID const&, void**) const /builds/worker/workspace/obj-build/xpcom/components/StaticComponents.cpp:12934:10 (libxul.so+0x427f8f7) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.199Z] 23:28:22     INFO - PID 8651 |     #24 CreateInstance /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:184:46 (libxul.so+0x428ac8a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.199Z] 23:28:22     INFO - PID 8651 |     #25 nsComponentManagerImpl::GetServiceLocked(mozilla::Maybe<mozilla::detail::BaseMonitorAutoLock<mozilla::Monitor>>&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:971:17 (libxul.so+0x428ac8a)
[task 2023-02-22T23:28:22.200Z] 23:28:22     INFO - PID 8651 |     #26 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:1160:10 (libxul.so+0x428b943) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.201Z] 23:28:22     INFO - PID 8651 |     #27 CallGetService(char const*, nsID const&, void**) /builds/worker/checkouts/gecko/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0x428e25d) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.201Z] 23:28:22     INFO - PID 8651 |     #28 CallGetService<nsIIOService> /builds/worker/workspace/obj-build/dist/include/nsServiceManagerUtils.h:52:10 (libxul.so+0x532e10a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.202Z] 23:28:22     INFO - PID 8651 |     #29 nsScriptSecurityManager::Init() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1551:17 (libxul.so+0x532e10a)
[task 2023-02-22T23:28:22.203Z] 23:28:22     INFO - PID 8651 |     #30 nsScriptSecurityManager::InitStatics() /builds/worker/checkouts/gecko/caps/nsScriptSecurityManager.cpp:1611:28 (libxul.so+0x532e6a0) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.203Z] 23:28:22     INFO - PID 8651 |     #31 nsXPConnect::InitStatics() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:161:3 (libxul.so+0x51c0342) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.204Z] 23:28:22     INFO - PID 8651 |     #32 xpcModuleCtor() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x518b352) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.205Z] 23:28:22     INFO - PID 8651 |     #33 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:100:7 (libxul.so+0x9d17a9b) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.205Z] 23:28:22     INFO - PID 8651 |     #34 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:371:5 (libxul.so+0x4288039) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.206Z] 23:28:22     INFO - PID 8651 |     #35 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:421:51 (libxul.so+0x43040a1) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.207Z] 23:28:22     INFO - PID 8651 |     #36 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1944:8 (libxul.so+0xbf2bc83) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.207Z] 23:28:22     INFO - PID 8651 |     #37 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5839:22 (libxul.so+0xbf37a45) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.208Z] 23:28:22     INFO - PID 8651 |     #38 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xbf3810a) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.209Z] 23:28:22     INFO - PID 8651 |     #39 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbf44f32) (BuildId: 29fbf1c4149528a0650ebd8b40e2084ff9877b8b)
[task 2023-02-22T23:28:22.210Z] 23:28:22     INFO - PID 8651 |     #40 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134bd9) (BuildId: fd3dd0dc0d6c72f05bdbf4a8f0f5d5dc88592daa)
[task 2023-02-22T23:28:22.210Z] 23:28:22     INFO - PID 8651 |     #41 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134bd9)
[task 2023-02-22T23:28:22.211Z] 23:28:22     INFO - PID 8651 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpTransaction.cpp:1813:11 in mozilla::net::nsHttpTransaction::Restart()
[task 2023-02-22T23:28:22.212Z] 23:28:22     INFO - PID 8651 | ==================
[task 2023-02-22T23:28:22.212Z] 23:28:22     INFO - PID 8651 | Exiting due to channel error.
[task 2023-02-22T23:28:22.213Z] 23:28:22     INFO - PID 8651 | Exiting due to channel error.
[task 2023-02-22T23:28:22.214Z] 23:28:22     INFO - PID 8651 | Exiting due to channel error.
[task 2023-02-22T23:28:22.214Z] 23:28:22     INFO - PID 8651 | Exiting due to channel error.
[task 2023-02-22T23:28:22.215Z] 23:28:22     INFO - IOError on command, setting status to CRASH
[task 2023-02-22T23:28:22.216Z] 23:28:22  WARNING - wptserve (1109ed24) Closing Connection - 
[task 2023-02-22T23:28:22.216Z] 23:28:22  WARNING - [Errno 104] Connection reset by peer
[task 2023-02-22T23:28:22.216Z] 23:28:22     INFO - PID 8651 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=61.9547) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=63.9317) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=65.4922) Exiting due to channel error.
[task 2023-02-22T23:28:22.217Z] 23:28:22     INFO - PID 8651 | Exiting due to channel error.
[task 2023-02-22T23:28:22.218Z] 23:28:22     INFO - TEST-UNEXPECTED-CRASH | /loading/early-hints/redirect-cross-origin-between-early-hints.h2.window.html | expected OK
[task 2023-02-22T23:28:22.218Z] 23:28:22     INFO - TEST-INFO took 1378ms
[task 2023-02-22T23:28:23.204Z] 23:28:23     INFO - Browser exited with return code -6
[task 2023-02-22T23:28:23.207Z] 23:28:23     INFO - Closing logging queue
[task 2023-02-22T23:28:23.208Z] 23:28:23     INFO - queue closed
```

---

## Comment 1 by valentin.gosu@gmail.com
*2023-02-27T11:21:52Z*

This seems to be a race on nsHttpTransaction::mCaps - accessible when calling `mTransaction->HasStickyConnection()` or `mTransaction->Http2Disabled()` from nsHttpChannel.
We should either make mCaps atomic or make it hold mMutex while called - It might be a good time to audit some of the threadsafety of nsHttpTransaction while we're here.

I assume HttpTransactionParent has the same thread-safety issue when calling HasStickyConnection, etc.

---

## Comment 2 by smayya@mozilla.com
*2023-05-05T15:49:04Z*

Created attachment 9331852
Bug 1818394 - make nsHttpTransaction::mCaps and HttpTransactionParent::mCaps atomic. r=#necko

---

## Comment 3 by smayya@mozilla.com
*2023-05-05T17:06:18Z*

(In reply to Valentin Gosu [:valentin] (he/him) from comment #1)
> This seems to be a race on nsHttpTransaction::mCaps - accessible when calling `mTransaction->HasStickyConnection()` or `mTransaction->Http2Disabled()` from nsHttpChannel.
> We should either make mCaps atomic or make it hold mMutex while called - It might be a good time to audit some of the threadsafety of nsHttpTransaction while we're here.
> 
> I assume HttpTransactionParent has the same thread-safety issue when calling HasStickyConnection, etc.

Regarding HttpTransactionParent I checked to see if may have similar issue. `mCaps` is called from these [highlighted](https://searchfox.org/mozilla-central/source/netwerk/protocol/http/HttpTransactionParent.cpp#108,281,391,395,648) places in the file. 
AFAIU, all of them except for HttpTransactionParent::DoOnStopRequest could be called from a non-main thread. 
Hence, I am going ahead with making it atomic.

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2023-05-15T15:44:02Z*

make nsHttpTransaction::mCaps and HttpTransactionParent::mCaps atomic. r=necko-reviewers,jesup
https://hg.mozilla.org/integration/autoland/rev/093d7926b53d832b72a76194cb3e60398a7823fa
https://hg.mozilla.org/mozilla-central/rev/093d7926b53d

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2023-05-16T12:01:10Z*

The patch landed in nightly and beta is affected.
:smayya, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox114` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 6 by smayya@mozilla.com
*2023-05-17T14:19:07Z*

Comment on attachment 9331852
Bug 1818394 - make nsHttpTransaction::mCaps and HttpTransactionParent::mCaps atomic. r=#necko

### Beta/Release Uplift Approval Request
* **User impact if declined**: Undefined behaviors and corrupted data due to race condition. Firefox might crash.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: This fix has not introduced any functional change. It has made a member variable atomic to avoid data races.
* **String changes made/needed**: 
* **Is Android affected?**: Yes

---

## Comment 7 by pascalc@gmail.com
*2023-05-17T16:33:19Z*

Comment on attachment 9331852
Bug 1818394 - make nsHttpTransaction::mCaps and HttpTransactionParent::mCaps atomic. r=#necko

Approved for 114 beta 6, thanks.

---

## Comment 8 by pascalc@gmail.com
*2023-05-17T16:46:37Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/b87c6739cf73

---

## Comment 9 by ryanvm@gmail.com
*2023-05-17T20:20:15Z*

Comment on attachment 9331852
Bug 1818394 - make nsHttpTransaction::mCaps and HttpTransactionParent::mCaps atomic. r=#necko

Approved for 102.12esr.

---

## Comment 10 by ryanvm@gmail.com
*2023-05-17T20:25:23Z*

https://hg.mozilla.org/releases/mozilla-esr102/rev/2e045f222cec

---

## Comment 11 by smayya@mozilla.com
*2023-07-10T09:04:41Z*

*** Bug 1821562 has been marked as a duplicate of this bug. ***

---
