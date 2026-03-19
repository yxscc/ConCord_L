# Comments for MOZILLA-1648604

## Comment 0 by docfaraday@gmail.com
*2020-06-25T20:53:11Z*

Saw this in a TSan mochitest run:

 2:30.08 GECKO(2864286) ==================
 2:30.08 GECKO(2864286) WARNING: ThreadSanitizer: data race (pid=2864406)
 2:30.08 GECKO(2864286)   Atomic write of size 4 at 0x7f7d264a2bd0 by thread T5 (mutexes: write M178309278145436520, write M611217912585983616):
 2:30.08 GECKO(2864286)     #0 __tsan_atomic32_fetch_sub /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interface_atomic.cc:642:3 (firefox+0xec641)
 2:30.08 GECKO(2864286)     #1 sctp_handle_stream_reset /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_input.c:4403:2 (libxul.so+0x65dc178)
 2:30.08 GECKO(2864286)     #2 sctp_process_control /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_input.c:5602:8 (libxul.so+0x65d6a48)
 2:30.08 GECKO(2864286)     #3 sctp_common_input_processing /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_input.c:5902:10 (libxul.so+0x65d4b21)
 2:30.08 GECKO(2864286)     #4 usrsctp_conninput /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/user_socket.c:3490:2 (libxul.so+0x6649f97)
 2:30.08 GECKO(2864286)     #5 mozilla::DataChannelConnection::SctpDtlsInput(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.cpp:949:3 (libxul.so+0x66514a0)
 2:30.08 GECKO(2864286)     #6 void sigslot::_opaque_connection::emitter<mozilla::DataChannelConnection, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&>(sigslot::_opaque_connection const*, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:339:5 (libxul.so+0x6663f43)
 2:30.08 GECKO(2864286)     #7 emit<const std::__cxx11::basic_string<char> &, const mozilla::MediaPacket &> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:330:5 (libxul.so+0x6fabe08)
 2:30.08 GECKO(2864286)     #8 emit /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:562:12 (libxul.so+0x6fabe08)
 2:30.08 GECKO(2864286)     #9 operator() /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mtransport/sigslot.h:566:35 (libxul.so+0x6fabe08)
 2:30.08 GECKO(2864286)     #10 mozilla::MediaTransportHandler::OnPacketReceived(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/MediaTransportHandler.cpp:887:3 (libxul.so+0x6fabe08)
 2:30.08 GECKO(2864286)     #11 mozilla::MediaTransportChild::RecvOnPacketReceived(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&, mozilla::MediaPacket const&) /home/bcampen/checkouts/mozilla-central/media/webrtc/signaling/src/peerconnection/MediaTransportHandlerIPC.cpp:378:10 (libxul.so+0x6fb75b4)
 2:30.08 GECKO(2864286)     #12 mozilla::dom::PMediaTransportChild::OnMessageReceived(IPC::Message const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/ipc/ipdl/PMediaTransportChild.cpp:942:63 (libxul.so+0x6a5b20c)
 2:30.08 GECKO(2864286)     #13 mozilla::ipc::PBackgroundChild::OnMessageReceived(IPC::Message const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/ipc/ipdl/PBackgroundChild.cpp:6080:32 (libxul.so+0x6a2fac5)
 2:30.08 GECKO(2864286)     #14 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:2169:25 (libxul.so+0x674537a)
 2:30.08 GECKO(2864286)     #15 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:2093:9 (libxul.so+0x6743506)
 2:30.08 GECKO(2864286)     #16 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:1941:3 (libxul.so+0x67441c0)
 2:30.08 GECKO(2864286)     #17 mozilla::ipc::MessageChannel::MessageTask::Run() /home/bcampen/checkouts/mozilla-central/ipc/glue/MessageChannel.cpp:1972:13 (libxul.so+0x6744921)
 2:30.08 GECKO(2864286)     #18 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5c54050)
 2:30.08 GECKO(2864286)     #19 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:504:10 (libxul.so+0x5c58c05)
 2:30.08 GECKO(2864286)     #20 mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp:1177:11 (libxul.so+0x5e17551)
 2:30.08 GECKO(2864286)     #21 non-virtual thunk to mozilla::net::nsSocketTransportService::Run() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x5e18a0d)
 2:30.08 GECKO(2864286)     #22 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5c54050)
 2:30.08 GECKO(2864286)     #23 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:504:10 (libxul.so+0x5c58c05)
 2:30.08 GECKO(2864286)     #24 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x6749f5e)
 2:30.08 GECKO(2864286)     #25 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:316:10 (libxul.so+0x667c32c)
 2:30.08 GECKO(2864286)     #26 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x667c32c)
 2:30.08 GECKO(2864286)     #27 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:291:3 (libxul.so+0x667c32c)
 2:30.08 GECKO(2864286)     #28 nsThread::ThreadFunc(void*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0x5c4fcc8)
 2:30.09 GECKO(2864286)     #29 _pt_root /home/bcampen/checkouts/mozilla-central/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x50be0)
 2:30.09 GECKO(2864286)   Previous read of size 4 at 0x7f7d264a2bd0 by main thread (mutexes: write M404052209467920232, write M603618088214793344):
 2:30.09 GECKO(2864286)     #0 sctp_clean_up_ctl /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_output.c:7592:4 (libxul.so+0x6604adc)
 2:30.09 GECKO(2864286)     #1 sctp_med_chunk_output /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_output.c:9425:2 (libxul.so+0x65f6ef1)
 2:30.09 GECKO(2864286)     #2 sctp_chunk_output /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_output.c:10689:11 (libxul.so+0x65ef472)
 2:30.09 GECKO(2864286)     #3 sctp_setopt /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_usrreq.c:5526:4 (libxul.so+0x662e9b7)
 2:30.09 GECKO(2864286)     #4 usrsctp_setsockopt /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/user_socket.c:2326:11 (libxul.so+0x664839e)
 2:30.09 GECKO(2864286)     #5 mozilla::DataChannelConnection::SendOutgoingStreamReset() /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.cpp:2190:7 (libxul.so+0x665a6cd)
 2:30.09 GECKO(2864286)     #6 mozilla::DataChannelConnection::CloseInt(mozilla::DataChannel*) /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.cpp:3027:7 (libxul.so+0x6657520)
 2:30.09 GECKO(2864286)     #7 Close /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.cpp:2993:3 (libxul.so+0x665d8d2)
 2:30.09 GECKO(2864286)     #8 mozilla::DataChannel::Close() /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.cpp:3148:17 (libxul.so+0x665d8d2)
 2:30.09 GECKO(2864286)     #9 nsDOMDataChannel::Close() /home/bcampen/checkouts/mozilla-central/dom/base/nsDOMDataChannel.cpp:167:17 (libxul.so+0x7c89a29)
 2:30.09 GECKO(2864286)     #10 mozilla::dom::RTCDataChannel_Binding::close(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/RTCDataChannelBinding.cpp:768:24 (libxul.so+0x824a60c)
 2:30.09 GECKO(2864286)     #11 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/dom/bindings/BindingUtils.cpp:3219:13 (libxul.so+0x8cffe5d)
 2:30.09 GECKO(2864286)     #12 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc6476e0)
 2:30.09 GECKO(2864286)     #13 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0xc6476e0)
 2:30.09 GECKO(2864286)     #14 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc63c9fb)
 2:30.09 GECKO(2864286)     #15 CallFromStack /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0xc63c9fb)
 2:30.09 GECKO(2864286)     #16 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3298:16 (libxul.so+0xc63c9fb)
 2:30.09 GECKO(2864286)     #17 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc62fba6)
 2:30.09 GECKO(2864286)     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc6480d1)
 2:30.09 GECKO(2864286)     #19 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc648a36)
 2:30.09 GECKO(2864286)     #20 js::CallFromStack(JSContext*, JS::CallArgs const&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:643:10 (libxul.so+0xc648a36)
 2:30.09 GECKO(2864286)     #21 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jit/BaselineIC.cpp:2992:10 (libxul.so+0xcf6038f)
 2:30.09 GECKO(2864286)     #22 <null> <null> (0x7f7c8ac22bc8)
 2:30.09 GECKO(2864286)     #23 Interpret(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:3344:40 (libxul.so+0xc63d15a)
 2:30.09 GECKO(2864286)     #24 js::RunScript(JSContext*, js::RunState&) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:456:10 (libxul.so+0xc62fba6)
 2:30.09 GECKO(2864286)     #25 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:611:13 (libxul.so+0xc6480d1)
 2:30.09 GECKO(2864286)     #26 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc648bc0)
 2:30.09 GECKO(2864286)     #27 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc648bc0)
 2:30.09 GECKO(2864286)     #28 Call /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.h:104:10 (libxul.so+0xc87b91a)
 2:30.09 GECKO(2864286)     #29 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /home/bcampen/checkouts/mozilla-central/js/src/builtin/Promise.cpp:1902:10 (libxul.so+0xc87b91a)
 2:30.09 GECKO(2864286)     #30 CallJSNative /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:484:13 (libxul.so+0xc6476e0)
 2:30.09 GECKO(2864286)     #31 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:576:12 (libxul.so+0xc6476e0)
 2:30.09 GECKO(2864286)     #32 InternalCall /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:639:10 (libxul.so+0xc648bc0)
 2:30.09 GECKO(2864286)     #33 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /home/bcampen/checkouts/mozilla-central/js/src/vm/Interpreter.cpp:656:8 (libxul.so+0xc648bc0)
 2:30.09 GECKO(2864286)     #34 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /home/bcampen/checkouts/mozilla-central/js/src/jsapi.cpp:2846:10 (libxul.so+0xc7240d1)
 2:30.09 GECKO(2864286)     #35 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dom/bindings/PromiseBinding.cpp:28:8 (libxul.so+0x81eee40)
 2:30.09 GECKO(2864286)     #36 Call /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/PromiseBinding.h:91:12 (libxul.so+0x5b54582)
 2:30.09 GECKO(2864286)     #37 Call /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/dom/PromiseBinding.h:104:12 (libxul.so+0x5b54582)
 2:30.09 GECKO(2864286)     #38 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /home/bcampen/checkouts/mozilla-central/xpcom/base/CycleCollectedJSContext.cpp:209:18 (libxul.so+0x5b54582)
 2:30.09 GECKO(2864286)     #39 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /home/bcampen/checkouts/mozilla-central/xpcom/base/CycleCollectedJSContext.cpp:644:17 (libxul.so+0x5b38db9)
 2:30.09 GECKO(2864286)     #40 LeaveMicroTask /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/CycleCollectedJSContext.h:203:7 (libxul.so+0x90f5ceb)
 2:30.09 GECKO(2864286)     #41 ~nsAutoMicroTask /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/CycleCollectedJSContext.h:364:13 (libxul.so+0x90f5ceb)
 2:30.09 GECKO(2864286)     #42 mozilla::EventListenerManager::HandleEventSubType(mozilla::EventListenerManager::Listener*, mozilla::dom::Event*, mozilla::dom::EventTarget*) /home/bcampen/checkouts/mozilla-central/dom/events/EventListenerManager.cpp:1090:3 (libxul.so+0x90f5ceb)
 2:30.09 GECKO(2864286)     #43 mozilla::EventListenerManager::HandleEventInternal(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /home/bcampen/checkouts/mozilla-central/dom/events/EventListenerManager.cpp:1279:17 (libxul.so+0x90f67cc)
 2:30.09 GECKO(2864286)     #44 HandleEvent /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/mozilla/EventListenerManager.h:354:5 (libxul.so+0x9120e61)
 2:30.09 GECKO(2864286)     #45 mozilla::EventTargetChainItem::HandleEvent(mozilla::EventChainPostVisitor&, mozilla::ELMCreationDetector&) /home/bcampen/checkouts/mozilla-central/dom/events/EventDispatcher.cpp:355:17 (libxul.so+0x9120e61)
 2:30.09 GECKO(2864286)     #46 mozilla::EventTargetChainItem::HandleEventTargetChain(nsTArray<mozilla::EventTargetChainItem>&, mozilla::EventChainPostVisitor&, mozilla::EventDispatchingCallback*, mozilla::ELMCreationDetector&) /home/bcampen/checkouts/mozilla-central/dom/events/EventDispatcher.cpp:557:16 (libxul.so+0x90eca87)
 2:30.09 GECKO(2864286)     #47 mozilla::EventDispatcher::Dispatch(nsISupports*, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsEventStatus*, mozilla::EventDispatchingCallback*, nsTArray<mozilla::dom::EventTarget*>*) /home/bcampen/checkouts/mozilla-central/dom/events/EventDispatcher.cpp:1054:11 (libxul.so+0x90eee42)
 2:30.09 GECKO(2864286)     #48 mozilla::EventDispatcher::DispatchDOMEvent(nsISupports*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsPresContext*, nsEventStatus*) /home/bcampen/checkouts/mozilla-central/dom/events/EventDispatcher.cpp (libxul.so+0x90f087d)
 2:30.09 GECKO(2864286)     #49 mozilla::DOMEventTargetHelper::DispatchEvent(mozilla::dom::Event&, mozilla::dom::CallerType, mozilla::ErrorResult&) /home/bcampen/checkouts/mozilla-central/dom/events/DOMEventTargetHelper.cpp:145:17 (libxul.so+0x90d1807)
 2:30.09 GECKO(2864286)     #50 mozilla::dom::EventTarget::DispatchEvent(mozilla::dom::Event&, mozilla::ErrorResult&) /home/bcampen/checkouts/mozilla-central/dom/events/EventTarget.cpp:184:13 (libxul.so+0x90fd087)
 2:30.09 GECKO(2864286)     #51 nsDOMDataChannel::DoOnMessageAvailable(nsTSubstring<char> const&, bool) /home/bcampen/checkouts/mozilla-central/dom/base/nsDOMDataChannel.cpp:323:3 (libxul.so+0x7c8a88b)
 2:30.09 GECKO(2864286)     #52 OnMessageAvailable /home/bcampen/checkouts/mozilla-central/dom/base/nsDOMDataChannel.cpp:335:10 (libxul.so+0x7c8abf6)
 2:30.09 GECKO(2864286)     #53 non-virtual thunk to nsDOMDataChannel::OnMessageAvailable(nsISupports*, nsTSubstring<char> const&) /home/bcampen/checkouts/mozilla-central/dom/base/nsDOMDataChannel.cpp (libxul.so+0x7c8abf6)
 2:30.09 GECKO(2864286)     #54 mozilla::DataChannelOnMessageAvailable::Run() /home/bcampen/checkouts/mozilla-central/netwerk/sctp/datachannel/DataChannel.h:633:32 (libxul.so+0x6661ce3)
 2:30.09 GECKO(2864286)     #55 mozilla::SchedulerGroup::Runnable::Run() /home/bcampen/checkouts/mozilla-central/xpcom/threads/SchedulerGroup.cpp:146:20 (libxul.so+0x5c3769f)
 2:30.09 GECKO(2864286)     #56 nsThread::ProcessNextEvent(bool, bool*) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0x5c54050)
 2:30.09 GECKO(2864286)     #57 NS_ProcessNextEvent(nsIThread*, bool) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:504:10 (libxul.so+0x5c58c05)
 2:30.09 GECKO(2864286)     #58 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x674938a)
 2:30.09 GECKO(2864286)     #59 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x6749e6b)
 2:30.09 GECKO(2864286)     #60 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:316:10 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #61 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #62 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:291:3 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #63 nsBaseAppShell::Run() /home/bcampen/checkouts/mozilla-central/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0xa16c955)
 2:30.10 GECKO(2864286)     #64 XRE_RunAppShell() /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:913:20 (libxul.so+0xc4ab699)
 2:30.10 GECKO(2864286)     #65 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /home/bcampen/checkouts/mozilla-central/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x6749e1d)
 2:30.10 GECKO(2864286)     #66 RunInternal /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:316:10 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #67 RunHandler /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #68 MessageLoop::Run() /home/bcampen/checkouts/mozilla-central/ipc/chromium/src/base/message_loop.cc:291:3 (libxul.so+0x667c32c)
 2:30.10 GECKO(2864286)     #69 XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:744:34 (libxul.so+0xc4aaf49)
 2:30.10 GECKO(2864286)     #70 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xc4b3c17)
 2:30.10 GECKO(2864286)     #71 content_process_main /home/bcampen/checkouts/mozilla-central/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0x11171a)
 2:30.10 GECKO(2864286)     #72 main /home/bcampen/checkouts/mozilla-central/browser/app/nsBrowserApp.cpp:303:18 (firefox+0x11171a)
 2:30.10 GECKO(2864286)   Location is global 'system_base_info' of size 1824 at 0x7f7d264a2a30 (libxul.so+0x00000fe94bd0)
 2:30.10 GECKO(2864286)   Mutex M178309278145436520 is already destroyed.
 2:30.10 GECKO(2864286)   Mutex M611217912585983616 is already destroyed.
 2:30.10 GECKO(2864286)   Mutex M404052209467920232 is already destroyed.
 2:30.10 GECKO(2864286)   Mutex M603618088214793344 is already destroyed.
 2:30.10 GECKO(2864286)   Thread T5 'Socket Thread' (tid=2864415, running) created by main thread at:
 2:30.10 GECKO(2864286)     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (firefox+0x9fb2b)
 2:30.10 GECKO(2864286)     #1 _PR_CreateThread /home/bcampen/checkouts/mozilla-central/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x47831)
 2:30.10 GECKO(2864286)     #2 PR_CreateThread /home/bcampen/checkouts/mozilla-central/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3be67)
 2:30.10 GECKO(2864286)     #3 nsThread::Init(nsTSubstring<char> const&) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThread.cpp:659:8 (libxul.so+0x5c51596)
 2:30.10 GECKO(2864286)     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadManager.cpp:623:12 (libxul.so+0x5c5831e)
 2:30.10 GECKO(2864286)     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /home/bcampen/checkouts/mozilla-central/xpcom/threads/nsThreadUtils.cpp:160:57 (libxul.so+0x5c5e9b7)
 2:30.10 GECKO(2864286)     #6 NS_NewNamedThread<14> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsThreadUtils.h:83:10 (libxul.so+0x5e15f0d)
 2:30.10 GECKO(2864286)     #7 mozilla::net::nsSocketTransportService::Init() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsSocketTransportService2.cpp:767:7 (libxul.so+0x5e15f0d)
 2:30.10 GECKO(2864286)     #8 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/xpcom/components/StaticComponents.cpp:10491:7 (libxul.so+0x5c1607b)
 2:30.10 GECKO(2864286)     #9 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/xpcom/components/StaticComponents.cpp:11495:10 (libxul.so+0x5c129c2)
 2:30.10 GECKO(2864286)     #10 CreateInstance /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0x5c295d2)
 2:30.10 GECKO(2864286)     #11 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0x5c295d2)
 2:30.10 GECKO(2864286)     #12 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0x5c245ad)
 2:30.10 GECKO(2864286)     #13 CallGetService /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0x5c2d34e)
 2:30.10 GECKO(2864286)     #14 nsGetServiceByContractIDWithError::operator()(nsID const&, void**) const /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManagerUtils.cpp:253:21 (libxul.so+0x5c2d34e)
 2:30.10 GECKO(2864286)     #15 nsCOMPtr_base::assign_from_gs_contractid_with_error(nsGetServiceByContractIDWithError const&, nsID const&) /home/bcampen/checkouts/mozilla-central/xpcom/base/nsCOMPtr.cpp:91:7 (libxul.so+0x5b5ea1a)
 2:30.10 GECKO(2864286)     #16 operator= /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsCOMPtr.h:762:5 (libxul.so+0x5db69a6)
 2:30.10 GECKO(2864286)     #17 InitializeSocketTransportService /home/bcampen/checkouts/mozilla-central/netwerk/base/nsIOService.cpp:425:29 (libxul.so+0x5db69a6)
 2:30.10 GECKO(2864286)     #18 mozilla::net::nsIOService::SetOffline(bool) /home/bcampen/checkouts/mozilla-central/netwerk/base/nsIOService.cpp:1297:7 (libxul.so+0x5db69a6)
 2:30.10 GECKO(2864286)     #19 mozilla::net::nsIOService::Init() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsIOService.cpp:308:3 (libxul.so+0x5db5b2f)
 2:30.10 GECKO(2864286)     #20 mozilla::net::nsIOService::GetInstance() /home/bcampen/checkouts/mozilla-central/netwerk/base/nsIOService.cpp:482:9 (libxul.so+0x5db7905)
 2:30.10 GECKO(2864286)     #21 mozilla::xpcom::CreateInstanceImpl(mozilla::xpcom::ModuleID, nsISupports*, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/xpcom/components/StaticComponents.cpp:9929:48 (libxul.so+0x5c152d0)
 2:30.10 GECKO(2864286)     #22 mozilla::xpcom::StaticModule::CreateInstance(nsISupports*, nsID const&, void**) const /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/xpcom/components/StaticComponents.cpp:11495:10 (libxul.so+0x5c129c2)
 2:30.10 GECKO(2864286)     #23 CreateInstance /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:219:46 (libxul.so+0x5c295d2)
 2:30.10 GECKO(2864286)     #24 nsComponentManagerImpl::GetServiceLocked((anonymous namespace)::MutexLock&, (anonymous namespace)::EntryWrapper&, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:1372:17 (libxul.so+0x5c295d2)
 2:30.10 GECKO(2864286)     #25 nsComponentManagerImpl::GetServiceByContractID(char const*, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:1559:10 (libxul.so+0x5c245ad)
 2:30.10 GECKO(2864286)     #26 CallGetService(char const*, nsID const&, void**) /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManagerUtils.cpp:61:43 (libxul.so+0x5c2cc71)
 2:30.10 GECKO(2864286)     #27 CallGetService<nsIIOService> /home/bcampen/checkouts/mozilla-central/objdir-ff-tsan/dist/include/nsServiceManagerUtils.h:72:10 (libxul.so+0x7194213)
 2:30.10 GECKO(2864286)     #28 nsScriptSecurityManager::Init() /home/bcampen/checkouts/mozilla-central/caps/nsScriptSecurityManager.cpp:1374:17 (libxul.so+0x7194213)
 2:30.10 GECKO(2864286)     #29 nsScriptSecurityManager::InitStatics() /home/bcampen/checkouts/mozilla-central/caps/nsScriptSecurityManager.cpp:1435:28 (libxul.so+0x7194ac3)
 2:30.10 GECKO(2864286)     #30 nsXPConnect::InitStatics() /home/bcampen/checkouts/mozilla-central/js/xpconnect/src/nsXPConnect.cpp:153:3 (libxul.so+0x6e8d198)
 2:30.10 GECKO(2864286)     #31 xpcModuleCtor() /home/bcampen/checkouts/mozilla-central/js/xpconnect/src/XPCModule.cpp:11:3 (libxul.so+0x6e5f081)
 2:30.10 GECKO(2864286)     #32 nsLayoutModuleInitialize() /home/bcampen/checkouts/mozilla-central/layout/build/nsLayoutModule.cpp:108:7 (libxul.so+0xa99115b)
 2:30.10 GECKO(2864286)     #33 nsComponentManagerImpl::Init() /home/bcampen/checkouts/mozilla-central/xpcom/components/nsComponentManager.cpp:482:5 (libxul.so+0x5c251b7)
 2:30.10 GECKO(2864286)     #34 NS_InitXPCOM /home/bcampen/checkouts/mozilla-central/xpcom/build/XPCOMInit.cpp:447:51 (libxul.so+0x5c8fd4b)
 2:30.10 GECKO(2864286)     #35 XRE_InitEmbedding2(nsIFile*, nsIFile*, nsIDirectoryServiceProvider*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:197:8 (libxul.so+0xc4aa688)
 2:30.10 GECKO(2864286)     #36 mozilla::ipc::ScopedXREEmbed::Start() /home/bcampen/checkouts/mozilla-central/ipc/glue/ScopedXREEmbed.cpp (libxul.so+0x6756f3d)
 2:30.10 GECKO(2864286)     #37 mozilla::dom::ContentProcess::Init(int, char**) /home/bcampen/checkouts/mozilla-central/dom/ipc/ContentProcess.cpp:181:13 (libxul.so+0x9cf080c)
 2:30.10 GECKO(2864286)     #38 XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/nsEmbedFunctions.cpp:710:21 (libxul.so+0xc4aaf1a)
 2:30.10 GECKO(2864286)     #39 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /home/bcampen/checkouts/mozilla-central/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xc4b3c17)
 2:30.10 GECKO(2864286)     #40 content_process_main /home/bcampen/checkouts/mozilla-central/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0x11171a)
 2:30.10 GECKO(2864286)     #41 main /home/bcampen/checkouts/mozilla-central/browser/app/nsBrowserApp.cpp:303:18 (firefox+0x11171a)
 2:30.10 GECKO(2864286) SUMMARY: ThreadSanitizer: data race /home/bcampen/checkouts/mozilla-central/netwerk/sctp/src/netinet/sctp_input.c:4403:2 in sctp_handle_stream_reset

