# Comments for MOZILLA-1682544

## Comment 0 by abutkovits@mozilla.com
*2020-12-15T13:38:08Z*

Parsed log: https://treeherder.mozilla.org/logviewer?job_id=324541033&repo=mozilla-central&lineNumber=3852

Full log: https://firefoxci.taskcluster-artifacts.net/NyXxvx1FRhKpAoH8A5PWtw/0/public/logs/live_backing.log

```
[task 2020-12-15T10:08:19.711Z] 10:08:19     INFO - TEST-PASS | dom/serviceworkers/test/test_fetch_event.html | Fetch test on worker: network Content-Length should be of original gzipped file. 
[task 2020-12-15T10:08:19.952Z] 10:08:19     INFO - GECKO(3583) | error: address range table at offset 0x5bd0 has an invalid tuple (length = 0) at offset 0x5bf0
[task 2020-12-15T10:08:20.259Z] 10:08:20     INFO - GECKO(3583) | ==================
[task 2020-12-15T10:08:20.260Z] 10:08:20     INFO - GECKO(3583) | WARNING: ThreadSanitizer: data race (pid=3583)
[task 2020-12-15T10:08:20.261Z] 10:08:20     INFO - GECKO(3583) |   Write of size 1 at 0x7b4000254ebb by main thread (mutexes: write M575341):
[task 2020-12-15T10:08:20.261Z] 10:08:20     INFO - GECKO(3583) |     #0 mozilla::net::CacheEntry::OpenOutputStreamInternal(long, nsIOutputStream**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1310:12 (libxul.so+0x103b5c9)
[task 2020-12-15T10:08:20.262Z] 10:08:20     INFO - GECKO(3583) |     #1 mozilla::net::CacheEntry::OpenOutputStream(long, long, nsIOutputStream**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1225:10 (libxul.so+0x103b83c)
[task 2020-12-15T10:08:20.263Z] 10:08:20     INFO - GECKO(3583) |     #2 mozilla::net::CacheEntryHandle::OpenOutputStream(long, long, nsIOutputStream**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:482:20 (libxul.so+0x108b1db)
[task 2020-12-15T10:08:20.265Z] 10:08:20     INFO - GECKO(3583) |     #3 mozilla::net::nsHttpChannel::InstallCacheListener(long) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5535:20 (libxul.so+0x1221ae0)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::nsHttpChannel::ContinueProcessNormal(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2809:10 (libxul.so+0x1221410)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::nsHttpChannel::ProcessNormal() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2739:10 (libxul.so+0x121e472)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::nsHttpChannel::ContinueProcessResponse3(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x121da12)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #7 mozilla::net::nsHttpChannel::ContinueProcessResponse2(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2391:10 (libxul.so+0x121d374)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #8 mozilla::net::nsHttpChannel::ContinueProcessResponse1() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2364:10 (libxul.so+0x121cd5c)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #9 mozilla::net::nsHttpChannel::ProcessResponse() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2250:10 (libxul.so+0x121c8cd)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #10 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7458:31 (libxul.so+0x1237bf8)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #11 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1238298)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #12 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:481:21 (libxul.so+0xce5c63)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #13 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:390:21 (libxul.so+0xce57be)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #14 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xce69a9)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #15 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xb44d0c)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #16 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:459:16 (libxul.so+0xb748c2)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #17 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:739:26 (libxul.so+0xb72820)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #18 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:598:15 (libxul.so+0xb71486)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #19 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:382:36 (libxul.so+0xb71724)
[task 2020-12-15T10:08:20.266Z] 10:08:20     INFO - GECKO(3583) |     #20 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:37 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.267Z] 10:08:20     INFO - GECKO(3583) |     #21 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.270Z] 10:08:20     INFO - GECKO(3583) |     #22 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb888fa)
[task 2020-12-15T10:08:20.270Z] 10:08:20     INFO - GECKO(3583) |     #23 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8e622)
[task 2020-12-15T10:08:20.271Z] 10:08:20     INFO - GECKO(3583) |     #24 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x148923d)
[task 2020-12-15T10:08:20.271Z] 10:08:20     INFO - GECKO(3583) |     #25 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.271Z] 10:08:20     INFO - GECKO(3583) |     #26 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.272Z] 10:08:20     INFO - GECKO(3583) |     #27 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.272Z] 10:08:20     INFO - GECKO(3583) |     #28 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4acd156)
[task 2020-12-15T10:08:20.273Z] 10:08:20     INFO - GECKO(3583) |     #29 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x660f278)
[task 2020-12-15T10:08:20.273Z] 10:08:20     INFO - GECKO(3583) |     #30 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5109:22 (libxul.so+0x6726c25)
[task 2020-12-15T10:08:20.274Z] 10:08:20     INFO - GECKO(3583) |     #31 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5301:8 (libxul.so+0x67279f8)
[task 2020-12-15T10:08:20.275Z] 10:08:20     INFO - GECKO(3583) |     #32 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5360:21 (libxul.so+0x6727d84)
[task 2020-12-15T10:08:20.275Z] 10:08:20     INFO - GECKO(3583) |     #33 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6732192)
[task 2020-12-15T10:08:20.276Z] 10:08:20     INFO - GECKO(3583) |     #34 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.277Z] 10:08:20     INFO - GECKO(3583) |     #35 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.277Z] 10:08:20     INFO - GECKO(3583) |   Previous read of size 1 at 0x7b4000254ebb by thread T16 (mutexes: write M557208):
[task 2020-12-15T10:08:20.278Z] 10:08:20     INFO - GECKO(3583) |     #0 mozilla::net::CacheEntry::GetIsForcedValid(bool*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1103:7 (libxul.so+0x1039ca0)
[task 2020-12-15T10:08:20.280Z] 10:08:20     INFO - GECKO(3583) |     #1 mozilla::net::CacheEntryHandle::GetIsForcedValid(bool*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:474:20 (libxul.so+0x108b0ab)
[task 2020-12-15T10:08:20.280Z] 10:08:20     INFO - GECKO(3583) |     #2 mozilla::net::nsHttpChannel::OnCacheEntryCheck(nsICacheEntry*, nsIApplicationCache*, unsigned int*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4171:10 (libxul.so+0x1227633)
[task 2020-12-15T10:08:20.281Z] 10:08:20     INFO - GECKO(3583) |     #3 non-virtual thunk to mozilla::net::nsHttpChannel::OnCacheEntryCheck(nsICacheEntry*, nsIApplicationCache*, unsigned int*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1229918)
[task 2020-12-15T10:08:20.282Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::CacheEntry::InvokeCallback(mozilla::net::CacheEntry::Callback&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:740:46 (libxul.so+0x10381c0)
[task 2020-12-15T10:08:20.282Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::CacheEntry::InvokeCallbacks(bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:667:30 (libxul.so+0x1037973)
[task 2020-12-15T10:08:20.288Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::CacheEntry::InvokeCallbacks() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:609:7 (libxul.so+0x10349cd)
[task 2020-12-15T10:08:20.289Z] 10:08:20     INFO - GECKO(3583) |     #7 mozilla::net::CacheEntry::BackgroundOp(unsigned int, bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1850:5 (libxul.so+0x103530b)
[task 2020-12-15T10:08:20.289Z] 10:08:20     INFO - GECKO(3583) |     #8 mozilla::net::CacheEntry::Run() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1575:3 (libxul.so+0x103e844)
[task 2020-12-15T10:08:20.290Z] 10:08:20     INFO - GECKO(3583) |     #9 mozilla::net::CacheIOThread::LoopOneLevel(unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:537:22 (libxul.so+0x10781d3)
[task 2020-12-15T10:08:20.290Z] 10:08:20     INFO - GECKO(3583) |     #10 mozilla::net::CacheIOThread::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:475:9 (libxul.so+0x10779b5)
[task 2020-12-15T10:08:20.291Z] 10:08:20     INFO - GECKO(3583) |     #11 mozilla::net::CacheIOThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:416:11 (libxul.so+0x1077358)
[task 2020-12-15T10:08:20.291Z] 10:08:20     INFO - GECKO(3583) |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4524b)
[task 2020-12-15T10:08:20.292Z] 10:08:20     INFO - GECKO(3583) |   Location is heap block of size 256 at 0x7b4000254e00 allocated by main thread:
[task 2020-12-15T10:08:20.293Z] 10:08:20     INFO - GECKO(3583) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:652:5 (firefox+0x54e5c)
[task 2020-12-15T10:08:20.293Z] 10:08:20     INFO - GECKO(3583) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xc9afb)
[task 2020-12-15T10:08:20.293Z] 10:08:20     INFO - GECKO(3583) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x109b9fc)
[task 2020-12-15T10:08:20.294Z] 10:08:20     INFO - GECKO(3583) |     #3 mozilla::net::CacheStorageService::AddStorageEntry(nsTSubstring<char> const&, nsTSubstring<char> const&, nsTSubstring<char> const&, bool, bool, bool, bool, mozilla::net::CacheEntryHandle**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1610:15 (libxul.so+0x109b9fc)
[task 2020-12-15T10:08:20.294Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::CacheEntry::ReopenTruncated(bool, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:535:48 (libxul.so+0x10369f4)
[task 2020-12-15T10:08:20.295Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::CacheEntry::Recreate(bool, nsICacheEntry**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1478:37 (libxul.so+0x103e085)
[task 2020-12-15T10:08:20.295Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::CacheEntryHandle::Recreate(bool, nsICacheEntry**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:511:20 (libxul.so+0x108b5ec)
[task 2020-12-15T10:08:20.295Z] 10:08:20     INFO - GECKO(3583) |     #7 mozilla::net::nsHttpChannel::InitCacheEntry() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5260:24 (libxul.so+0x1220c4e)
[task 2020-12-15T10:08:20.296Z] 10:08:20     INFO - GECKO(3583) |     #8 mozilla::net::nsHttpChannel::ContinueProcessNormal(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2774:10 (libxul.so+0x1221237)
[task 2020-12-15T10:08:20.296Z] 10:08:20     INFO - GECKO(3583) |     #9 mozilla::net::nsHttpChannel::ProcessNormal() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2739:10 (libxul.so+0x121e472)
[task 2020-12-15T10:08:20.296Z] 10:08:20     INFO - GECKO(3583) |     #10 mozilla::net::nsHttpChannel::ContinueProcessResponse3(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x121da12)
[task 2020-12-15T10:08:20.297Z] 10:08:20     INFO - GECKO(3583) |     #11 mozilla::net::nsHttpChannel::ContinueProcessResponse2(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2391:10 (libxul.so+0x121d374)
[task 2020-12-15T10:08:20.297Z] 10:08:20     INFO - GECKO(3583) |     #12 mozilla::net::nsHttpChannel::ContinueProcessResponse1() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2364:10 (libxul.so+0x121cd5c)
[task 2020-12-15T10:08:20.298Z] 10:08:20     INFO - GECKO(3583) |     #13 mozilla::net::nsHttpChannel::ProcessResponse() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2250:10 (libxul.so+0x121c8cd)
[task 2020-12-15T10:08:20.299Z] 10:08:20     INFO - GECKO(3583) |     #14 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7458:31 (libxul.so+0x1237bf8)
[task 2020-12-15T10:08:20.299Z] 10:08:20     INFO - GECKO(3583) |     #15 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1238298)
[task 2020-12-15T10:08:20.300Z] 10:08:20     INFO - GECKO(3583) |     #16 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:481:21 (libxul.so+0xce5c63)
[task 2020-12-15T10:08:20.301Z] 10:08:20     INFO - GECKO(3583) |     #17 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:390:21 (libxul.so+0xce57be)
[task 2020-12-15T10:08:20.301Z] 10:08:20     INFO - GECKO(3583) |     #18 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xce69a9)
[task 2020-12-15T10:08:20.302Z] 10:08:20     INFO - GECKO(3583) |     #19 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xb44d0c)
[task 2020-12-15T10:08:20.303Z] 10:08:20     INFO - GECKO(3583) |     #20 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:459:16 (libxul.so+0xb748c2)
[task 2020-12-15T10:08:20.303Z] 10:08:20     INFO - GECKO(3583) |     #21 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:739:26 (libxul.so+0xb72820)
[task 2020-12-15T10:08:20.305Z] 10:08:20     INFO - GECKO(3583) |     #22 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:598:15 (libxul.so+0xb71486)
[task 2020-12-15T10:08:20.305Z] 10:08:20     INFO - GECKO(3583) |     #23 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:382:36 (libxul.so+0xb71724)
[task 2020-12-15T10:08:20.305Z] 10:08:20     INFO - GECKO(3583) |     #24 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:37 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.306Z] 10:08:20     INFO - GECKO(3583) |     #25 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.306Z] 10:08:20     INFO - GECKO(3583) |     #26 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb888fa)
[task 2020-12-15T10:08:20.311Z] 10:08:20     INFO - GECKO(3583) |     #27 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8e622)
[task 2020-12-15T10:08:20.312Z] 10:08:20     INFO - GECKO(3583) |     #28 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x148923d)
[task 2020-12-15T10:08:20.312Z] 10:08:20     INFO - GECKO(3583) |     #29 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.313Z] 10:08:20     INFO - GECKO(3583) |     #30 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.313Z] 10:08:20     INFO - GECKO(3583) |     #31 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.313Z] 10:08:20     INFO - GECKO(3583) |     #32 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4acd156)
[task 2020-12-15T10:08:20.313Z] 10:08:20     INFO - GECKO(3583) |     #33 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x660f278)
[task 2020-12-15T10:08:20.314Z] 10:08:20     INFO - GECKO(3583) |     #34 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5109:22 (libxul.so+0x6726c25)
[task 2020-12-15T10:08:20.314Z] 10:08:20     INFO - GECKO(3583) |     #35 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5301:8 (libxul.so+0x67279f8)
[task 2020-12-15T10:08:20.315Z] 10:08:20     INFO - GECKO(3583) |     #36 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5360:21 (libxul.so+0x6727d84)
[task 2020-12-15T10:08:20.315Z] 10:08:20     INFO - GECKO(3583) |     #37 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6732192)
[task 2020-12-15T10:08:20.316Z] 10:08:20     INFO - GECKO(3583) |     #38 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.316Z] 10:08:20     INFO - GECKO(3583) |     #39 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.316Z] 10:08:20     INFO - GECKO(3583) |   Mutex M575341 (0x7b4000254e38) created at:
[task 2020-12-15T10:08:20.317Z] 10:08:20     INFO - GECKO(3583) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1224:3 (firefox+0x57afd)
[task 2020-12-15T10:08:20.317Z] 10:08:20     INFO - GECKO(3583) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x127a92)
[task 2020-12-15T10:08:20.317Z] 10:08:20     INFO - GECKO(3583) |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0x103260e)
[task 2020-12-15T10:08:20.318Z] 10:08:20     INFO - GECKO(3583) |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0x103260e)
[task 2020-12-15T10:08:20.318Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::CacheEntry::CacheEntry(nsTSubstring<char> const&, nsTSubstring<char> const&, nsTSubstring<char> const&, bool, bool, bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:207:7 (libxul.so+0x103260e)
[task 2020-12-15T10:08:20.319Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::CacheStorageService::AddStorageEntry(nsTSubstring<char> const&, nsTSubstring<char> const&, nsTSubstring<char> const&, bool, bool, bool, bool, mozilla::net::CacheEntryHandle**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheStorageService.cpp:1610:19 (libxul.so+0x109ba22)
[task 2020-12-15T10:08:20.319Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::CacheEntry::ReopenTruncated(bool, nsICacheEntryOpenCallback*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:535:48 (libxul.so+0x10369f4)
[task 2020-12-15T10:08:20.320Z] 10:08:20     INFO - GECKO(3583) |     #7 mozilla::net::CacheEntry::Recreate(bool, nsICacheEntry**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1478:37 (libxul.so+0x103e085)
[task 2020-12-15T10:08:20.320Z] 10:08:20     INFO - GECKO(3583) |     #8 mozilla::net::CacheEntryHandle::Recreate(bool, nsICacheEntry**) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:511:20 (libxul.so+0x108b5ec)
[task 2020-12-15T10:08:20.321Z] 10:08:20     INFO - GECKO(3583) |     #9 mozilla::net::nsHttpChannel::InitCacheEntry() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:5260:24 (libxul.so+0x1220c4e)
[task 2020-12-15T10:08:20.321Z] 10:08:20     INFO - GECKO(3583) |     #10 mozilla::net::nsHttpChannel::ContinueProcessNormal(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2774:10 (libxul.so+0x1221237)
[task 2020-12-15T10:08:20.322Z] 10:08:20     INFO - GECKO(3583) |     #11 mozilla::net::nsHttpChannel::ProcessNormal() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2739:10 (libxul.so+0x121e472)
[task 2020-12-15T10:08:20.322Z] 10:08:20     INFO - GECKO(3583) |     #12 mozilla::net::nsHttpChannel::ContinueProcessResponse3(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x121da12)
[task 2020-12-15T10:08:20.324Z] 10:08:20     INFO - GECKO(3583) |     #13 mozilla::net::nsHttpChannel::ContinueProcessResponse2(nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2391:10 (libxul.so+0x121d374)
[task 2020-12-15T10:08:20.324Z] 10:08:20     INFO - GECKO(3583) |     #14 mozilla::net::nsHttpChannel::ContinueProcessResponse1() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2364:10 (libxul.so+0x121cd5c)
[task 2020-12-15T10:08:20.325Z] 10:08:20     INFO - GECKO(3583) |     #15 mozilla::net::nsHttpChannel::ProcessResponse() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:2250:10 (libxul.so+0x121c8cd)
[task 2020-12-15T10:08:20.326Z] 10:08:20     INFO - GECKO(3583) |     #16 mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:7458:31 (libxul.so+0x1237bf8)
[task 2020-12-15T10:08:20.326Z] 10:08:20     INFO - GECKO(3583) |     #17 non-virtual thunk to mozilla::net::nsHttpChannel::OnStartRequest(nsIRequest*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1238298)
[task 2020-12-15T10:08:20.326Z] 10:08:20     INFO - GECKO(3583) |     #18 nsInputStreamPump::OnStateStart() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:481:21 (libxul.so+0xce5c63)
[task 2020-12-15T10:08:20.327Z] 10:08:20     INFO - GECKO(3583) |     #19 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:390:21 (libxul.so+0xce57be)
[task 2020-12-15T10:08:20.328Z] 10:08:20     INFO - GECKO(3583) |     #20 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0xce69a9)
[task 2020-12-15T10:08:20.328Z] 10:08:20     INFO - GECKO(3583) |     #21 nsInputStreamReadyEvent::Run() /builds/worker/checkouts/gecko/xpcom/io/nsStreamUtils.cpp:94:20 (libxul.so+0xb44d0c)
[task 2020-12-15T10:08:20.329Z] 10:08:20     INFO - GECKO(3583) |     #22 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:459:16 (libxul.so+0xb748c2)
[task 2020-12-15T10:08:20.329Z] 10:08:20     INFO - GECKO(3583) |     #23 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:739:26 (libxul.so+0xb72820)
[task 2020-12-15T10:08:20.330Z] 10:08:20     INFO - GECKO(3583) |     #24 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:598:15 (libxul.so+0xb71486)
[task 2020-12-15T10:08:20.330Z] 10:08:20     INFO - GECKO(3583) |     #25 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:382:36 (libxul.so+0xb71724)
[task 2020-12-15T10:08:20.331Z] 10:08:20     INFO - GECKO(3583) |     #26 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:37 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.331Z] 10:08:20     INFO - GECKO(3583) |     #27 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.332Z] 10:08:20     INFO - GECKO(3583) |     #28 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb888fa)
[task 2020-12-15T10:08:20.332Z] 10:08:20     INFO - GECKO(3583) |     #29 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8e622)
[task 2020-12-15T10:08:20.333Z] 10:08:20     INFO - GECKO(3583) |     #30 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x148923d)
[task 2020-12-15T10:08:20.334Z] 10:08:20     INFO - GECKO(3583) |     #31 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.335Z] 10:08:20     INFO - GECKO(3583) |     #32 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.335Z] 10:08:20     INFO - GECKO(3583) |     #33 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.336Z] 10:08:20     INFO - GECKO(3583) |     #34 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4acd156)
[task 2020-12-15T10:08:20.337Z] 10:08:20     INFO - GECKO(3583) |     #35 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x660f278)
[task 2020-12-15T10:08:20.338Z] 10:08:20     INFO - GECKO(3583) |     #36 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5109:22 (libxul.so+0x6726c25)
[task 2020-12-15T10:08:20.338Z] 10:08:20     INFO - GECKO(3583) |     #37 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5301:8 (libxul.so+0x67279f8)
[task 2020-12-15T10:08:20.339Z] 10:08:20     INFO - GECKO(3583) |     #38 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5360:21 (libxul.so+0x6727d84)
[task 2020-12-15T10:08:20.339Z] 10:08:20     INFO - GECKO(3583) |     #39 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6732192)
[task 2020-12-15T10:08:20.340Z] 10:08:20     INFO - GECKO(3583) |     #40 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.344Z] 10:08:20     INFO - GECKO(3583) |     #41 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.344Z] 10:08:20     INFO - GECKO(3583) |   Mutex M557208 (0x7b7400381630) created at:
[task 2020-12-15T10:08:20.347Z] 10:08:20     INFO - GECKO(3583) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1224:3 (firefox+0x57afd)
[task 2020-12-15T10:08:20.348Z] 10:08:20     INFO - GECKO(3583) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x127a92)
[task 2020-12-15T10:08:20.348Z] 10:08:20     INFO - GECKO(3583) |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:44:12 (libxul.so+0x120d0de)
[task 2020-12-15T10:08:20.349Z] 10:08:20     INFO - GECKO(3583) |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:124:39 (libxul.so+0x120d0de)
[task 2020-12-15T10:08:20.349Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::nsHttpChannel::nsHttpChannel() /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:366:7 (libxul.so+0x120d0de)
[task 2020-12-15T10:08:20.350Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::nsHttpHandler::NewProxiedChannel(nsIURI*, nsIProxyInfo*, unsigned int, nsIURI*, nsILoadInfo*, nsIChannel**) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpHandler.cpp:2268:23 (libxul.so+0x10eac19)
[task 2020-12-15T10:08:20.351Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::nsIOService::NewChannelFromURIWithProxyFlagsInternal(nsIURI*, nsIURI*, unsigned int, nsILoadInfo*, nsIChannel**) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1142:15 (libxul.so+0xcd9d93)
[task 2020-12-15T10:08:20.352Z] 10:08:20     INFO - GECKO(3583) |     #7 mozilla::net::nsIOService::NewChannelFromURIWithLoadInfo(nsIURI*, nsILoadInfo*, nsIChannel**) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1098:10 (libxul.so+0xcd9b55)
[task 2020-12-15T10:08:20.352Z] 10:08:20     INFO - GECKO(3583) |     #8 NS_NewChannelInternal(nsIChannel**, nsIURI*, nsILoadInfo*, mozilla::dom::PerformanceStorage*, nsILoadGroup*, nsIInterfaceRequestor*, unsigned int, nsIIOService*) /builds/worker/checkouts/gecko/netwerk/base/nsNetUtil.cpp:272:20 (libxul.so+0xcf58a4)
[task 2020-12-15T10:08:20.353Z] 10:08:20     INFO - GECKO(3583) |     #9 mozilla::net::InterceptedHttpChannel::ResetInterception() /builds/worker/checkouts/gecko/netwerk/protocol/http/InterceptedHttpChannel.cpp:617:7 (libxul.so+0x11c60c3)
[task 2020-12-15T10:08:20.353Z] 10:08:20     INFO - GECKO(3583) |     #10 non-virtual thunk to mozilla::net::InterceptedHttpChannel::ResetInterception() /builds/worker/checkouts/gecko/netwerk/protocol/http/InterceptedHttpChannel.cpp (libxul.so+0x11c644c)
[task 2020-12-15T10:08:20.354Z] 10:08:20     INFO - GECKO(3583) |     #11 ResetInterception /builds/worker/checkouts/gecko/dom/serviceworkers/FetchEventOpChild.cpp:448:38 (libxul.so+0x4931ac7)
[task 2020-12-15T10:08:20.355Z] 10:08:20     INFO - GECKO(3583) |     #12 mozilla::dom::FetchEventOpChild::RecvRespondWith(mozilla::dom::IPCFetchEventRespondWithResult&&) /builds/worker/checkouts/gecko/dom/serviceworkers/FetchEventOpChild.cpp:243:7 (libxul.so+0x4931ac7)
[task 2020-12-15T10:08:20.355Z] 10:08:20     INFO - GECKO(3583) |     #13 mozilla::dom::PFetchEventOpChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PFetchEventOpChild.cpp:165:61 (libxul.so+0x164e924)
[task 2020-12-15T10:08:20.355Z] 10:08:20     INFO - GECKO(3583) |     #14 mozilla::ipc::PBackgroundChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundChild.cpp:6286:32 (libxul.so+0x16d0e8a)
[task 2020-12-15T10:08:20.356Z] 10:08:20     INFO - GECKO(3583) |     #15 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2153:25 (libxul.so+0x148583b)
[task 2020-12-15T10:08:20.356Z] 10:08:20     INFO - GECKO(3583) |     #16 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2077:9 (libxul.so+0x1483bec)
[task 2020-12-15T10:08:20.357Z] 10:08:20     INFO - GECKO(3583) |     #17 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1925:3 (libxul.so+0x14847ca)
[task 2020-12-15T10:08:20.357Z] 10:08:20     INFO - GECKO(3583) |     #18 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1956:13 (libxul.so+0x1484dd1)
[task 2020-12-15T10:08:20.357Z] 10:08:20     INFO - GECKO(3583) |     #19 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:459:16 (libxul.so+0xb748c2)
[task 2020-12-15T10:08:20.358Z] 10:08:20     INFO - GECKO(3583) |     #20 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:739:26 (libxul.so+0xb72820)
[task 2020-12-15T10:08:20.358Z] 10:08:20     INFO - GECKO(3583) |     #21 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:598:15 (libxul.so+0xb71486)
[task 2020-12-15T10:08:20.358Z] 10:08:20     INFO - GECKO(3583) |     #22 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:382:36 (libxul.so+0xb71724)
[task 2020-12-15T10:08:20.359Z] 10:08:20     INFO - GECKO(3583) |     #23 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:37 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.359Z] 10:08:20     INFO - GECKO(3583) |     #24 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb778b7)
[task 2020-12-15T10:08:20.359Z] 10:08:20     INFO - GECKO(3583) |     #25 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb888fa)
[task 2020-12-15T10:08:20.360Z] 10:08:20     INFO - GECKO(3583) |     #26 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb8e622)
[task 2020-12-15T10:08:20.360Z] 10:08:20     INFO - GECKO(3583) |     #27 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x148923d)
[task 2020-12-15T10:08:20.360Z] 10:08:20     INFO - GECKO(3583) |     #28 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.360Z] 10:08:20     INFO - GECKO(3583) |     #29 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.361Z] 10:08:20     INFO - GECKO(3583) |     #30 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141454c)
[task 2020-12-15T10:08:20.361Z] 10:08:20     INFO - GECKO(3583) |     #31 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4acd156)
[task 2020-12-15T10:08:20.361Z] 10:08:20     INFO - GECKO(3583) |     #32 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x660f278)
[task 2020-12-15T10:08:20.361Z] 10:08:20     INFO - GECKO(3583) |     #33 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5109:22 (libxul.so+0x6726c25)
[task 2020-12-15T10:08:20.361Z] 10:08:20     INFO - GECKO(3583) |     #34 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5301:8 (libxul.so+0x67279f8)
[task 2020-12-15T10:08:20.362Z] 10:08:20     INFO - GECKO(3583) |     #35 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5360:21 (libxul.so+0x6727d84)
[task 2020-12-15T10:08:20.362Z] 10:08:20     INFO - GECKO(3583) |     #36 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6732192)
[task 2020-12-15T10:08:20.362Z] 10:08:20     INFO - GECKO(3583) |     #37 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.362Z] 10:08:20     INFO - GECKO(3583) |     #38 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.363Z] 10:08:20     INFO - GECKO(3583) |   Thread T16 'Cache2 I/O' (tid=3622, running) created by main thread at:
[task 2020-12-15T10:08:20.363Z] 10:08:20     INFO - GECKO(3583) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
[task 2020-12-15T10:08:20.363Z] 10:08:20     INFO - GECKO(3583) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2020-12-15T10:08:20.363Z] 10:08:20     INFO - GECKO(3583) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2020-12-15T10:08:20.364Z] 10:08:20     INFO - GECKO(3583) |     #3 Init /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:252:7 (libxul.so+0x105b8fa)
[task 2020-12-15T10:08:20.364Z] 10:08:20     INFO - GECKO(3583) |     #4 mozilla::net::CacheFileIOManager::InitInternal() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1150:19 (libxul.so+0x105b8fa)
[task 2020-12-15T10:08:20.364Z] 10:08:20     INFO - GECKO(3583) |     #5 mozilla::net::CacheFileIOManager::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1138:24 (libxul.so+0x105b422)
[task 2020-12-15T10:08:20.364Z] 10:08:20     INFO - GECKO(3583) |     #6 mozilla::net::CacheObserver::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheObserver.cpp:204:5 (libxul.so+0x108a7ad)
[task 2020-12-15T10:08:20.364Z] 10:08:20     INFO - GECKO(3583) |     #7 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0xaeeb83)
[task 2020-12-15T10:08:20.365Z] 10:08:20     INFO - GECKO(3583) |     #8 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:287:19 (libxul.so+0xaf18ea)
[task 2020-12-15T10:08:20.365Z] 10:08:20     INFO - GECKO(3583) |     #9 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:946:13 (libxul.so+0x6736ad0)
[task 2020-12-15T10:08:20.365Z] 10:08:20     INFO - GECKO(3583) |     #10 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4885:16 (libxul.so+0x67267f1)
[task 2020-12-15T10:08:20.365Z] 10:08:20     INFO - GECKO(3583) |     #11 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5301:8 (libxul.so+0x67279f8)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) |     #12 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5360:21 (libxul.so+0x6727d84)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) |     #13 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6732192)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c70)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1310:12 in mozilla::net::CacheEntry::OpenOutputStreamInternal(long, nsIOutputStream**)
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) | ==================
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=40.9222) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) | Exiting due to channel error.
[task 2020-12-15T10:08:20.366Z] 10:08:20     INFO - GECKO(3583) | Exiting due to channel error.
[task 2020-12-15T10:08:20.367Z] 10:08:20     INFO - GECKO(3583) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=43.3952) Exiting due to channel error.
[task 2020-12-15T10:08:20.367Z] 10:08:20     INFO - GECKO(3583) | Exiting due to channel error.
[task 2020-12-15T10:08:21.352Z] 10:08:21     INFO - GECKO(3583) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=53.2829)
```

---

## Comment 1 by valentin.gosu@gmail.com
*2020-12-15T23:11:25Z*

At first look I think this is caused by race-cache-with-network.
Main thread is in OnStartRequest -> CacheEntry::OpenOutputStream while second thread is calling OnCacheEntryCheck -> CacheEntry::GetIsForcedValid.

One of them is setting [mHasData](https://searchfox.org/mozilla-central/rev/8883276967d39918e2ce64e873afdd432fb406ca/netwerk/cache2/CacheEntry.cpp#1310) and the other one is reading [mPinned](https://searchfox.org/mozilla-central/rev/8883276967d39918e2ce64e873afdd432fb406ca/netwerk/cache2/CacheEntry.cpp#1103) which is part of the same bitfield.

The fix is likely to turn the bitfield into a MOZ_ATOMIC_BITFIELDS.
I think this problem has always been there, but the suppression was recently removed in bug 1614697.

---

## Comment 2 by a.beingessner@gmail.com
*2021-01-25T22:40:34Z*

Oh wait this was just Bug 1682948's intermittent

---
