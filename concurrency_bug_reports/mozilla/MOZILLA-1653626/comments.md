# Comments for MOZILLA-1653626

## Comment 0 by docfaraday@gmail.com
*2020-07-17T16:44:12Z*

Another place where we seem to be using destroyed mutexes.

    18:33.81 GECKO(865533) ==================
    18:33.81 GECKO(865533) WARNING: ThreadSanitizer: data race (pid=865613)
    18:33.81 GECKO(865533)   Write of size 8 at 0x7b7c00194d30 by thread T5 (mutexes: read M258247862293955144, write M65719442081402048):
    18:33.82 GECKO(865533)     #0 webrtc::RTCPReceiver::HandleSenderReport(webrtc::rtcp::CommonHeader const&, webrtc::RTCPReceiver::PacketInformation*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtcp_receiver.cc:420:29 (libxul.so+0xbf878c6)
    18:33.82 GECKO(865533)     #1 webrtc::RTCPReceiver::ParseCompoundPacket(unsigned char const*, unsigned char const*, webrtc::RTCPReceiver::PacketInformation*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtcp_receiver.cc:321:9 (libxul.so+0xbf86025)
    18:33.82 GECKO(865533)     #2 webrtc::RTCPReceiver::IncomingPacket(unsigned char const*, unsigned long) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtcp_receiver.cc:151:8 (libxul.so+0xbf85d76)
    18:33.82 GECKO(865533)     #3 webrtc::ModuleRtpRtcpImpl::IncomingRtcpPacket(unsigned char const*, unsigned long) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtp_rtcp_impl.cc:285:18 (libxul.so+0xbfaecf0)
    18:33.82 GECKO(865533)     #4 webrtc::RtpVideoStreamReceiver::DeliverRtcp(unsigned char const*, unsigned long) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/rtp_video_stream_receiver.cc:559:14 (libxul.so+0xc08a062)
    18:33.82 GECKO(865533)     #5 webrtc::internal::VideoReceiveStream::DeliverRtcp(unsigned char const*, unsigned long) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/video_receive_stream.cc:161:37 (libxul.so+0xc0a3390)
    18:33.82 GECKO(865533)     #6 webrtc::internal::Call::DeliverRtcp(webrtc::MediaType, unsigned char const*, unsigned long) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/call/call.cc:1301:19 (libxul.so+0xbd29329)
    18:33.82 GECKO(865533)     #7 DeliverPacket /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/call/call.cc:1414:12 (libxul.so+0xbd29f49)
    18:33.82 GECKO(865533)     #8 non-virtual thunk to webrtc::internal::Call::DeliverPacket(webrtc::MediaType, unsigned char const*, unsigned long, webrtc::PacketTime const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/call/call.cc (libxul.so+0xbd29f49)
    18:33.82 GECKO(865533)     #9 mozilla::WebrtcVideoConduit::DeliverPacket(void const*, int) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:2001:34 (libxul.so+0x720b5f8)
    18:33.82 GECKO(865533)     #10 mozilla::WebrtcVideoConduit::ReceivedRTCPPacket(void const*, int) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:2106:7 (libxul.so+0x720bd0e)
    18:33.82 GECKO(865533)     #11 mozilla::MediaPipeline::RtcpPacketReceived(mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/mediapipeline/MediaPipeline.cpp:632:19 (libxul.so+0x72330f0)
    18:33.82 GECKO(865533)     #12 mozilla::MediaPipeline::PacketReceived(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/mediapipeline/MediaPipeline.cpp:653:7 (libxul.so+0x722f85e)
    18:33.82 GECKO(865533)     #13 void sigslot::_opaque_connection::emitter<mozilla::MediaPipeline, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&>(sigslot::_opaque_connection const*, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/mtransport/sigslot.h:339:5 (libxul.so+0x724efa6)
    18:33.82 GECKO(865533)     #14 emit<const std::__cxx11::basic_string<char> &, const mozilla::MediaPacket &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:330:5 (libxul.so+0x7258928)
    18:33.82 GECKO(865533)     #15 emit /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:562:12 (libxul.so+0x7258928)
    18:33.82 GECKO(865533)     #16 operator() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:566:35 (libxul.so+0x7258928)
    18:33.82 GECKO(865533)     #17 mozilla::MediaTransportHandler::OnPacketReceived(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/MediaTransportHandler.cpp:943:3 (libxul.so+0x7258928)
    18:33.82 GECKO(865533)     #18 mozilla::MediaTransportChild::RecvOnPacketReceived(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/MediaTransportHandlerIPC.cpp:378:10 (libxul.so+0x72640d4)
    18:33.82 GECKO(865533)     #19 mozilla::dom::PMediaTransportChild::OnMessageReceived(IPC::Message const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/ipc/ipdl/PMediaTransportChild.cpp:942:63 (libxul.so+0x6cf150c)
    18:33.82 GECKO(865533)     #20 mozilla::ipc::PBackgroundChild::OnMessageReceived(IPC::Message const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/ipc/ipdl/PBackgroundChild.cpp:6080:32 (libxul.so+0x6cc7255)
    18:33.82 GECKO(865533)     #21 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:2150:25 (libxul.so+0x69d1352)
    18:33.82 GECKO(865533)     #22 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:2074:9 (libxul.so+0x69cf46e)
    18:33.82 GECKO(865533)     #23 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:1922:3 (libxul.so+0x69d0160)
    18:33.82 GECKO(865533)     #24 mozilla::ipc::MessageChannel::MessageTask::Run() /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:1953:13 (libxul.so+0x69d08c9)
    18:33.82 GECKO(865533)     #25 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5ef7d00)
    18:33.82 GECKO(865533)     #26 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0x5efc8b5)
    18:33.82 GECKO(865533)     #27 mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp:1195:11 (libxul.so+0x609aefb)
    18:33.82 GECKO(865533)     #28 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x609c38d)
    18:33.82 GECKO(865533)     #29 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5ef7d00)
    18:33.82 GECKO(865533)     #30 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0x5efc8b5)
    18:33.82 GECKO(865533)     #31 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x69d61be)
    18:33.82 GECKO(865533)     #32 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x6909b2c)
    18:33.82 GECKO(865533)     #33 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x6909b2c)
    18:33.82 GECKO(865533)     #34 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x6909b2c)
    18:33.82 GECKO(865533)     #35 nsThread::ThreadFunc(void*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0x5ef3948)
    18:33.82 GECKO(865533)     #36 _pt_root /home/bcampen/checkouts/mozilla-central/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x50be0)
    18:33.82 GECKO(865533)   Previous read of size 8 at 0x7b7c00194d30 by main thread:
    18:33.82 GECKO(865533)     #0 webrtc::RTCPReceiver::RemoteRTCPSenderInfo(unsigned int*, unsigned int*, webrtc::NtpTime*) const /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtcp_receiver.cc:264:18 (libxul.so+0xbf873bb)
    18:33.82 GECKO(865533)     #1 webrtc::ModuleRtpRtcpImpl::RemoteRTCPSenderInfo(unsigned int*, unsigned int*, webrtc::NtpTime*) const /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtp_rtcp_impl.cc:648:25 (libxul.so+0xbfb23c7)
    18:33.82 GECKO(865533)     #2 webrtc::internal::VideoReceiveStream::GetStats() const /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/video_receive_stream.cc:260:15 (libxul.so+0xc0a4172)
    18:33.82 GECKO(865533)     #3 mozilla::WebrtcVideoConduit::PollStats() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:1140:60 (libxul.so+0x7207570)
    18:33.82 GECKO(865533)     #4 operator() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:1184:51 (libxul.so+0x72180c2)
    18:33.82 GECKO(865533)     #5 mozilla::WebrtcVideoConduit::UpdateVideoStatsTimer()::$_10::__invoke(nsITimer*, void*) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:1181:36 (libxul.so+0x72180c2)
    18:33.82 GECKO(865533)     #6 nsTimerImpl::Fire(int) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsTimerImpl.cpp:562:7 (libxul.so+0x5eecf79)
    18:33.82 GECKO(865533)     #7 nsTimerEvent::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TimerThread.cpp:251:11 (libxul.so+0x5eeca34)
    18:33.82 GECKO(865533)     #8 mozilla::RunnableTask::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:244:16 (libxul.so+0x5ee41ec)
    18:33.82 GECKO(865533)     #9 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:499:26 (libxul.so+0x5ede844)
    18:33.82 GECKO(865533)     #10 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:373:15 (libxul.so+0x5edd407)
    18:33.82 GECKO(865533)     #11 mozilla::TaskController::ProcessPendingMTTask(bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:164:36 (libxul.so+0x5edd6a4)
    18:33.82 GECKO(865533)     #12 operator() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:86:37 (libxul.so+0x5edf2c9)
    18:33.82 GECKO(865533)     #13 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_5>::Run() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:577:5 (libxul.so+0x5edf2c9)
    18:33.82 GECKO(865533)     #14 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5ef7a6d)
    18:33.82 GECKO(865533)     #15 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0x5efc8b5)
    18:33.82 GECKO(865533)     #16 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:898:22)> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:362:25 (libxul.so+0x5ef6609)
    18:33.82 GECKO(865533)     #17 nsThread::Shutdown() /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:898:3 (libxul.so+0x5ef6609)
    18:33.82 GECKO(865533)     #18 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /home/bcampen/checkouts/mozilla-central/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x971c989)
    18:33.82 GECKO(865533)     #19 mozilla::SchedulerGroup::Runnable::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/SchedulerGroup.cpp:146:20 (libxul.so+0x5edaadf)
    18:33.82 GECKO(865533)     #20 mozilla::RunnableTask::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:244:16 (libxul.so+0x5ee41ec)
    18:33.82 GECKO(865533)     #21 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:499:26 (libxul.so+0x5ede844)
    18:33.83 GECKO(865533)     #22 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:373:15 (libxul.so+0x5edd407)
    18:33.83 GECKO(865533)     #23 mozilla::TaskController::ProcessPendingMTTask(bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:164:36 (libxul.so+0x5edd6a4)
    18:33.83 GECKO(865533)     #24 operator() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:83:37 (libxul.so+0x5edf266)
    18:33.83 GECKO(865533)     #25 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_4>::Run() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:577:5 (libxul.so+0x5edf266)
    18:33.83 GECKO(865533)     #26 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5ef7a6d)
    18:33.83 GECKO(865533)     #27 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0x5efc8b5)
    18:33.83 GECKO(865533)     #28 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x69d55ea)
    18:33.83 GECKO(865533)     #29 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x69d60cb)
    18:33.83 GECKO(865533)     #30 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #31 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #32 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #33 nsBaseAppShell::Run() /home/bcampen/checkouts/mozilla-central/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0xa452855)
    18:33.83 GECKO(865533)     #34 XRE_RunAppShell() /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:913:20 (libxul.so+0xc7bf5b9)
    18:33.83 GECKO(865533)     #35 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x69d607d)
    18:33.83 GECKO(865533)     #36 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #37 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #38 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x6909b2c)
    18:33.83 GECKO(865533)     #39 XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:744:34 (libxul.so+0xc7bee69)
    18:33.83 GECKO(865533)     #40 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xc7c7b17)
    18:33.83 GECKO(865533)     #41 content_process_main /home/bcampen/checkouts/mozilla-central/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0x11271a)
    18:33.83 GECKO(865533)     #42 main /home/bcampen/checkouts/mozilla-central/browser/app/nsBrowserApp.cpp:303:18 (firefox+0x11271a)
    18:33.83 GECKO(865533)   Location is heap block of size 3120 at 0x7b7c00194400 allocated by main thread:
    18:33.83 GECKO(865533)     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:650:5 (firefox+0x9f244)
    18:33.83 GECKO(865533)     #1 moz_xmalloc /home/bcampen/checkouts/mozilla-central/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0x11418a)
    18:33.83 GECKO(865533)     #2 operator new /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0xbfad07a)
    18:33.83 GECKO(865533)     #3 webrtc::RtpRtcp::CreateRtpRtcp(webrtc::RtpRtcp::Configuration const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtp_rtcp_impl.cc:78:12 (libxul.so+0xbfad07a)
    18:33.83 GECKO(865533)     #4 CreateRtpRtcpModule /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/rtp_video_stream_receiver.cc:77:37 (libxul.so+0xc0863d9)
    18:33.83 GECKO(865533)     #5 webrtc::RtpVideoStreamReceiver::RtpVideoStreamReceiver(webrtc::Transport*, webrtc::RtcpRttStats*, webrtc::PacketRouter*, webrtc::VideoReceiveStream::Config const*, webrtc::ReceiveStatistics*, webrtc::ReceiveStatisticsProxy*, webrtc::ProcessThread*, webrtc::NackSender*, webrtc::KeyFrameRequestSender*, webrtc::video_coding::OnCompleteFrameCallback*, webrtc::VCMTiming*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/rtp_video_stream_receiver.cc:111:17 (libxul.so+0xc0863d9)
    18:33.83 GECKO(865533)     #6 webrtc::internal::VideoReceiveStream::VideoReceiveStream(webrtc::RtpStreamReceiverControllerInterface*, int, webrtc::PacketRouter*, webrtc::VideoReceiveStream::Config, webrtc::ProcessThread*, webrtc::CallStats*) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/video/video_receive_stream.cc:97:7 (libxul.so+0xc0a21d8)
    18:33.83 GECKO(865533)     #7 webrtc::internal::Call::CreateVideoReceiveStream(webrtc::VideoReceiveStream::Config) /home/bcampen/checkouts/mozilla-central/media/webrtc/trunk/webrtc/call/call.cc:808:44 (libxul.so+0xbd26492)
    18:33.83 GECKO(865533)     #8 mozilla::WebrtcVideoConduit::CreateRecvStream() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:730:22 (libxul.so+0x7204e02)
    18:33.83 GECKO(865533)     #9 mozilla::WebrtcVideoConduit::StartReceivingLocked() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:2227:34 (libxul.so+0x7206f7a)
    18:33.83 GECKO(865533)     #10 mozilla::WebrtcVideoConduit::ConfigureRecvMediaCodecs(std::vector<mozilla::UniquePtr<mozilla::VideoCodecConfig, mozilla::DefaultDelete<mozilla::VideoCodecConfig> >, std::allocator<mozilla::UniquePtr<mozilla::VideoCodecConfig, mozilla::DefaultDelete<mozilla::VideoCodecConfig> > > > const&, mozilla::RtpRtcpConfig const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/media-conduit/VideoConduit.cpp:1634:12 (libxul.so+0x720a051)
    18:33.83 GECKO(865533)     #11 mozilla::dom::RTCRtpReceiver::UpdateVideoConduit() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:441:18 (libxul.so+0x7286f5f)
    18:33.83 GECKO(865533)     #12 UpdateConduit /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/RTCRtpReceiver.cpp:384:12 (libxul.so+0x72770ef)
    18:33.83 GECKO(865533)     #13 mozilla::TransceiverImpl::UpdateConduit() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/TransceiverImpl.cpp:200:14 (libxul.so+0x72770ef)
    18:33.83 GECKO(865533)     #14 mozilla::PeerConnectionMedia::UpdateMediaPipelines() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/PeerConnectionMedia.cpp:281:32 (libxul.so+0x7279c5d)
    18:33.83 GECKO(865533)     #15 mozilla::PeerConnectionImpl::OnSetDescriptionSuccess(bool, bool) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/PeerConnectionImpl.cpp:2303:7 (libxul.so+0x7271b1a)
    18:33.83 GECKO(865533)     #16 mozilla::PeerConnectionImpl::SetLocalDescription(int, char const*) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/PeerConnectionImpl.cpp:1356:5 (libxul.so+0x7270c1d)
    18:33.83 GECKO(865533)     #17 mozilla::PeerConnectionImpl::SetLocalDescription(int, nsTSubstring<char16_t> const&, mozilla::ErrorResult&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/PeerConnectionImpl.h:249:10 (libxul.so+0x843b74f)
    18:33.83 GECKO(865533)     #18 mozilla::dom::PeerConnectionImpl_Binding::setLocalDescription(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/PeerConnectionImplBinding.cpp:236:24 (libxul.so+0x8428512)
    18:33.83 GECKO(865533)     #19 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/dom/bindings/BindingUtils.cpp:3219:13 (libxul.so+0x8fc0ccd)
    18:33.83 GECKO(865533)     #20 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc95f6e0)
    18:33.83 GECKO(865533)     #21 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0xc95f6e0)
    18:33.83 GECKO(865533)     #22 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc95484b)
    18:33.83 GECKO(865533)     #23 CallFromStack /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0xc95484b)
    18:33.83 GECKO(865533)     #24 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0xc95484b)
    18:33.83 GECKO(865533)     #25 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc947306)
    18:33.83 GECKO(865533)     #26 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.83 GECKO(865533)     #27 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.83 GECKO(865533)     #28 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.83 GECKO(865533)     #29 js::PromiseObject::create(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSObject*>, bool) /home/bcampen/checkouts/mozilla-central/js/src/builtin/Promise.cpp:2444:15 (libxul.so+0xcb636c8)
    18:33.83 GECKO(865533)     #30 PromiseConstructor(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/js/src/builtin/Promise.cpp:2365:7 (libxul.so+0xcb8e38e)
    18:33.83 GECKO(865533)     #31 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc961748)
    18:33.83 GECKO(865533)     #32 CallJSNativeConstructor /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:500:8 (libxul.so+0xc961748)
    18:33.83 GECKO(865533)     #33 InternalConstruct(JSContext*, js::AnyConstructArgs const&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:683:14 (libxul.so+0xc961748)
    18:33.83 GECKO(865533)     #34 ConstructFromStack /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:729:10 (libxul.so+0xc954997)
    18:33.83 GECKO(865533)     #35 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3322:16 (libxul.so+0xc954997)
    18:33.83 GECKO(865533)     #36 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc947306)
    18:33.83 GECKO(865533)     #37 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #38 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #39 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #40 js::jit::InvokeFunction(JSContext*, JS::Handle<JSObject*>, bool, bool, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:269:10 (libxul.so+0xd34dd20)
    18:33.84 GECKO(865533)     #41 js::jit::InvokeFromInterpreterStub(JSContext*, js::jit::InterpreterStubExitFrameLayout*) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:289:8 (libxul.so+0xd34e21f)
    18:33.84 GECKO(865533)     #42 <null> <null> (0x7f1d57530ed4)
    18:33.84 GECKO(865533)     #43 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:441:32 (libxul.so+0xc947278)
    18:33.84 GECKO(865533)     #44 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #45 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960a36)
    18:33.84 GECKO(865533)     #46 js::CallFromStack(JSContext*, JS::CallArgs const&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0xc960a36)
    18:33.84 GECKO(865533)     #47 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jit/BaselineIC.cpp:3100:10 (libxul.so+0xd28749f)
    18:33.84 GECKO(865533)     #48 <null> <null> (0x7f1d57532bc8)
    18:33.84 GECKO(865533)     #49 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3378:40 (libxul.so+0xc954fe4)
    18:33.84 GECKO(865533)     #50 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc947306)
    18:33.84 GECKO(865533)     #51 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #52 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #53 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #54 js::jit::InvokeFunction(JSContext*, JS::Handle<JSObject*>, bool, bool, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:269:10 (libxul.so+0xd34dd20)
    18:33.84 GECKO(865533)     #55 js::jit::InvokeFromInterpreterStub(JSContext*, js::jit::InterpreterStubExitFrameLayout*) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:289:8 (libxul.so+0xd34e21f)
    18:33.84 GECKO(865533)     #56 <null> <null> (0x7f1d57530ed4)
    18:33.84 GECKO(865533)     #57 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3378:40 (libxul.so+0xc954fe4)
    18:33.84 GECKO(865533)     #58 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc947306)
    18:33.84 GECKO(865533)     #59 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #60 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #61 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #62 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jsapi.cpp:2846:10 (libxul.so+0xca3ce61)
    18:33.84 GECKO(865533)     #63 mozilla::dom::RTCPeerConnectionJSImpl::SetLocalDescription(mozilla::dom::RTCSessionDescriptionInit const&, mozilla::ErrorResult&, JS::Realm*) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCPeerConnectionBinding.cpp:6656:8 (libxul.so+0x84ff2fb)
    18:33.84 GECKO(865533)     #64 SetLocalDescription /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCPeerConnectionBinding.cpp:9877:17 (libxul.so+0x856a2eb)
    18:33.84 GECKO(865533)     #65 setLocalDescription /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCPeerConnectionBinding.cpp:1981:64 (libxul.so+0x856a2eb)
    18:33.84 GECKO(865533)     #66 mozilla::dom::RTCPeerConnection_Binding::setLocalDescription_promiseWrapper(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCPeerConnectionBinding.cpp:2066:13 (libxul.so+0x856a2eb)
    18:33.84 GECKO(865533)     #67 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ConvertExceptionsToPromises>(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/dom/bindings/BindingUtils.cpp:3219:13 (libxul.so+0x8fc12c4)
    18:33.84 GECKO(865533)     #68 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc95f6e0)
    18:33.84 GECKO(865533)     #69 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0xc95f6e0)
    18:33.84 GECKO(865533)     #70 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc95484b)
    18:33.84 GECKO(865533)     #71 CallFromStack /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0xc95484b)
    18:33.84 GECKO(865533)     #72 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3332:16 (libxul.so+0xc95484b)
    18:33.84 GECKO(865533)     #73 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc947306)
    18:33.84 GECKO(865533)     #74 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #75 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #76 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #77 js::jit::InvokeFunction(JSContext*, JS::Handle<JSObject*>, bool, bool, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:269:10 (libxul.so+0xd34dd20)
    18:33.84 GECKO(865533)     #78 js::jit::InvokeFromInterpreterStub(JSContext*, js::jit::InterpreterStubExitFrameLayout*) /home/bcampen/checkouts/mozilla-central/js/src/jit/VMFunctions.cpp:289:8 (libxul.so+0xd34e21f)
    18:33.84 GECKO(865533)     #79 <null> <null> (0x7f1d57530ed4)
    18:33.84 GECKO(865533)     #80 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:441:32 (libxul.so+0xc947278)
    18:33.84 GECKO(865533)     #81 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc9600d1)
    18:33.84 GECKO(865533)     #82 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #83 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #84 Call /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.h:104:10 (libxul.so+0xcb93c2a)
    18:33.84 GECKO(865533)     #85 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/js/src/builtin/Promise.cpp:1902:10 (libxul.so+0xcb93c2a)
    18:33.84 GECKO(865533)     #86 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc95f6e0)
    18:33.84 GECKO(865533)     #87 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0xc95f6e0)
    18:33.84 GECKO(865533)     #88 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #89 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc960bc0)
    18:33.84 GECKO(865533)     #90 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jsapi.cpp:2846:10 (libxul.so+0xca3ce61)
    18:33.84 GECKO(865533)     #91 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/PromiseBinding.cpp:28:8 (libxul.so+0x84aa7c0)
    18:33.84 GECKO(865533)     #92 Call /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/PromiseBinding.h:91:12 (libxul.so+0x5df6c32)
    18:33.84 GECKO(865533)     #93 Call /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/PromiseBinding.h:104:12 (libxul.so+0x5df6c32)
    18:33.84 GECKO(865533)     #94 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /home/bcampen/checkouts/mozilla-central/xpcom/base/CycleCollectedJSContext.cpp:209:18 (libxul.so+0x5df6c32)
    18:33.84 GECKO(865533)     #95 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /home/bcampen/checkouts/mozilla-central/xpcom/base/CycleCollectedJSContext.cpp:644:17 (libxul.so+0x5ddaf69)
    18:33.84 GECKO(865533)     #96 LeaveMicroTask /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/CycleCollectedJSContext.h:203:7 (libxul.so+0x8fa2904)
    18:33.84 GECKO(865533)     #97 mozilla::dom::CallbackObject::CallSetup::~CallSetup() /home/bcampen/checkouts/mozilla-central/dom/bindings/CallbackObject.cpp:410:11 (libxul.so+0x8fa2904)
    18:33.84 GECKO(865533)     #98 mozilla::dom::PeerConnectionObserverJSImpl::OnCreateAnswerSuccess(nsTSubstring<char16_t> const&, mozilla::ErrorResult&, JS::Realm*) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/PeerConnectionObserverBinding.cpp:1896:1 (libxul.so+0x83e5847)
    18:33.84 GECKO(865533)     #99 mozilla::dom::PeerConnectionObserver::OnCreateAnswerSuccess(nsTSubstring<char16_t> const&, mozilla::ErrorResult&, JS::Realm*) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/PeerConnectionObserverBinding.cpp:2673:17 (libxul.so+0x83ea37a)
    18:33.85 GECKO(865533)     #100 operator() /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/PeerConnectionImpl.cpp:1287:24 (libxul.so+0x72ac10a)
    18:33.85 GECKO(865533)     #101 mozilla::detail::RunnableFunction<mozilla::PeerConnectionImpl::CreateAnswer()::$_77>::Run() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:577:5 (libxul.so+0x72ac10a)
    18:33.85 GECKO(865533)     #102 mozilla::RunnableTask::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:244:16 (libxul.so+0x5ee41ec)
    18:33.85 GECKO(865533)     #103 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:499:26 (libxul.so+0x5ede844)
    18:33.85 GECKO(865533)     #104 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:373:15 (libxul.so+0x5edd407)
    18:33.85 GECKO(865533)     #105 mozilla::TaskController::ProcessPendingMTTask(bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:164:36 (libxul.so+0x5edd6a4)
    18:33.85 GECKO(865533)     #106 operator() /home/bcampen/checkouts/mozilla-central/xpcom/threads/TaskController.cpp:83:37 (libxul.so+0x5edf266)
    18:33.85 GECKO(865533)     #107 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_4>::Run() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:577:5 (libxul.so+0x5edf266)
    18:33.85 GECKO(865533)     #108 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5ef7a6d)
    18:33.85 GECKO(865533)     #109 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0x5efc8b5)
    18:33.85 GECKO(865533)     #110 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x69d55ea)
    18:33.85 GECKO(865533)     #111 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x69d60cb)
    18:33.85 GECKO(865533)     #112 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #113 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #114 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #115 nsBaseAppShell::Run() /home/bcampen/checkouts/mozilla-central/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0xa452855)
    18:33.85 GECKO(865533)     #116 XRE_RunAppShell() /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:913:20 (libxul.so+0xc7bf5b9)
    18:33.85 GECKO(865533)     #117 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x69d607d)
    18:33.85 GECKO(865533)     #118 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #119 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #120 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x6909b2c)
    18:33.85 GECKO(865533)     #121 XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:744:34 (libxul.so+0xc7bee69)
    18:33.85 GECKO(865533)     #122 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xc7c7b17)
    18:33.85 GECKO(865533)     #123 content_process_main /home/bcampen/checkouts/mozilla-central/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0x11271a)
    18:33.85 GECKO(865533)     #124 main /home/bcampen/checkouts/mozilla-central/browser/app/nsBrowserApp.cpp:303:18 (firefox+0x11271a)
    18:33.85 GECKO(865533)   Mutex M258247862293955144 is already destroyed.
    18:33.85 GECKO(865533)   Mutex M65719442081402048 is already destroyed.