Not sure if this is a case where usrsctp has not provided the expected threadsafety guarantees, but we may want to move toward using usrsctp only from STS.

---

## Comment 1 by tuexen@fh-muenster.de
*2020-06-26T14:28:44Z*

The race is reported between [sctp_input.c:4403](https://hg.mozilla.org/mozilla-central/file/tip/netwerk/sctp/src/netinet/sctp_input.c#l4403) which is calling `sctp_alloc_a_chunk()` being defined in [sctp_var.h:171](https://hg.mozilla.org/mozilla-central/file/tip/netwerk/sctp/src/netinet/sctp_var.h#l171) and [sctp_output.c:7592](https://hg.mozilla.org/mozilla-central/file/tip/netwerk/sctp/src/netinet/sctp_output.c#l7592) which is calling `sctp_free_a_chunk()` being defined in [sctp_var.h:145](https://hg.mozilla.org/mozilla-central/file/tip/netwerk/sctp/src/netinet/sctp_var.h#l145).

I'm not spotting anything critical here. Can you specify what exactly is going wrong?

[Issue 482](https://github.com/sctplab/usrsctp/issues/482) reports a similar issue about using `sctp_free_a_chunk()`. Not sure if this is the same.

---

## Comment 2 by docfaraday@gmail.com
*2020-06-26T14:49:52Z*

This is a TSan error, so we don't get to see any "real" effects of the race. It might be benign, or it might not. We could spend the time to try to show that it is benign, or we could just fix it. Not sure which of those is more work.

---

## Comment 3 by tuexen@fh-muenster.de
*2020-06-26T15:17:30Z*

I don't know what this report is about. So I can't fix anything. If you have a suggestion, I'm open for discussion.

Regarding [https://github.com/sctplab/usrsctp/issues/482](Issue 482): it is harmless, but I also don't know how to silence the TSan, since reading is atomic as I know. Not sure what I can do.

---

## Comment 4 by docfaraday@gmail.com
*2020-06-26T16:29:45Z*

This looks like another manifestation of [Issue 482](https://github.com/sctplab/usrsctp/issues/482) to me.

---

## Comment 5 by tuexen@fh-muenster.de
*2020-06-26T16:36:47Z*

OK. Let see what can be done. Will fix real bugs first...

---

## Comment 6 by docfaraday@gmail.com
*2020-06-26T16:37:47Z*

Essentially, the race boils down to the fact that the comparison between ipi_free_chunks and sctp_system_free_resc_limit [here](https://searchfox.org/mozilla-central/rev/8118a1f3390b232e70497770d372de062e44dd5f/netwerk/sctp/src/netinet/sctp_var.h#157) can race with the decrement [here](https://searchfox.org/mozilla-central/rev/8118a1f3390b232e70497770d372de062e44dd5f/netwerk/sctp/src/netinet/sctp_var.h#182) or the increment [here](https://searchfox.org/mozilla-central/rev/8118a1f3390b232e70497770d372de062e44dd5f/netwerk/sctp/src/netinet/sctp_var.h#163). This makes the sctp_system_free_resc_limit a little bit loose, but there is likely not much harm done.

---

## Comment 7 by tuexen@fh-muenster.de
*2020-06-26T16:46:19Z*

It doesn't harm. And if you want to be perfectly correct, you would make the counting of list elements and the actual insert/delete together atomic. But that operation does cost you something and gains you a correctness you don't need. You just don't want to get the list of cached items too long...

---

## Comment 8 by docfaraday@gmail.com
*2020-06-26T16:48:39Z*

I guess one could use atomic_fetchadd_int(&SCTP_BASE_INFO(ipi_free_chunks), 1) before doing the comparison, and then if the comparison fails do atomic_subtract_int and free the chunk instead of putting it back in the pool. That would be slightly less efficient, but I do not know if that would be detectable in practice.

---

## Comment 9 by tuexen@fh-muenster.de
*2020-06-26T16:57:10Z*

I'm pretty sure people would not like such a work around when committing this to FreeBSD... So it would need to be usrsctp only. All feedback I got there was that performance is not a goal. The throughput should actually be not high to make sure not to interfere with media channels. That is why some parameter setting are much smaller than for the kernel stack... I just don't like having too much platform specific code. Testing the same code on different platforms and environments helps to find bugs...

---

## Comment 10 by docfaraday@gmail.com
*2020-06-26T19:05:59Z*

I bet simply doing a atomic_fetchadd_int with 0 would keep TSan happy. Let me try that.

---

## Comment 11 by docfaraday@gmail.com
*2020-06-26T19:37:19Z*

Yeah, that seems to do the trick. This is just a case of doing a non-atomic read; the particulars of when you can assume a read is truly atomic are complex enough that it is safer not to make any assumptions.

---

## Comment 12 by tuexen@fh-muenster.de
*2020-06-26T20:14:33Z*

But don't you really suggest to change every read of a variable we increment/decrement atomically by using this dance? That is a substantial change...

---

## Comment 13 by docfaraday@gmail.com
*2020-06-26T20:46:45Z*

On the one hand, this would make it much easier for projects that use usrsctp to run TSan, which will not only help make a lot of software more secure (including usrsctp), but will also make usrsctp more useful.

On the other hand, there could be a performance impact. The question is, is this performance impact measurable? If there _is_ a measurable performance impact from using atomic_fetchadd_int instead of the simple read, then the approach from comment 8 would probably avoid that problem (since I would expect that most of the time we would free into the pool).

---

## Comment 14 by tuexen@fh-muenster.de
*2020-06-26T21:43:43Z*

As I said earlier: I'm surprised that you consider performance. When talking to browser vendors in the beginning, there was a cleat statement that they do NOT care about performance and also not about throughput. That is where the userland stack went.
The people who ported the SCTP stack to userland originally considered performance important. That is why you will still find code (#ifdefed out) which uses special memory allocators and so on. I took all of that out for easier portability. Now the stack uses malloc and copies packets around. We don't do this when running in kernel land. I consider performance (CPU load and high throughput) there important.

Is there a way to tell TSan that this race is OK?

We also use several static code analyzers. At some point of time addressing their issues doesn't really help since there are a lot of false positive and if you silence them for one, another comes up and complains about that. That is why I decided to address any real issue, but not silence specific analyzers. Over the time they became better and (at least some) have to option to tell them this something is a false positive.

---

## Comment 15 by docfaraday@gmail.com
*2020-06-26T22:28:41Z*

There seem to be functions you can use to give runtime hints to TSan in the code (AnnotateBenignRace looks like a possibility). You can also use a blacklist (compile time) or suppression (runtime) file, but those work on the function level, and this race is happening in a macro, making it pretty hard to target this particular race.

---

## Comment 16 by docfaraday@gmail.com
*2020-06-26T22:30:19Z*

If nobody who uses usrsctp is particularly concerned about the performance here, what's the downside of simply fixing the race?

---

## Comment 17 by tuexen@fh-muenster.de
*2020-06-27T09:29:30Z*

(In reply to Byron Campen [:bwc] from comment #15)
> There seem to be functions you can use to give runtime hints to TSan in the code (AnnotateBenignRace looks like a possibility). You can also use a blacklist (compile time) or suppression (runtime) file, but those work on the function level, and this race is happening in a macro, making it pretty hard to target this particular race.

So would if help if I change the macro to an inline static function?

---

## Comment 18 by tuexen@fh-muenster.de
*2020-06-27T09:32:25Z*

(In reply to Byron Campen [:bwc] from comment #16)
> If nobody who uses usrsctp is particularly concerned about the performance here, what's the downside of simply fixing the race?

The stack is the FreeBSD kernel stack with some glue code to run in userland. I took out the performance optimisations in the glue code (that is where the mbuf system gets emulated, the packet is copied for sending and receiving, and so on). The code you are referring to is in the shared code, which also runs in FreeBSD. Any change here also goes into FreeBSD. Does that make things clearer?

---

## Comment 19 by docfaraday@gmail.com
*2020-07-15T17:39:16Z*

(In reply to Michael Tüxen from comment #17)
> (In reply to Byron Campen [:bwc] from comment #15)
> > There seem to be functions you can use to give runtime hints to TSan in the code (AnnotateBenignRace looks like a possibility). You can also use a blacklist (compile time) or suppression (runtime) file, but those work on the function level, and this race is happening in a macro, making it pretty hard to target this particular race.
> 
> So would if help if I change the macro to an inline static function?

Yes, this would help tremendously!

---

## Comment 20 by docfaraday@gmail.com
*2020-07-17T15:10:45Z*

*** Bug 1653599 has been marked as a duplicate of this bug. ***

---

## Comment 21 by docfaraday@gmail.com
*2020-07-21T14:53:37Z*

Created attachment 9165073
Bug 1648604: Suppress benign race in libusrsctp's system_base_info. r?decoder

---

## Comment 22 by choller@mozilla.com
*2020-07-21T15:00:44Z*

(In reply to Michael Tüxen from comment #14)
> Is there a way to tell TSan that this race is OK?
> 
> We also use several static code analyzers. At some point of time addressing their issues doesn't really help since there are a lot of false positive and if you silence them for one, another comes up and complains about that. That is why I decided to address any real issue, but not silence specific analyzers. Over the time they became better and (at least some) have to option to tell them this something is a false positive.


I've r+'ed the attached patch to suppress the issue for now, assuming it is benign. Please be aware though that this is *not* a false positive. The code exhibits undefined behavior and this is what the analyzer detects here. Undefined behavior can lead to all sorts of different-to-detect defects, especially if compiler-optimizations and platform-specific things come into play.

---

## Comment 23 by pulsebot@bmo.tld
*2020-07-22T15:31:11Z*

Pushed by bcampen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/cbebb2f9e93f
Suppress benign race in libusrsctp's system_base_info. r=decoder

---

## Comment 24 by abutkovits@mozilla.com
*2020-07-22T21:59:45Z*

https://hg.mozilla.org/mozilla-central/rev/cbebb2f9e93f

---
