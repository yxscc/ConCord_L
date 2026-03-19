# Comments for MOZILLA-1648848

## Comment 0 by docfaraday@gmail.com
*2020-06-26T20:00:36Z*

Just saw this while running mochitests under TSan. WebrtcVideoConduit::AddFrameHistory and WebrtcVideoConduit::OnFrame are racing with each other. Maybe we should lock mTransportMonitor here.

 3:15.09 GECKO(2920132) ==================
 3:15.09 GECKO(2920132) WARNING: ThreadSanitizer: data race (pid=2920197)
 3:15.09 GECKO(2920132)   Read of size 8 at 0x7b10000886d0 by thread T5:
 3:15.09 GECKO(2920132)     #0 operator= /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCStatsReportBinding.cpp:506:31 (libxul.so+0x82fd7dc)
 3:15.09 GECKO(2920132)     #1 RTCVideoFrameHistoryEntryInternal /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/RTCStatsReportBinding.h:279:11 (libxul.so+0x82fd7dc)
 3:15.10 GECKO(2920132)     #2 Construct<const mozilla::dom::RTCVideoFrameHistoryEntryInternal &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:601:34 (libxul.so+0x82fd7dc)
 3:15.10 GECKO(2920132)     #3 implementation<mozilla::dom::RTCVideoFrameHistoryEntryInternal, mozilla::dom::RTCVideoFrameHistoryEntryInternal, unsigned long, unsigned long> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:634:7 (libxul.so+0x82fd7dc)
 3:15.10 GECKO(2920132)     #4 AssignRange<mozilla::dom::RTCVideoFrameHistoryEntryInternal> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:2337:5 (libxul.so+0x82fd7dc)
 3:15.10 GECKO(2920132)     #5 mozilla::dom::RTCVideoFrameHistoryEntryInternal* nsTArray_Impl<mozilla::dom::RTCVideoFrameHistoryEntryInternal, nsTArrayFallibleAllocator>::AppendElementsInternal<nsTArrayFallibleAllocator, mozilla::dom::RTCVideoFrameHistoryEntryInternal>(mozilla::dom::RTCVideoFrameHistoryEntryInternal const*, unsigned long) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:2505:3 (libxul.so+0x82fd7dc)
 3:15.10 GECKO(2920132)     #6 AppendElements<mozilla::dom::RTCVideoFrameHistoryEntryInternal, nsTArrayFallibleAllocator> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:1675:12 (libxul.so+0x8297917)
 3:15.10 GECKO(2920132)     #7 operator= /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/BindingDeclarations.h:435:18 (libxul.so+0x8297917)
 3:15.10 GECKO(2920132)     #8 mozilla::dom::RTCVideoFrameHistoryInternal::operator=(mozilla::dom::RTCVideoFrameHistoryInternal const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCStatsReportBinding.cpp:1718:12 (libxul.so+0x8297917)
 3:15.10 GECKO(2920132)     #9 RTCVideoFrameHistoryInternal /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/RTCStatsReportBinding.h:600:11 (libxul.so+0x6f60662)
 3:15.10 GECKO(2920132)     #10 Construct<const mozilla::dom::RTCVideoFrameHistoryInternal &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:601:34 (libxul.so+0x6f60662)
 3:15.10 GECKO(2920132)     #11 AppendElementInternal<nsTArrayFallibleAllocator, const mozilla::dom::RTCVideoFrameHistoryInternal &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:2546:3 (libxul.so+0x6f60662)
 3:15.10 GECKO(2920132)     #12 AppendElement<const mozilla::dom::RTCVideoFrameHistoryInternal &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsTArray.h:1714:12 (libxul.so+0x6f60662)
 3:15.10 GECKO(2920132)     #13 mozilla::WebrtcVideoConduit::AddFrameHistory(mozilla::dom::Sequence<mozilla::dom::RTCVideoFrameHistoryInternal>*) const /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:2369:22 (libxul.so+0x6f60662)
 3:15.10 GECKO(2920132)     #14 operator()<RefPtr<mozilla::VideoSessionConduit> > /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:178:18 (libxul.so+0x7003ede)
 3:15.10 GECKO(2920132)     #15 apply<(lambda at /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:177:17)> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/Maybe.h:614:7 (libxul.so+0x7003ede)
 3:15.10 GECKO(2920132)     #16 GetReceiverStats_s /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:177:11 (libxul.so+0x7003ede)
 3:15.10 GECKO(2920132)     #17 operator() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:287:15 (libxul.so+0x7003ede)
 3:15.10 GECKO(2920132)     #18 mozilla::detail::ProxyFunctionRunnable<mozilla::dom::RTCRtpReceiver::GetStatsInternal()::$_94, mozilla::MozPromise<mozilla::UniquePtr<mozilla::dom::RTCStatsCollection, mozilla::DefaultDelete<mozilla::dom::RTCStatsCollection> >, nsresult, true> >::Run() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/MozPromise.h:1564:29 (libxul.so+0x7003ede)
 3:15.10 GECKO(2920132)     #19 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5c54050)
 3:15.10 GECKO(2920132)     #20 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:504:10 (libxul.so+0x5c58c05)
 3:15.10 GECKO(2920132)     #21 mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp:1177:11 (libxul.so+0x5e17551)
 3:15.10 GECKO(2920132)     #22 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x5e18a0d)
 3:15.10 GECKO(2920132)     #23 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5c54050)
 3:15.10 GECKO(2920132)     #24 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:504:10 (libxul.so+0x5c58c05)
 3:15.10 GECKO(2920132)     #25 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x674a0ee)
 3:15.10 GECKO(2920132)     #26 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:316:10 (libxul.so+0x667c4bc)
 3:15.10 GECKO(2920132)     #27 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x667c4bc)
 3:15.10 GECKO(2920132)     #28 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:291:3 (libxul.so+0x667c4bc)
 3:15.10 GECKO(2920132)     #29 nsThread::ThreadFunc(void*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0x5c4fcc8)
 3:15.10 GECKO(2920132)     #30 _pt_root /home/bcampen/checkouts/mozilla-central/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x50be0)
 3:15.10 GECKO(2920132)   Previous write of size 8 at 0x7b10000886d0 by thread T72:
 3:15.10 GECKO(2920132)     #0 mozilla::WebrtcVideoConduit::OnFrame(webrtc::VideoFrame const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:2345:34 (libxul.so+0x6f6028e)
 3:15.10 GECKO(2920132)     #1 non-virtual thunk to mozilla::WebrtcVideoConduit::OnFrame(webrtc::VideoFrame const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp (libxul.so+0x6f60544)
 3:15.10 GECKO(2920132)     #2 OnFrame /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/video_receive_stream.cc:311:21 (libxul.so+0xbd9c870)
 3:15.10 GECKO(2920132)     #3 non-virtual thunk to webrtc::internal::VideoReceiveStream::OnFrame(webrtc::VideoFrame const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/video_receive_stream.cc (libxul.so+0xbd9c870)
 3:15.10 GECKO(2920132)     #4 webrtc::IncomingVideoStream::Dequeue() /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/common_video/incoming_video_stream.cc:75:16 (libxul.so+0xba74bfa)
 3:15.10 GECKO(2920132)     #5 webrtc::IncomingVideoStream::NewFrameTask::Run() /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/common_video/incoming_video_stream.cc:42:16 (libxul.so+0xba78164)
 3:15.10 GECKO(2920132)     #6 rtc::TaskQueue::Impl::OnWakeup(int, short, void*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/rtc_base/task_queue_libevent.cc:438:18 (libxul.so+0xbd61c6d)
 3:15.10 GECKO(2920132)     #7 event_persist_closure /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/third_party/libevent/event.c:1580:9 (libxul.so+0x66ecbc9)
 3:15.10 GECKO(2920132)     #8 event_process_active_single_queue /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/third_party/libevent/event.c:1639:4 (libxul.so+0x66ecbc9)
 3:15.10 GECKO(2920132)     #9 event_process_active /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/third_party/libevent/event.c (libxul.so+0x66d612b)
 3:15.10 GECKO(2920132)     #10 event_base_loop /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/third_party/libevent/event.c:1961:12 (libxul.so+0x66d612b)
 3:15.10 GECKO(2920132)     #11 rtc::TaskQueue::Impl::ThreadMain(void*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/rtc_base/task_queue_libevent.cc:407:5 (libxul.so+0xbd61931)
 3:15.10 GECKO(2920132)     #12 rtc::PlatformThread::Run() /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/rtc_base/platform_thread.cc:246:5 (libxul.so+0xbd50a28)
 3:15.10 GECKO(2920132)     #13 rtc::PlatformThread::StartThread(void*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/rtc_base/platform_thread.cc:162:40 (libxul.so+0xbd50652)