---

## Comment 1 by docfaraday@gmail.com
*2020-07-28T16:29:01Z*

Looks like we added this code, and we should probably also have it lock rtcp_receiver_lock_?

https://searchfox.org/mozilla-central/rev/c6676771df58c6e0098574bc6b11517acbf264cf/media/webrtc/trunk/webrtc/modules/rtp_rtcp/source/rtcp_receiver.cc#259-265

---

## Comment 2 by docfaraday@gmail.com
*2020-07-29T15:22:01Z*

Created attachment 9166846
Bug 1653626: Lock here to prevent races. r?dminor



Depends on D85294

---

## Comment 3 by ryanvm@gmail.com
*2020-08-04T02:40:51Z*

https://hg.mozilla.org/mozilla-central/rev/92b26e0e6341

Please nominate this for Beta and ESR78 approval when you get a chance.

---

## Comment 4 by docfaraday@gmail.com
*2020-08-07T14:14:40Z*

Comment on attachment 9166846
Bug 1653626: Lock here to prevent races. r?dminor

### Beta/Release Uplift Approval Request
* **User impact if declined**: Potential garbage sender report stats, which could also cause intermittent test failures.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: 
* **String changes made/needed**: none

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Potential garbage sender report stats, which could also cause intermittent test failures.
* **User impact if declined**: 
* **Fix Landed on Version**: 81
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: 
* **String or UUID changes made by this patch**: none

---

## Comment 5 by jcristau@mozilla.com
*2020-08-07T14:30:37Z*

Comment on attachment 9166846
Bug 1653626: Lock here to prevent races. r?dminor

approved for 80.0b6 and 78.2esr

---

## Comment 6 by jcristau@mozilla.com
*2020-08-07T15:12:40Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/8d4e27099e3f

---

## Comment 7 by ryanvm@gmail.com
*2020-08-07T19:49:24Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/cde5b6de9de6

---
