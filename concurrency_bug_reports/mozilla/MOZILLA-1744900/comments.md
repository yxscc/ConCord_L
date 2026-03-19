# Comments for MOZILLA-1744900

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-12-08T05:07:20Z*

**Filed by:** csabou [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=360476871&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/TB-TYqCVTBae6ygWWDvSBg/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-12-08T04:25:21.628Z] 04:25:21     INFO - TEST-START | dom/media/webrtc/tests/mochitests/test_peerConnection_gatherWithStun300.html
[task 2021-12-08T04:25:22.055Z] 04:25:22     INFO - GECKO(5434) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2021-12-08T04:25:22.062Z] 04:25:22     INFO - GECKO(5434) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2021-12-08T04:25:22.145Z] 04:25:22     INFO - GECKO(5434) | Timecard created 1638937521.282080
[task 2021-12-08T04:25:22.146Z] 04:25:22     INFO - GECKO(5434) |  Timestamp   | Delta       | Event                 | File                         | Function
[task 2021-12-08T04:25:22.146Z] 04:25:22     INFO - GECKO(5434) | ========================================================================================================
[task 2021-12-08T04:25:22.147Z] 04:25:22     INFO - GECKO(5434) |     0.000196 |    0.000196 | Constructor Completed | PeerConnectionImpl.cpp:333   | PeerConnectionImpl
[task 2021-12-08T04:25:22.147Z] 04:25:22     INFO - GECKO(5434) |     0.002380 |    0.002184 | Initializing PC Ctx   | PeerConnectionImpl.cpp:452   | Initialize
[task 2021-12-08T04:25:22.148Z] 04:25:22     INFO - GECKO(5434) |     0.859249 |    0.856869 | Destructor Invoked    | PeerConnectionImpl.cpp:342   | ~PeerConnectionImpl
[task 2021-12-08T04:25:22.149Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:368: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {38f2a62c-720e-4801-a68f-8d1ea17291f1}
[task 2021-12-08T04:25:22.149Z] 04:25:22     INFO - GECKO(5434) | Timecard created 1638937521.297836
[task 2021-12-08T04:25:22.150Z] 04:25:22     INFO - GECKO(5434) |  Timestamp   | Delta       | Event                 | File                         | Function
[task 2021-12-08T04:25:22.152Z] 04:25:22     INFO - GECKO(5434) | ========================================================================================================
[task 2021-12-08T04:25:22.154Z] 04:25:22     INFO - GECKO(5434) |     0.000140 |    0.000140 | Constructor Completed | PeerConnectionImpl.cpp:333   | PeerConnectionImpl
[task 2021-12-08T04:25:22.154Z] 04:25:22     INFO - GECKO(5434) |     0.003252 |    0.003112 | Initializing PC Ctx   | PeerConnectionImpl.cpp:452   | Initialize
[task 2021-12-08T04:25:22.155Z] 04:25:22     INFO - GECKO(5434) |     0.007087 |    0.003835 | Set Local Description | PeerConnectionImpl.cpp:1284  | SetLocalDescription
[task 2021-12-08T04:25:22.157Z] 04:25:22     INFO - GECKO(5434) |     0.843746 |    0.836659 | Destructor Invoked    | PeerConnectionImpl.cpp:342   | ~PeerConnectionImpl
[task 2021-12-08T04:25:22.158Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:368: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {4ad1f8bd-a00d-4920-bddc-1903e5bfbac9}
[task 2021-12-08T04:25:22.159Z] 04:25:22     INFO - GECKO(5434) | Timecard created 1638937521.317357
[task 2021-12-08T04:25:22.160Z] 04:25:22     INFO - GECKO(5434) |  Timestamp   | Delta       | Event                  | File                         | Function
[task 2021-12-08T04:25:22.161Z] 04:25:22     INFO - GECKO(5434) | ==========================================================================================================
[task 2021-12-08T04:25:22.161Z] 04:25:22     INFO - GECKO(5434) |     0.000134 |    0.000134 | Constructor Completed  | PeerConnectionImpl.cpp:333   | PeerConnectionImpl
[task 2021-12-08T04:25:22.162Z] 04:25:22     INFO - GECKO(5434) |     0.001608 |    0.001474 | Initializing PC Ctx    | PeerConnectionImpl.cpp:452   | Initialize
[task 2021-12-08T04:25:22.163Z] 04:25:22     INFO - GECKO(5434) |     0.004768 |    0.003160 | Set Remote Description | PeerConnectionImpl.cpp:1384  | SetRemoteDescription
[task 2021-12-08T04:25:22.164Z] 04:25:22     INFO - GECKO(5434) |     0.824435 |    0.819667 | Destructor Invoked     | PeerConnectionImpl.cpp:342   | ~PeerConnectionImpl
[task 2021-12-08T04:25:22.164Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:368: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {14086b81-f74a-4e9e-a77f-f03b850c3f7d}
[task 2021-12-08T04:25:22.713Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:332: PeerConnectionImpl: PeerConnectionImpl constructor for
[task 2021-12-08T04:25:22.719Z] 04:25:22     INFO - GECKO(5434) | [Parent 5434: Socket Thread]: D/mtransport NrIceCtx static call to find local stun addresses
[task 2021-12-08T04:25:22.728Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|PeerConnectionMedia] PeerConnectionMedia.cpp:77: OnStunAddrsAvailable: receiving (5) stun addrs
[task 2021-12-08T04:25:22.751Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/signaling [main|sdp_config] sdp_config.c:86: SDP: Initialized config pointer: 7b1c00077cb0
[task 2021-12-08T04:25:22.751Z] 04:25:22     INFO - GECKO(5434) | ==================
[task 2021-12-08T04:25:22.751Z] 04:25:22     INFO - GECKO(5434) | WARNING: ThreadSanitizer: data race (pid=5434)
[task 2021-12-08T04:25:22.751Z] 04:25:22     INFO - GECKO(5434) |   Write of size 4 at 0x7b4800443318 by thread T99 (mutexes: write M1127724305871495856, write M522271630970598256):
[task 2021-12-08T04:25:22.751Z] 04:25:22     INFO - GECKO(5434) |     #0 nsHostRecord::SetExpiration(mozilla::TimeStamp const&, unsigned int, unsigned int) /builds/worker/checkouts/gecko/netwerk/dns/nsHostRecord.cpp:109:8 (libxul.so+0x1222630)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #1 nsHostResolver::PrepareRecordExpirationAddrRecord(AddrHostRecord*) const /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1259:8 (libxul.so+0x1229c47)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #2 nsHostResolver::CompleteLookupLocked(nsHostRecord*, nsresult, mozilla::net::AddrInfo*, bool, nsTSubstring<char> const&, mozilla::net::TRRSkippedReason, mozilla::net::TRR*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1483:5 (libxul.so+0x122ad40)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #3 nsHostResolver::CompleteLookup(nsHostRecord*, nsresult, mozilla::net::AddrInfo*, bool, nsTSubstring<char> const&, mozilla::net::TRRSkippedReason, mozilla::net::TRR*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1368:10 (libxul.so+0x122a2a4)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #4 nsHostResolver::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1743:9 (libxul.so+0x122833c)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #5 applyImpl<nsHostResolver, void (nsHostResolver::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1147:12 (libxul.so+0x1234e66)
[task 2021-12-08T04:25:22.752Z] 04:25:22     INFO - GECKO(5434) |     #6 apply<nsHostResolver, void (nsHostResolver::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1153:12 (libxul.so+0x1234e66)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #7 mozilla::detail::RunnableMethodImpl<nsHostResolver*, void (nsHostResolver::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1200:13 (libxul.so+0x1234e66)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #8 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:305:14 (libxul.so+0xf8568d)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1177:16 (libxul.so+0xf7c323)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xf82e52)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #11 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x18f359e)
[task 2021-12-08T04:25:22.758Z] 04:25:22     INFO - GECKO(5434) |     #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.759Z] 04:25:22     INFO - GECKO(5434) |     #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.759Z] 04:25:22     INFO - GECKO(5434) |     #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.759Z] 04:25:22     INFO - GECKO(5434) |     #15 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0xf78415)
[task 2021-12-08T04:25:22.760Z] 04:25:22     INFO - GECKO(5434) |     #16 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44fbd)
[task 2021-12-08T04:25:22.760Z] 04:25:22     INFO - GECKO(5434) |   Previous read of size 4 at 0x7b4800443318 by main thread:
[task 2021-12-08T04:25:22.760Z] 04:25:22     INFO - GECKO(5434) |     #0 GetTtl /builds/worker/checkouts/gecko/netwerk/dns/nsHostRecord.cpp:435:14 (libxul.so+0x1218392)
[task 2021-12-08T04:25:22.760Z] 04:25:22     INFO - GECKO(5434) |     #1 nsDNSRecord::GetTtl(unsigned int*) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:355:59 (libxul.so+0x1218392)
[task 2021-12-08T04:25:22.760Z] 04:25:22     INFO - GECKO(5434) |     #2 mozilla::net::DNSRequestHandler::OnLookupComplete(nsICancelable*, nsIDNSRecord*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/DNSRequestParent.cpp:135:10 (libxul.so+0x11f129c)
[task 2021-12-08T04:25:22.761Z] 04:25:22     INFO - GECKO(5434) |     #3 non-virtual thunk to mozilla::net::DNSRequestHandler::OnLookupComplete(nsICancelable*, nsIDNSRecord*, nsresult) /builds/worker/checkouts/gecko/netwerk/dns/DNSRequestParent.cpp (libxul.so+0x11f15b8)
[task 2021-12-08T04:25:22.761Z] 04:25:22     INFO - GECKO(5434) |     #4 operator() /builds/worker/checkouts/gecko/netwerk/dns/DNSListenerProxy.cpp:29:59 (libxul.so+0x11fd5d6)
[task 2021-12-08T04:25:22.762Z] 04:25:22     INFO - GECKO(5434) |     #5 mozilla::detail::RunnableFunction<mozilla::net::DNSListenerProxy::OnLookupComplete(nsICancelable*, nsIDNSRecord*, nsresult)::$_0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:531:5 (libxul.so+0x11fd5d6)
[task 2021-12-08T04:25:22.762Z] 04:25:22     INFO - GECKO(5434) |     #6 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:468:16 (libxul.so+0xf8e487)
[task 2021-12-08T04:25:22.763Z] 04:25:22     INFO - GECKO(5434) |     #7 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:771:26 (libxul.so+0xf6984d)
[task 2021-12-08T04:25:22.763Z] 04:25:22     INFO - GECKO(5434) |     #8 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:607:15 (libxul.so+0xf67f26)
[task 2021-12-08T04:25:22.764Z] 04:25:22     INFO - GECKO(5434) |     #9 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:391:36 (libxul.so+0xf68202)
[task 2021-12-08T04:25:22.764Z] 04:25:22     INFO - GECKO(5434) |     #10 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.765Z] 04:25:22     INFO - GECKO(5434) |     #11 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.766Z] 04:25:22     INFO - GECKO(5434) |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1183:16 (libxul.so+0xf7c103)
[task 2021-12-08T04:25:22.766Z] 04:25:22     INFO - GECKO(5434) |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xf82e52)
[task 2021-12-08T04:25:22.767Z] 04:25:22     INFO - GECKO(5434) |     #14 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x18f29fd)
[task 2021-12-08T04:25:22.767Z] 04:25:22     INFO - GECKO(5434) |     #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.768Z] 04:25:22     INFO - GECKO(5434) |     #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.768Z] 04:25:22     INFO - GECKO(5434) |     #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.768Z] 04:25:22     INFO - GECKO(5434) |     #18 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5028ad6)
[task 2021-12-08T04:25:22.769Z] 04:25:22     INFO - GECKO(5434) |     #19 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x6f007e8)
[task 2021-12-08T04:25:22.769Z] 04:25:22     INFO - GECKO(5434) |     #20 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5310:22 (libxul.so+0x701d32f)
[task 2021-12-08T04:25:22.769Z] 04:25:22     INFO - GECKO(5434) |     #21 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5495:8 (libxul.so+0x701e1b6)
[task 2021-12-08T04:25:22.770Z] 04:25:22     INFO - GECKO(5434) |     #22 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5554:21 (libxul.so+0x701e784)
[task 2021-12-08T04:25:22.770Z] 04:25:22     INFO - GECKO(5434) |     #23 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x7029102)
[task 2021-12-08T04:25:22.771Z] 04:25:22     INFO - GECKO(5434) |     #24 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf494)
[task 2021-12-08T04:25:22.771Z] 04:25:22     INFO - GECKO(5434) |     #25 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf494)
[task 2021-12-08T04:25:22.771Z] 04:25:22     INFO - GECKO(5434) |   Location is heap block of size 360 at 0x7b4800443280 allocated by main thread:
[task 2021-12-08T04:25:22.772Z] 04:25:22     INFO - GECKO(5434) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:655:5 (firefox+0x57b0d)
[task 2021-12-08T04:25:22.772Z] 04:25:22     INFO - GECKO(5434) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xd134b)
[task 2021-12-08T04:25:22.772Z] 04:25:22     INFO - GECKO(5434) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x1225d40)
[task 2021-12-08T04:25:22.773Z] 04:25:22     INFO - GECKO(5434) |     #3 nsHostResolver::InitRecord(nsHostKey const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:380:12 (libxul.so+0x1225d40)
[task 2021-12-08T04:25:22.773Z] 04:25:22     INFO - GECKO(5434) |     #4 operator() /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:497:56 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.774Z] 04:25:22     INFO - GECKO(5434) |     #5 OrInsertWith<(lambda at /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:497:43)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:726:23 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.774Z] 04:25:22     INFO - GECKO(5434) |     #6 operator()<nsBaseHashtable<nsGenericHashKey<nsHostKey>, RefPtr<nsHostRecord>, nsHostRecord *, nsDefaultConverter<RefPtr<nsHostRecord>, nsHostRecord *> >::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:423:26 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.775Z] 04:25:22     INFO - GECKO(5434) |     #7 operator()<nsTHashtable<nsBaseHashtableET<nsGenericHashKey<nsHostKey>, RefPtr<nsHostRecord> > >::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:836:18 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.775Z] 04:25:22     INFO - GECKO(5434) |     #8 operator()<PLDHashTable::EntryHandle> /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:437:18 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.776Z] 04:25:22     INFO - GECKO(5434) |     #9 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:436:9)> /builds/worker/workspace/obj-build/dist/include/PLDHashTable.h:603:12 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.776Z] 04:25:22     INFO - GECKO(5434) |     #10 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:835:15)> /builds/worker/workspace/obj-build/dist/include/nsTHashtable.h:434:25 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.777Z] 04:25:22     INFO - GECKO(5434) | [Child 5521: Main Thread]: I/jsep [{89be19b7-1db6-45e3-86e9-52fe4f4fdd7c} 1638937522714505 (id=2147483707 url=http://mochi.test:8888/tests/dom/media/webrtc/tests/]: stable -> have-local-offer
[task 2021-12-08T04:25:22.777Z] 04:25:22     INFO - GECKO(5434) |     #11 WithEntryHandle<(lambda at /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:422:34)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:834:18 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.777Z] 04:25:22     INFO - GECKO(5434) |     #12 LookupOrInsertWith<(lambda at /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:497:43)> /builds/worker/workspace/obj-build/dist/include/nsBaseHashtable.h:422:12 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.778Z] 04:25:22     INFO - GECKO(5434) |     #13 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, unsigned short, mozilla::OriginAttributes const&, unsigned short, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:497:19 (libxul.so+0x121db90)
[task 2021-12-08T04:25:22.778Z] 04:25:22     INFO - GECKO(5434) |     #14 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, unsigned int, nsIDNSResolverInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:997:13 (libxul.so+0x121d12a)
[task 2021-12-08T04:25:22.779Z] 04:25:22     INFO - GECKO(5434) |     #15 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1068:10 (libxul.so+0x121f1e7)
[task 2021-12-08T04:25:22.779Z] 04:25:22     INFO - GECKO(5434) |     #16 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, unsigned int, nsIDNSResolverInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x121f1e7)
[task 2021-12-08T04:25:22.780Z] 04:25:22     INFO - GECKO(5434) |     #17 mozilla::net::WebSocketChannel::DoAdmissionDNS() /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp:2818:15 (libxul.so+0x172d895)
[task 2021-12-08T04:25:22.780Z] 04:25:22     INFO - GECKO(5434) |     #18 mozilla::net::WebSocketChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp:3050:19 (libxul.so+0x172f5d0)
[task 2021-12-08T04:25:22.781Z] 04:25:22     INFO - GECKO(5434) |     #19 non-virtual thunk to mozilla::net::WebSocketChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp (libxul.so+0x172f83b)
[task 2021-12-08T04:25:22.781Z] 04:25:22     INFO - GECKO(5434) |     #20 mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)::operator()(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool) const /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:371:26 (libxul.so+0x119277d)
[task 2021-12-08T04:25:22.782Z] 04:25:22     INFO - GECKO(5434) |     #21 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x11929ce)
[task 2021-12-08T04:25:22.782Z] 04:25:22     INFO - GECKO(5434) |     #22 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x1149fbd)
[task 2021-12-08T04:25:22.783Z] 04:25:22     INFO - GECKO(5434) |     #23 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:606:10 (libxul.so+0x1149fbd)
[task 2021-12-08T04:25:22.783Z] 04:25:22     INFO - GECKO(5434) |     #24 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:516:14 (libxul.so+0x1149bae)
[task 2021-12-08T04:25:22.784Z] 04:25:22     INFO - GECKO(5434) |     #25 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:492:19 (libxul.so+0x11497a8)
[task 2021-12-08T04:25:22.784Z] 04:25:22     INFO - GECKO(5434) |     #26 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:380:30 (libxul.so+0x11923d5)
[task 2021-12-08T04:25:22.785Z] 04:25:22     INFO - GECKO(5434) |     #27 OnQueryComplete /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:326:5 (libxul.so+0x118a9af)
[task 2021-12-08T04:25:22.785Z] 04:25:22     INFO - GECKO(5434) |     #28 non-virtual thunk to mozilla::net::nsAsyncResolveRequest::OnQueryComplete(nsresult, nsTSubstring<char> const&, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp (libxul.so+0x118a9af)
[task 2021-12-08T04:25:22.785Z] 04:25:22     INFO - GECKO(5434) |     #29 mozilla::net::ExecuteCallback::Run() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:126:16 (libxul.so+0x11432a7)
[task 2021-12-08T04:25:22.786Z] 04:25:22     INFO - GECKO(5434) |     #30 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:468:16 (libxul.so+0xf8e487)
[task 2021-12-08T04:25:22.786Z] 04:25:22     INFO - GECKO(5434) |     #31 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:771:26 (libxul.so+0xf6984d)
[task 2021-12-08T04:25:22.787Z] 04:25:22     INFO - GECKO(5434) |     #32 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:607:15 (libxul.so+0xf67f26)
[task 2021-12-08T04:25:22.787Z] 04:25:22     INFO - GECKO(5434) |     #33 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:391:36 (libxul.so+0xf68202)
[task 2021-12-08T04:25:22.788Z] 04:25:22     INFO - GECKO(5434) |     #34 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.788Z] 04:25:22     INFO - GECKO(5434) |     #35 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.788Z] 04:25:22     INFO - GECKO(5434) |     #36 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1183:16 (libxul.so+0xf7c103)
[task 2021-12-08T04:25:22.789Z] 04:25:22     INFO - GECKO(5434) |     #37 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xf82e52)
[task 2021-12-08T04:25:22.789Z] 04:25:22     INFO - GECKO(5434) |     #38 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x18f29fd)
[task 2021-12-08T04:25:22.790Z] 04:25:22     INFO - GECKO(5434) |     #39 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.790Z] 04:25:22     INFO - GECKO(5434) |     #40 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.790Z] 04:25:22     INFO - GECKO(5434) |     #41 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.791Z] 04:25:22     INFO - GECKO(5434) |     #42 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5028ad6)
[task 2021-12-08T04:25:22.791Z] 04:25:22     INFO - GECKO(5434) |     #43 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x6f007e8)
[task 2021-12-08T04:25:22.791Z] 04:25:22     INFO - GECKO(5434) |     #44 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5310:22 (libxul.so+0x701d32f)
[task 2021-12-08T04:25:22.792Z] 04:25:22     INFO - GECKO(5434) |     #45 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5495:8 (libxul.so+0x701e1b6)
[task 2021-12-08T04:25:22.792Z] 04:25:22     INFO - GECKO(5434) |     #46 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5554:21 (libxul.so+0x701e784)
[task 2021-12-08T04:25:22.793Z] 04:25:22     INFO - GECKO(5434) |     #47 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x7029102)
[task 2021-12-08T04:25:22.793Z] 04:25:22     INFO - GECKO(5434) |     #48 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf494)
[task 2021-12-08T04:25:22.793Z] 04:25:22     INFO - GECKO(5434) |     #49 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf494)
[task 2021-12-08T04:25:22.794Z] 04:25:22     INFO - GECKO(5434) |   Mutex M1127724305871495856 is already destroyed.
[task 2021-12-08T04:25:22.794Z] 04:25:22     INFO - GECKO(5434) |   Mutex M522271630970598256 is already destroyed.
[task 2021-12-08T04:25:22.794Z] 04:25:22     INFO - GECKO(5434) |   Thread T99 'DNS Resolver #1' (tid=5687, running) created by main thread at:
[task 2021-12-08T04:25:22.795Z] 04:25:22     INFO - GECKO(5434) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:977:3 (firefox+0x5919d)
[task 2021-12-08T04:25:22.795Z] 04:25:22     INFO - GECKO(5434) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c1a5)
[task 2021-12-08T04:25:22.795Z] 04:25:22     INFO - GECKO(5434) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30cf5)
[task 2021-12-08T04:25:22.796Z] 04:25:22     INFO - GECKO(5434) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:18 (libxul.so+0xf79a65)
[task 2021-12-08T04:25:22.796Z] 04:25:22     INFO - GECKO(5434) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:581:12 (libxul.so+0xf81fc8)
[task 2021-12-08T04:25:22.797Z] 04:25:22     INFO - GECKO(5434) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:163:57 (libxul.so+0xf89d84)
[task 2021-12-08T04:25:22.797Z] 04:25:22     INFO - GECKO(5434) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:155:10 (libxul.so+0xf84b2c)
[task 2021-12-08T04:25:22.797Z] 04:25:22     INFO - GECKO(5434) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:120:17 (libxul.so+0xf84b2c)
[task 2021-12-08T04:25:22.798Z] 04:25:22     INFO - GECKO(5434) |     #8 nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:357:5 (libxul.so+0xf86017)
[task 2021-12-08T04:25:22.798Z] 04:25:22     INFO - GECKO(5434) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0xf86738)
[task 2021-12-08T04:25:22.798Z] 04:25:22     INFO - GECKO(5434) |     #10 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:41:14 (libxul.so+0x1227bf3)
[task 2021-12-08T04:25:22.799Z] 04:25:22     INFO - GECKO(5434) |     #11 nsHostResolver::ConditionallyCreateThread(nsHostRecord*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:807:27 (libxul.so+0x1227bf3)
[task 2021-12-08T04:25:22.799Z] 04:25:22     INFO - GECKO(5434) |     #12 nsHostResolver::NativeLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:973:17 (libxul.so+0x12292a2)
[task 2021-12-08T04:25:22.800Z] 04:25:22     INFO - GECKO(5434) |     #13 nsHostResolver::NameLookup(nsHostRecord*, mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:1141:10 (libxul.so+0x12277a6)
[task 2021-12-08T04:25:22.800Z] 04:25:22     INFO - GECKO(5434) |     #14 nsHostResolver::ResolveHost(nsTSubstring<char> const&, nsTSubstring<char> const&, unsigned short, mozilla::OriginAttributes const&, unsigned short, unsigned short, nsResolveHostCallback*) /builds/worker/checkouts/gecko/netwerk/dns/nsHostResolver.cpp:560:14 (libxul.so+0x121e1c7)
[task 2021-12-08T04:25:22.801Z] 04:25:22     INFO - GECKO(5434) |     #15 nsDNSService::AsyncResolveInternal(nsTSubstring<char> const&, unsigned short, unsigned int, nsIDNSResolverInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:997:13 (libxul.so+0x121d12a)
[task 2021-12-08T04:25:22.801Z] 04:25:22     INFO - GECKO(5434) |     #16 AsyncResolveNative /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp:1068:10 (libxul.so+0x121f1e7)
[task 2021-12-08T04:25:22.802Z] 04:25:22     INFO - GECKO(5434) |     #17 non-virtual thunk to nsDNSService::AsyncResolveNative(nsTSubstring<char> const&, nsIDNSService::ResolveType, unsigned int, nsIDNSResolverInfo*, nsIDNSListener*, nsIEventTarget*, mozilla::OriginAttributes const&, nsICancelable**) /builds/worker/checkouts/gecko/netwerk/dns/nsDNSService2.cpp (libxul.so+0x121f1e7)
[task 2021-12-08T04:25:22.802Z] 04:25:22     INFO - GECKO(5434) |     #18 mozilla::net::WebSocketChannel::DoAdmissionDNS() /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp:2818:15 (libxul.so+0x172d895)
[task 2021-12-08T04:25:22.803Z] 04:25:22     INFO - GECKO(5434) |     #19 mozilla::net::WebSocketChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp:3050:19 (libxul.so+0x172f5d0)
[task 2021-12-08T04:25:22.803Z] 04:25:22     INFO - GECKO(5434) |     #20 non-virtual thunk to mozilla::net::WebSocketChannel::OnProxyAvailable(nsICancelable*, nsIChannel*, nsIProxyInfo*, nsresult) /builds/worker/checkouts/gecko/netwerk/protocol/websocket/WebSocketChannel.cpp (libxul.so+0x172f83b)
[task 2021-12-08T04:25:22.803Z] 04:25:22     INFO - GECKO(5434) |     #21 mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)::operator()(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool) const /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:371:26 (libxul.so+0x119277d)
[task 2021-12-08T04:25:22.804Z] 04:25:22     INFO - GECKO(5434) |     #22 std::_Function_handler<nsresult (mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool), mozilla::net::nsAsyncResolveRequest::DoCallback()::'lambda'(mozilla::net::nsAsyncResolveRequest*, nsIProxyInfo*, bool)>::_M_invoke(std::_Any_data const&, mozilla::net::nsAsyncResolveRequest*&&, nsIProxyInfo*&&, bool&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:301:9 (libxul.so+0x11929ce)
[task 2021-12-08T04:25:22.805Z] 04:25:22     INFO - GECKO(5434) |     #23 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/7.5.0/../../../../include/c++/7.5.0/bits/std_function.h:706:14 (libxul.so+0x1149fbd)
[task 2021-12-08T04:25:22.805Z] 04:25:22     INFO - GECKO(5434) |     #24 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::Finish() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:606:10 (libxul.so+0x1149fbd)
[task 2021-12-08T04:25:22.805Z] 04:25:22     INFO - GECKO(5434) |     #25 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::ProcessNextFilter() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:516:14 (libxul.so+0x1149bae)
[task 2021-12-08T04:25:22.806Z] 04:25:22     INFO - GECKO(5434) |     #26 mozilla::net::nsAsyncResolveRequest::AsyncApplyFilters::AsyncProcess(mozilla::net::nsAsyncResolveRequest*) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:492:19 (libxul.so+0x11497a8)
[task 2021-12-08T04:25:22.806Z] 04:25:22     INFO - GECKO(5434) |     #27 mozilla::net::nsAsyncResolveRequest::DoCallback() /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:380:30 (libxul.so+0x11923d5)
[task 2021-12-08T04:25:22.807Z] 04:25:22     INFO - GECKO(5434) |     #28 OnQueryComplete /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp:326:5 (libxul.so+0x118a9af)
[task 2021-12-08T04:25:22.807Z] 04:25:22     INFO - GECKO(5434) |     #29 non-virtual thunk to mozilla::net::nsAsyncResolveRequest::OnQueryComplete(nsresult, nsTSubstring<char> const&, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/netwerk/base/nsProtocolProxyService.cpp (libxul.so+0x118a9af)
[task 2021-12-08T04:25:22.807Z] 04:25:22     INFO - GECKO(5434) |     #30 mozilla::net::ExecuteCallback::Run() /builds/worker/checkouts/gecko/netwerk/base/nsPACMan.cpp:126:16 (libxul.so+0x11432a7)
[task 2021-12-08T04:25:22.808Z] 04:25:22     INFO - GECKO(5434) |     #31 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:468:16 (libxul.so+0xf8e487)
[task 2021-12-08T04:25:22.808Z] 04:25:22     INFO - GECKO(5434) |     #32 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:771:26 (libxul.so+0xf6984d)
[task 2021-12-08T04:25:22.809Z] 04:25:22     INFO - GECKO(5434) |     #33 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:607:15 (libxul.so+0xf67f26)
[task 2021-12-08T04:25:22.809Z] 04:25:22     INFO - GECKO(5434) |     #34 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:391:36 (libxul.so+0xf68202)
[task 2021-12-08T04:25:22.809Z] 04:25:22     INFO - GECKO(5434) |     #35 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.810Z] 04:25:22     INFO - GECKO(5434) |     #36 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xf921e7)
[task 2021-12-08T04:25:22.810Z] 04:25:22     INFO - GECKO(5434) |     #37 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1183:16 (libxul.so+0xf7c103)
[task 2021-12-08T04:25:22.811Z] 04:25:22     INFO - GECKO(5434) |     #38 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xf82e52)
[task 2021-12-08T04:25:22.811Z] 04:25:22     INFO - GECKO(5434) |     #39 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x18f29fd)
[task 2021-12-08T04:25:22.812Z] 04:25:22     INFO - GECKO(5434) |     #40 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.812Z] 04:25:22     INFO - GECKO(5434) |     #41 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.812Z] 04:25:22     INFO - GECKO(5434) |     #42 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x186cb7c)
[task 2021-12-08T04:25:22.813Z] 04:25:22     INFO - GECKO(5434) |     #43 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5028ad6)
[task 2021-12-08T04:25:22.813Z] 04:25:22     INFO - GECKO(5434) |     #44 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x6f007e8)
[task 2021-12-08T04:25:22.813Z] 04:25:22     INFO - GECKO(5434) |     #45 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5310:22 (libxul.so+0x701d32f)
[task 2021-12-08T04:25:22.814Z] 04:25:22     INFO - GECKO(5434) |     #46 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5495:8 (libxul.so+0x701e1b6)
[task 2021-12-08T04:25:22.814Z] 04:25:22     INFO - GECKO(5434) |     #47 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5554:21 (libxul.so+0x701e784)
[task 2021-12-08T04:25:22.815Z] 04:25:22     INFO - GECKO(5434) |     #48 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x7029102)
[task 2021-12-08T04:25:22.815Z] 04:25:22     INFO - GECKO(5434) |     #49 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf494)
[task 2021-12-08T04:25:22.815Z] 04:25:22     INFO - GECKO(5434) |     #50 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf494)
[task 2021-12-08T04:25:22.816Z] 04:25:22     INFO - GECKO(5434) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/dns/nsHostRecord.cpp:109:8 in nsHostRecord::SetExpiration(mozilla::TimeStamp const&, unsigned int, unsigned int)
[task 2021-12-08T04:25:22.816Z] 04:25:22     INFO - GECKO(5434) | ==================
[task 2021-12-08T04:25:22.852Z] 04:25:22     INFO - GECKO(5434) | Exiting due to channel error.
[task 2021-12-08T04:25:22.852Z] 04:25:22     INFO - GECKO(5434) | Exiting due to channel error.
[task 2021-12-08T04:25:22.860Z] 04:25:22     INFO - GECKO(5434) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=92.5013) Exiting due to channel error.
[task 2021-12-08T04:25:22.860Z] 04:25:22     INFO - GECKO(5434) | Exiting due to channel error.
[task 2021-12-08T04:25:23.930Z] 04:25:23     INFO - GECKO(5434) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=94.433) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=95.2687)
[task 2021-12-08T04:25:23.935Z] 04:25:23     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2021-12-08T04:25:23.935Z] 04:25:23     INFO - Buffered messages logged at 04:25:22
[task 2021-12-08T04:25:23.935Z] 04:25:23     INFO - TEST-PASS | dom/media/webrtc/tests/mochitests/test_peerConnection_gatherWithStun300.html | A valid string reason is expected 
[task 2021-12-08T04:25:23.935Z] 04:25:23     INFO - TEST-PASS | dom/media/webrtc/tests/mochitests/test_peerConnection_gatherWithStun300.html | Reason cannot be empty 
[task 2021-12-08T04:25:23.935Z] 04:25:23     INFO - websocket/process bridge open, starting ICE Server...
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - ICE Server: [{"urls":["stun:localhost", "stun:localhost?transport=tcp"]}, {"username":"foo","credential":"bar","turn_redirect_port":"3479","turns_redirect_port":"5350","urls": ["turn:localhost", "turn:localhost?transport=tcp" , "turns:localhost"] , "cert":"MIICdDCCAd0CAgPoMA0GCSqGSIb3DQEBBQUAMIGBMQswCQYDVQQGEwJVUzELMAkGA1UECAwCVFgxDzANBgNVBAcMBkRhbGxhczEfMB0GA1UECgwWTW96aWxsYSB0ZXN0IGljZXNlcnZlcjEfMB0GA1UECwwWTW96aWxsYSB0ZXN0IGljZXNlcnZlcjESMBAGA1UEAwwJbG9jYWxob3N0MB4XDTIxMTIwODA0MjQyMloXDTMxMTIwNjA0MjQyMlowgYExCzAJBgNVBAYTAlVTMQswCQYDVQQIDAJUWDEPMA0GA1UEBwwGRGFsbGFzMR8wHQYDVQQKDBZNb3ppbGxhIHRlc3QgaWNlc2VydmVyMR8wHQYDVQQLDBZNb3ppbGxhIHRlc3QgaWNlc2VydmVyMRIwEAYDVQQDDAlsb2NhbGhvc3QwgZ8wDQYJKoZIhvcNAQEBBQADgY0AMIGJAoGBAKYhyobnz8ZY2l/9ipK23trSPDBGfvCDNuL7YUnnkLlLzMkIg2GklyzJvElcMpUVUvyGEq95ZdnD6PZHPNXF68CGCfUo5slfpgS0/OwMzcVNfil0uk1PBdaUz8J/7xElRGSHpsCeawU5MIgrBep5AKdJuukpwTS1czTvnxI/EGwrAgMBAAEwDQYJKoZIhvcNAQEFBQADgYEATBhVHuA5cUYaqjxrhFwn9aox8ezlP41QAMuaG9yCyodz+h6dJ5ijxsCgEe14xdkS3vecD8UMTftRBZJwPakExsCPEu5i8VcHhea6wkMZDQHkBB+G3YUUaMnjTehR8o2xCT7FrMYKWQlf1CuHKgBG0tk1nYBG4rkweZmIV3qfzAQ="}]
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - DNS results for localhost: ["127.0.0.1"]
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - Running test: baselineV4Cases
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - checkSrflx redirect rule: => iceServers: [{"urls":["stun:127.0.0.1"]}]
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - TEST-FAIL | dom/media/webrtc/tests/mochitests/test_peerConnection_gatherWithStun300.html | The author of the test has indicated that flaky timeouts are expected.  Reason: WebRTC inherently depends on timeouts 
[task 2021-12-08T04:25:23.936Z] 04:25:23     INFO - Buffered messages finished
[task 2021-12-08T04:25:23.936Z] 04:25:23    ERROR - TEST-UNEXPECTED-FAIL | dom/media/webrtc/tests/mochitests/test_peerConnection_gatherWithStun300.html | application terminated with exit code -6
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - runtests.py | Application ran for: 0:01:43.998023
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - zombiecheck | Reading PID log: /tmp/tmpx3_wtuwkpidlog
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5449
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5521
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5539
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5567
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5628
[task 2021-12-08T04:25:23.937Z] 04:25:23     INFO - ==> process 5434 launched child process 5892
[task 2021-12-08T04:25:23.938Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5539
[task 2021-12-08T04:25:23.938Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5892
[task 2021-12-08T04:25:23.939Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5449
[task 2021-12-08T04:25:23.939Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5521
[task 2021-12-08T04:25:23.940Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5628
[task 2021-12-08T04:25:23.940Z] 04:25:23     INFO - zombiecheck | Checking for orphan process with PID: 5567
[task 2021-12-08T04:25:23.940Z] 04:25:23     INFO - runtests.py | Running with scheme: https
[task 2021-12-08T04:25:23.941Z] 04:25:23     INFO - runtests.py | Running with e10s: True
[task 2021-12-08T04:25:23.941Z] 04:25:23     INFO - runtests.py | Running with fission: False
[task 2021-12-08T04:25:23.941Z] 04:25:23     INFO - runtests.py | Running with cross-origin iframes: False
[task 2021-12-08T04:25:23.942Z] 04:25:23     INFO - runtests.py | Running with serviceworker_e10s: True
[task 2021-12-08T04:25:23.942Z] 04:25:23     INFO - runtests.py | Running with socketprocess_e10s: False
[task 2021-12-08T04:25:23.943Z] 04:25:23     INFO - runtests.py | Running tests: start.
```

---

## Comment 1 by continuation@gmail.com
*2021-12-08T18:29:32Z*

Looking at the stacks, maybe this is a race on nsHostRecord::mTtl, which is a uint32_t.

---

## Comment 2 by continuation@gmail.com
*2021-12-08T18:35:17Z*

It looks like bug 1743995 added a call to GetTtl without holding a lock. Valentin, could you take a look? Thanks.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2021-12-09T12:17:00Z*

Set release status flags based on info from the regressing bug 1743995

---

## Comment 4 by nhnt11@gmail.com
*2021-12-10T02:22:22Z*

Created attachment 9254686
Bug 1744900 - Make nsHostRecord::mTtl atomic. r=#necko!

---

## Comment 5 by continuation@gmail.com
*2021-12-10T20:35:53Z*

*** Bug 1745089 has been marked as a duplicate of this bug. ***

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2021-12-12T09:41:16Z*

Make nsHostRecord::mTtl atomic. r=necko-reviewers,kershaw,valentin
https://hg.mozilla.org/integration/autoland/rev/d601b640c32ad98f497977e07a0dcdc72b5c0ebd
https://hg.mozilla.org/mozilla-central/rev/d601b640c32a

---