---

## Comment 1 by docfaraday@gmail.com
*2020-07-02T18:00:17Z*

Created attachment 9161012
Bug 1648848: Lock mTransportMonitor inside AddFrameHistory.

---

## Comment 2 by docfaraday@gmail.com
*2020-07-02T18:02:49Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=21e3dff3f3290657a772427d0b0a73da82aa842b

---

## Comment 3 by docfaraday@gmail.com
*2020-07-10T14:10:01Z*

Ping for review.

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2020-07-13T21:54:36Z*

https://hg.mozilla.org/integration/autoland/rev/3147b3075599563d56242e2a58573d5bd19d807e
https://hg.mozilla.org/mozilla-central/rev/3147b3075599

---

## Comment 5 by ryanvm@gmail.com
*2020-07-14T02:06:42Z*

AFAICT, this affects at least Fx79. Please request Beta approval on this when you get a chance. Are any older releases also affected?

---

## Comment 6 by docfaraday@gmail.com
*2020-07-14T16:17:38Z*

Comment on attachment 9161012
Bug 1648848: Lock mTransportMonitor inside AddFrameHistory.

### Beta/Release Uplift Approval Request
* **User impact if declined**: Possible threadsafety issues, difficulty running browser on TSan.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: 
* **String changes made/needed**: None

---

## Comment 7 by ryanvm@gmail.com
*2020-07-14T18:25:10Z*

Comment on attachment 9161012
Bug 1648848: Lock mTransportMonitor inside AddFrameHistory.

Approved for 79.0b8, thanks.

---

## Comment 8 by ryanvm@gmail.com
*2020-07-14T18:36:06Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/9348fb6042fc

---
