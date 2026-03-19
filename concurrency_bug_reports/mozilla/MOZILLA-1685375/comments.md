# Comments for MOZILLA-1685375

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-01-06T18:50:34Z*

**Filed by:** csabou [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=325995640&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/UNWhVk8WQVy0G7O3j7tq1A/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-01-06T17:15:09.251Z] 17:15:09     INFO - TEST-OK | dom/media/webrtc/tests/mochitests/test_peerConnection_captureStream_canvas_2d_noSSRC.html | took 4164ms
[task 2021-01-06T17:15:09.352Z] 17:15:09     INFO - GECKO(1583) | JavaScript error: resource://gre/actors/PictureInPictureChild.jsm, line 569: TypeError: can't access property "removeEventListener", this.contentWindow is null
[task 2021-01-06T17:15:09.389Z] 17:15:09     INFO - TEST-START | dom/media/webrtc/tests/mochitests/test_peerConnection_captureStream_canvas_webgl.html
[task 2021-01-06T17:15:09.942Z] 17:15:09     INFO - GECKO(1583) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2021-01-06T17:15:09.942Z] 17:15:09     INFO - GECKO(1583) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2021-01-06T17:15:10.124Z] 17:15:10     INFO - GECKO(1583) | Timecard created 1609953306.219706
[task 2021-01-06T17:15:10.125Z] 17:15:10     INFO - GECKO(1583) |  Timestamp   | Delta       | Event                          | File                         | Function
[task 2021-01-06T17:15:10.126Z] 17:15:10     INFO - GECKO(1583) | ======================================================================================================================
[task 2021-01-06T17:15:10.126Z] 17:15:10     INFO - GECKO(1583) |     0.000194 |    0.000194 | Constructor Completed          | PeerConnectionImpl.cpp:326   | PeerConnectionImpl
[task 2021-01-06T17:15:10.127Z] 17:15:10     INFO - GECKO(1583) |     0.002556 |    0.002362 | Initializing PC Ctx            | PeerConnectionImpl.cpp:444   | Initialize
[task 2021-01-06T17:15:10.127Z] 17:15:10     INFO - GECKO(1583) |     0.355400 |    0.352844 | Create Offer                   | PeerConnectionImpl.cpp:1206  | CreateOffer
[task 2021-01-06T17:15:10.127Z] 17:15:10     INFO - GECKO(1583) |     0.427142 |    0.071742 | Set Local Description          | PeerConnectionImpl.cpp:1275  | SetLocalDescription
[task 2021-01-06T17:15:10.128Z] 17:15:10     INFO - GECKO(1583) |     0.769893 |    0.342751 | Ice gathering state: gathering | PeerConnectionImpl.cpp:2517  | IceGatheringStateChange
[task 2021-01-06T17:15:10.128Z] 17:15:10     INFO - GECKO(1583) |     0.837091 |    0.067198 | Ice gathering state: complete  | PeerConnectionImpl.cpp:2520  | IceGatheringStateChange
[task 2021-01-06T17:15:10.128Z] 17:15:10     INFO - GECKO(1583) |     0.972304 |    0.135213 | Set Remote Description         | PeerConnectionImpl.cpp:1375  | SetRemoteDescription
[task 2021-01-06T17:15:10.128Z] 17:15:10     INFO - GECKO(1583) |     1.037064 |    0.064760 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.129Z] 17:15:10     INFO - GECKO(1583) |     1.087689 |    0.050625 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.089602 |    0.001913 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.093307 |    0.003705 | Ice state: checking            | PeerConnectionImpl.cpp:2461  | IceConnectionStateChange
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.094298 |    0.000991 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.096027 |    0.001729 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.109774 |    0.013747 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.131Z] 17:15:10     INFO - GECKO(1583) |     1.112363 |    0.002589 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.132Z] 17:15:10     INFO - GECKO(1583) |     1.114053 |    0.001690 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.132Z] 17:15:10     INFO - GECKO(1583) |     1.114138 |    0.000085 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.132Z] 17:15:10     INFO - GECKO(1583) |     1.114388 |    0.000250 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.134Z] 17:15:10     INFO - GECKO(1583) |     1.114443 |    0.000055 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.135Z] 17:15:10     INFO - GECKO(1583) |     1.116507 |    0.002064 | Ice state: connected           | PeerConnectionImpl.cpp:2464  | IceConnectionStateChange
[task 2021-01-06T17:15:10.135Z] 17:15:10     INFO - GECKO(1583) |     1.117797 |    0.001290 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.135Z] 17:15:10     INFO - GECKO(1583) |     1.119710 |    0.001913 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.135Z] 17:15:10     INFO - GECKO(1583) |     3.899474 |    2.779764 | Destructor Invoked             | PeerConnectionImpl.cpp:335   | ~PeerConnectionImpl
[task 2021-01-06T17:15:10.136Z] 17:15:10     INFO - GECKO(1583) | [Child 1655: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:360: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {4fc16003-8e70-4f91-9720-b4f0e63ccb01}
[task 2021-01-06T17:15:10.136Z] 17:15:10     INFO - GECKO(1583) | Timecard created 1609953306.233142
[task 2021-01-06T17:15:10.137Z] 17:15:10     INFO - GECKO(1583) |  Timestamp   | Delta       | Event                          | File                         | Function
[task 2021-01-06T17:15:10.138Z] 17:15:10     INFO - GECKO(1583) | ======================================================================================================================
[task 2021-01-06T17:15:10.138Z] 17:15:10     INFO - GECKO(1583) |     0.000184 |    0.000184 | Constructor Completed          | PeerConnectionImpl.cpp:326   | PeerConnectionImpl
[task 2021-01-06T17:15:10.139Z] 17:15:10     INFO - GECKO(1583) |     0.002629 |    0.002445 | Initializing PC Ctx            | PeerConnectionImpl.cpp:444   | Initialize
[task 2021-01-06T17:15:10.140Z] 17:15:10     INFO - GECKO(1583) |     0.491054 |    0.488425 | Set Remote Description         | PeerConnectionImpl.cpp:1375  | SetRemoteDescription
[task 2021-01-06T17:15:10.140Z] 17:15:10     INFO - GECKO(1583) |     0.703163 |    0.212109 | Create Answer                  | PeerConnectionImpl.cpp:1237  | CreateAnswer
[task 2021-01-06T17:15:10.141Z] 17:15:10     INFO - GECKO(1583) |     0.854512 |    0.151349 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.142Z] 17:15:10     INFO - GECKO(1583) |     0.902216 |    0.047704 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.143Z] 17:15:10     INFO - GECKO(1583) |     0.906123 |    0.003907 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.143Z] 17:15:10     INFO - GECKO(1583) |     0.908394 |    0.002271 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.143Z] 17:15:10     INFO - GECKO(1583) |     0.911187 |    0.002793 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.146Z] 17:15:10     INFO - GECKO(1583) |     0.914083 |    0.002896 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.146Z] 17:15:10     INFO - GECKO(1583) |     0.916890 |    0.002807 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.146Z] 17:15:10     INFO - GECKO(1583) |     0.920426 |    0.003536 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.147Z] 17:15:10     INFO - GECKO(1583) |     0.922400 |    0.001974 | Add Ice Candidate              | PeerConnectionImpl.cpp:1523  | AddIceCandidate
[task 2021-01-06T17:15:10.147Z] 17:15:10     INFO - GECKO(1583) |     0.924611 |    0.002211 | Set Local Description          | PeerConnectionImpl.cpp:1275  | SetLocalDescription
[task 2021-01-06T17:15:10.147Z] 17:15:10     INFO - GECKO(1583) |     0.980981 |    0.056370 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.148Z] 17:15:10     INFO - GECKO(1583) |     0.981129 |    0.000148 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.148Z] 17:15:10     INFO - GECKO(1583) |     0.981277 |    0.000148 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.148Z] 17:15:10     INFO - GECKO(1583) |     0.981399 |    0.000122 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.148Z] 17:15:10     INFO - GECKO(1583) |     0.981532 |    0.000133 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.148Z] 17:15:10     INFO - GECKO(1583) |     0.981653 |    0.000121 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.149Z] 17:15:10     INFO - GECKO(1583) |     0.981782 |    0.000129 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.149Z] 17:15:10     INFO - GECKO(1583) |     0.981910 |    0.000128 | Look up mDNS name              | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.149Z] 17:15:10     INFO - GECKO(1583) |     0.982175 |    0.000265 | Ice gathering state: gathering | PeerConnectionImpl.cpp:2517  | IceGatheringStateChange
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.008191 |    0.026016 | Ice gathering state: complete  | PeerConnectionImpl.cpp:2520  | IceGatheringStateChange
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.061765 |    0.053574 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.061856 |    0.000091 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.061926 |    0.000070 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.061987 |    0.000061 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.151Z] 17:15:10     INFO - GECKO(1583) |     1.062287 |    0.000300 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.152Z] 17:15:10     INFO - GECKO(1583) |     1.062340 |    0.000053 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.152Z] 17:15:10     INFO - GECKO(1583) |     1.062386 |    0.000046 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.152Z] 17:15:10     INFO - GECKO(1583) |     1.062433 |    0.000047 | Done looking up mDNS name      | PeerConnectionImpl.cpp:1811  | StampTimecard
[task 2021-01-06T17:15:10.152Z] 17:15:10     INFO - GECKO(1583) |     1.078506 |    0.016073 | Ice state: checking            | PeerConnectionImpl.cpp:2461  | IceConnectionStateChange
[task 2021-01-06T17:15:10.553Z] 17:15:10     INFO - GECKO(1583) | [Child 1655: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:325: PeerConnectionImpl: PeerConnectionImpl constructor for
[task 2021-01-06T17:15:10.554Z] 17:15:10     INFO - GECKO(1583) | [Parent 1583: Socket Thread]: D/mtransport NrIceCtx static call to find local stun addresses
[task 2021-01-06T17:15:11.120Z] 17:15:11     INFO - GECKO(1583) | ==================
[task 2021-01-06T17:15:11.120Z] 17:15:11     INFO - GECKO(1583) | WARNING: ThreadSanitizer: data race (pid=1583)
[task 2021-01-06T17:15:11.120Z] 17:15:11     INFO - GECKO(1583) |   Read of size 8 at 0x7f5c3d1bac28 by main thread:
[task 2021-01-06T17:15:11.121Z] 17:15:11     INFO - GECKO(1583) |     #0 mozilla::ScopedXErrorHandler::ScopedXErrorHandler(bool) /builds/worker/checkouts/gecko/gfx/src/X11Util.cpp:62:19 (libxul.so+0x1d6459f)
[task 2021-01-06T17:15:11.122Z] 17:15:11     INFO - GECKO(1583) |     #1 GetWindowManagerName /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:1928:25 (libxul.so+0x4afe001)
[task 2021-01-06T17:15:11.122Z] 17:15:11     INFO - GECKO(1583) |     #2 WorkspaceManagementDisabled /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:1981:9 (libxul.so+0x4afe001)
[task 2021-01-06T17:15:11.122Z] 17:15:11     INFO - GECKO(1583) |     #3 nsWindow::GetWorkspaceID(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:2006:7 (libxul.so+0x4afe001)
[task 2021-01-06T17:15:11.122Z] 17:15:11     INFO - GECKO(1583) |     #4 nsGlobalWindowInner::GetWorkspaceID(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:6887:20 (libxul.so+0x23c4879)
[task 2021-01-06T17:15:11.131Z] 17:15:11     INFO - GECKO(1583) |     #5 mozilla::dom::Window_Binding::getWorkspaceID(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/WindowBinding.cpp:8141:24 (libxul.so+0x3003853)
[task 2021-01-06T17:15:11.131Z] 17:15:11     INFO - GECKO(1583) |     #6 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::MaybeCrossOriginObjectThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3231:13 (libxul.so+0x34823d6)
[task 2021-01-06T17:15:11.131Z] 17:15:11     INFO - GECKO(1583) |     #7 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:503:13 (libxul.so+0x6844059)
[task 2021-01-06T17:15:11.131Z] 17:15:11     INFO - GECKO(1583) |     #8 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:594:12 (libxul.so+0x6844059)
[task 2021-01-06T17:15:11.131Z] 17:15:11     INFO - GECKO(1583) |     #9 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x683962e)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #10 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:651:10 (libxul.so+0x683962e)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #11 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3309:16 (libxul.so+0x683962e)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #12 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:473:13 (libxul.so+0x682bf5c)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #13 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:13 (libxul.so+0x68448f0)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #14 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x68452db)
[task 2021-01-06T17:15:11.132Z] 17:15:11     INFO - GECKO(1583) |     #15 js::CallFromStack(JSContext*, JS::CallArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:651:10 (libxul.so+0x68452db)
[task 2021-01-06T17:15:11.133Z] 17:15:11     INFO - GECKO(1583) |     #16 js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp:1841:10 (libxul.so+0x704a565)
[task 2021-01-06T17:15:11.134Z] 17:15:11     INFO - GECKO(1583) |     #17 <null> <null> (0x7f5ba8babb38)
[task 2021-01-06T17:15:11.135Z] 17:15:11     INFO - GECKO(1583) |     #18 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3348:40 (libxul.so+0x6839adb)
[task 2021-01-06T17:15:11.135Z] 17:15:11     INFO - GECKO(1583) |     #19 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:473:13 (libxul.so+0x682bf5c)
[task 2021-01-06T17:15:11.136Z] 17:15:11     INFO - GECKO(1583) |     #20 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:13 (libxul.so+0x68448f0)
[task 2021-01-06T17:15:11.138Z] 17:15:11     INFO - GECKO(1583) |     #21 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.138Z] 17:15:11     INFO - GECKO(1583) |     #22 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:664:8 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.138Z] 17:15:11     INFO - GECKO(1583) |     #23 js::SpreadCallOperation(JSContext*, JS::Handle<JSScript*>, unsigned char*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:5091:12 (libxul.so+0x684dd8b)
[task 2021-01-06T17:15:11.139Z] 17:15:11     INFO - GECKO(1583) |     #24 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3241:12 (libxul.so+0x6838d1a)
[task 2021-01-06T17:15:11.139Z] 17:15:11     INFO - GECKO(1583) |     #25 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:473:13 (libxul.so+0x682bf5c)
[task 2021-01-06T17:15:11.140Z] 17:15:11     INFO - GECKO(1583) |     #26 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:13 (libxul.so+0x68448f0)
[task 2021-01-06T17:15:11.140Z] 17:15:11     INFO - GECKO(1583) |     #27 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x6845476
[task 2021-01-06T17:15:11.141Z] 17:15:11     INFO - GECKO(1583) |     #28 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:664:8 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.141Z] 17:15:11     INFO - GECKO(1583) |     #29 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:2861:10 (libxul.so+0x6d0d4fe)
[task 2021-01-06T17:15:11.142Z] 17:15:11     INFO - GECKO(1583) |     #30 mozilla::dom::IdleRequestCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::IdleDeadline&, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/WindowBinding.cpp:871:8 (libxul.so+0x2fdb61f)
[task 2021-01-06T17:15:11.142Z] 17:15:11     INFO - GECKO(1583) |     #31 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/WindowBinding.h:783:12 (libxul.so+0x2428079)
[task 2021-01-06T17:15:11.143Z] 17:15:11     INFO - GECKO(1583) |     #32 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/WindowBinding.h:796:12 (libxul.so+0x2428079)
[task 2021-01-06T17:15:11.144Z] 17:15:11     INFO - GECKO(1583) |     #33 mozilla::dom::(anonymous namespace)::IdleDispatchRunnable::Run() /builds/worker/checkouts/gecko/dom/base/ChromeUtils.cpp:416:17 (libxul.so+0x2428079)
[task 2021-01-06T17:15:11.146Z] 17:15:11     INFO - GECKO(1583) |     #34 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:459:16 (libxul.so+0xb78032)
[task 2021-01-06T17:15:11.146Z] 17:15:11     INFO - GECKO(1583) |     #35 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:739:26 (libxul.so+0xb75fe0)
[task 2021-01-06T17:15:11.147Z] 17:15:11     INFO - GECKO(1583) |     #36 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xb74d79)
[task 2021-01-06T17:15:11.149Z] 17:15:11     INFO - GECKO(1583) |     #37 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:382:36 (libxul.so+0xb74ee4)
[task 2021-01-06T17:15:11.149Z] 17:15:11     INFO - GECKO(1583) |     #38 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:123:37 (libxul.so+0xb7aff4)
[task 2021-01-06T17:15:11.150Z] 17:15:11     INFO - GECKO(1583) |     #39 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:534:5 (libxul.so+0xb7aff4)
[task 2021-01-06T17:15:11.151Z] 17:15:11     INFO - GECKO(1583) |     #40 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb8bf1a)
[task 2021-01-06T17:15:11.153Z] 17:15:11     INFO - GECKO(1583) |     #41 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb91be2)
[task 2021-01-06T17:15:11.153Z] 17:15:11     INFO - GECKO(1583) |     #42 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x148787d)
[task 2021-01-06T17:15:11.154Z] 17:15:11     INFO - GECKO(1583) |     #43 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.154Z] 17:15:11     INFO - GECKO(1583) |     #44 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.155Z] 17:15:11     INFO - GECKO(1583) |     #45 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.155Z] 17:15:11     INFO - GECKO(1583) |     #46 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4abd6b3)
[task 2021-01-06T17:15:11.156Z] 17:15:11     INFO - GECKO(1583) |     #47 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:271:30 (libxul.so+0x65f72d8)
[task 2021-01-06T17:15:11.157Z] 17:15:11     INFO - GECKO(1583) |     #48 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5159:22 (libxul.so+0x670debc)
[task 2021-01-06T17:15:11.159Z] 17:15:11     INFO - GECKO(1583) |     #49 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5351:8 (libxul.so+0x670ebc8)
[task 2021-01-06T17:15:11.160Z] 17:15:11     INFO - GECKO(1583) |     #50 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5410:21 (libxul.so+0x670ef54)
[task 2021-01-06T17:15:11.161Z] 17:15:11     INFO - GECKO(1583) |     #51 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6719312)
[task 2021-01-06T17:15:11.167Z] 17:15:11     INFO - GECKO(1583) |     #52 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c60)
[task 2021-01-06T17:15:11.168Z] 17:15:11     INFO - GECKO(1583) |     #53 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c60)
[task 2021-01-06T17:15:11.169Z] 17:15:11     INFO - GECKO(1583) |   Previous write of size 8 at 0x7f5c3d1bac28 by thread T27:
[task 2021-01-06T17:15:11.170Z] 17:15:11     INFO - GECKO(1583) |     #0 mozilla::ScopedXErrorHandler::ScopedXErrorHandler(bool) /builds/worker/checkouts/gecko/gfx/src/X11Util.cpp:63:14 (libxul.so+0x1d645bb)
[task 2021-01-06T17:15:11.171Z] 17:15:11     INFO - GECKO(1583) |     #1 OffMainThreadScopedXErrorHandler /builds/worker/workspace/obj-build/dist/include/mozilla/X11Util.h:138:40 (libxul.so+0x1d8a6e7)
[task 2021-01-06T17:15:11.171Z] 17:15:11     INFO - GECKO(1583) |     #2 mozilla::gl::GLContextGLX::CreateGLContext(mozilla::gl::GLContextDesc const&, _XDisplay*, unsigned long, __GLXFBConfigRec*, bool, gfxXlibSurface*) /builds/worker/checkouts/gecko/gfx/gl/GLContextProviderGLX.cpp:488:36 (libxul.so+0x1d8a6e7)
[task 2021-01-06T17:15:11.172Z] 17:15:11     INFO - GECKO(1583) |     #3 CreateOffscreenPixmapContext /builds/worker/checkouts/gecko/gfx/gl/GLContextProviderGLX.cpp:1011:10 (libxul.so+0x1d8c139)
[task 2021-01-06T17:15:11.172Z] 17:15:11     INFO - GECKO(1583) |     #4 mozilla::gl::GLContextProviderGLX::CreateHeadless(mozilla::gl::GLContextCreateDesc const&, nsTSubstring<char>*) /builds/worker/checkouts/gecko/gfx/gl/GLContextProviderGLX.cpp:1019:10 (libxul.so+0x1d8c139)
[task 2021-01-06T17:15:11.173Z] 17:15:11     INFO - GECKO(1583) |     #5 mozilla::gl::GLContextProviderX11::CreateHeadless(mozilla::gl::GLContextCreateDesc const&, nsTSubstring<char>*) /builds/worker/checkouts/gecko/gfx/gl/GLContextProviderX11.cpp:35:12 (libxul.so+0x1d8c584)
[task 2021-01-06T17:15:11.174Z] 17:15:11     INFO - GECKO(1583) |     #6 mozilla::gl::GLContextProviderWayland::CreateHeadless(mozilla::gl::GLContextCreateDesc const&, nsTSubstring<char>*) /builds/worker/checkouts/gecko/gfx/gl/GLContextProviderWayland.cpp:37:12 (libxul.so+0x1d8c405)
[task 2021-01-06T17:15:11.174Z] 17:15:11     INFO - GECKO(1583) |     #7 operator() /builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp:360:38 (libxul.so+0x35b839f)
[task 2021-01-06T17:15:11.175Z] 17:15:11     INFO - GECKO(1583) |     #8 operator() /builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp:373:11 (libxul.so+0x35b839f)
[task 2021-01-06T17:15:11.176Z] 17:15:11     INFO - GECKO(1583) |     #9 mozilla::WebGLContext::CreateAndInitGL(bool, std::vector<mozilla::WebGLContext::FailureReason, std::allocator<mozilla::WebGLContext::FailureReason> >*) /builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp:367:22 (libxul.so+0x35b839f)
[task 2021-01-06T17:15:11.176Z] 17:15:11     INFO - GECKO(1583) |     #10 operator() /builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp:524:17 (libxul.so+0x35b8fc4)
[task 2021-01-06T17:15:11.177Z] 17:15:11     INFO - GECKO(1583) |     #11 mozilla::WebGLContext::Create(mozilla::HostWebGLContext&, mozilla::webgl::InitContextDesc const&, mozilla::webgl::InitContextResult*) /builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp:498:14 (libxul.so+0x35b8fc4)
[task 2021-01-06T17:15:11.177Z] 17:15:11     INFO - GECKO(1583) |     #12 mozilla::HostWebGLContext::Create(mozilla::HostWebGLContext::OwnerData&&, mozilla::webgl::InitContextDesc const&, mozilla::webgl::InitContextResult*) /builds/worker/checkouts/gecko/dom/canvas/HostWebGLContext.cpp:62:16 (libxul.so+0x356a47c)
[task 2021-01-06T17:15:11.178Z] 17:15:11     INFO - GECKO(1583) |     #13 mozilla::dom::WebGLParent::RecvInitialize(mozilla::webgl::InitContextDesc const&, mozilla::UniquePtr<mozilla::HostWebGLCommandSink<mozilla::webgl::PcqConsumer, mozilla::webgl::ProducerConsumerQueue>, mozilla::DefaultDelete<mozilla::HostWebGLCommandSink<mozilla::webgl::PcqConsumer, mozilla::webgl::ProducerConsumerQueue> > >&&, mozilla::UniquePtr<mozilla::HostWebGLCommandSink<mozilla::dom::IpdlConsumer<mozilla::dom::WebGLParent>, mozilla::dom::IpdlQueue<mozilla::dom::WebGLParent, mozilla::dom::WebGLChild> >, mozilla::DefaultDelete<mozilla::HostWebGLCommandSink<mozilla::dom::IpdlConsumer<mozilla::dom::WebGLParent>, mozilla::dom::IpdlQueue<mozilla::dom::WebGLParent, mozilla::dom::WebGLChild> > > >&&, mozilla::webgl::InitContextResult*) /builds/worker/checkouts/gecko/dom/canvas/WebGLParent.cpp:27:11 (libxul.so+0x3600811)
[task 2021-01-06T17:15:11.179Z] 17:15:11     INFO - GECKO(1583) |     #14 mozilla::dom::PWebGLParent::OnMessageReceived(IPC::Message const&, IPC::Message*&) /builds/worker/workspace/obj-build/ipc/ipdl/PWebGLParent.cpp:266:55 (libxul.so+0x188cf89)
[task 2021-01-06T17:15:11.179Z] 17:15:11     INFO - GECKO(1583) |     #15 mozilla::layers::PCompositorManagerParent::OnMessageReceived(IPC::Message const&, IPC::Message*&) /builds/worker/workspace/obj-build/ipc/ipdl/PCompositorManagerParent.cpp:512:32 (libxul.so+0x1571522)
[task 2021-01-06T17:15:11.180Z] 17:15:11     INFO - GECKO(1583) |     #16 mozilla::ipc::MessageChannel::DispatchSyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&, IPC::Message*&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2122:25 (libxul.so+0x1483aff)
[task 2021-01-06T17:15:11.180Z] 17:15:11     INFO - GECKO(1583) |     #17 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2073:9 (libxul.so+0x1482297)
[task 2021-01-06T17:15:11.181Z] 17:15:11     INFO - GECKO(1583) |     #18 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1925:3 (libxul.so+0x1482e3a)
[task 2021-01-06T17:15:11.182Z] 17:15:11     INFO - GECKO(1583) |     #19 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1956:13 (libxul.so+0x1483441)
[task 2021-01-06T17:15:11.183Z] 17:15:11     INFO - GECKO(1583) |     #20 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1200:14 (libxul.so+0xb8c11c)
[task 2021-01-06T17:15:11.183Z] 17:15:11     INFO - GECKO(1583) |     #21 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xb91be2)
[task 2021-01-06T17:15:11.184Z] 17:15:11     INFO - GECKO(1583) |     #22 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x148840e)
[task 2021-01-06T17:15:11.184Z] 17:15:11     INFO - GECKO(1583) |     #23 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.184Z] 17:15:11     INFO - GECKO(1583) |     #24 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.185Z] 17:15:11     INFO - GECKO(1583) |     #25 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x141317c)
[task 2021-01-06T17:15:11.185Z] 17:15:11     INFO - GECKO(1583) |     #26 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:441:10 (libxul.so+0xb88570)
[task 2021-01-06T17:15:11.186Z] 17:15:11     INFO - GECKO(1583) |     #27 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4500b)
[task 2021-01-06T17:15:11.187Z] 17:15:11     INFO - GECKO(1583) |   Location is global 'mozilla::ScopedXErrorHandler::sXErrorPtr' of size 8 at 0x7f5c3d1bac28 (libxul.so+0x00000b786c28)
[task 2021-01-06T17:15:11.187Z] 17:15:11     INFO - GECKO(1583) |   Thread T27 'Compositor' (tid=1633, running) created by main thread at:
[task 2021-01-06T17:15:11.187Z] 17:15:11     INFO - GECKO(1583) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
[task 2021-01-06T17:15:11.188Z] 17:15:11     INFO - GECKO(1583) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c203)
[task 2021-01-06T17:15:11.188Z] 17:15:11     INFO - GECKO(1583) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30b52)
[task 2021-01-06T17:15:11.189Z] 17:15:11     INFO - GECKO(1583) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:658:8 (libxul.so+0xb89abf)
[task 2021-01-06T17:15:11.191Z] 17:15:11     INFO - GECKO(1583) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:641:12 (libxul.so+0xb90fea)
[task 2021-01-06T17:15:11.191Z] 17:15:11     INFO - GECKO(1583) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xb98417)
[task 2021-01-06T17:15:11.193Z] 17:15:11     INFO - GECKO(1583) |     #6 NS_NewNamedThread<11> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:74:10 (libxul.so+0x2074132)
[task 2021-01-06T17:15:11.196Z] 17:15:11     INFO - GECKO(1583) |     #7 mozilla::layers::CompositorThreadHolder::CreateCompositorThread() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:54:17 (libxul.so+0x2074132)
[task 2021-01-06T17:15:11.198Z] 17:15:11     INFO - GECKO(1583) |     #8 CompositorThreadHolder /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:38:25 (libxul.so+0x207438a)
[task 2021-01-06T17:15:11.199Z] 17:15:11     INFO - GECKO(1583) |     #9 mozilla::layers::CompositorThreadHolder::Start() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:93:33 (libxul.so+0x207438a)
[task 2021-01-06T17:15:11.200Z] 17:15:11     INFO - GECKO(1583) |     #10 gfxPlatform::InitLayersIPC() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1340:5 (libxul.so+0x20ca30a)
[task 2021-01-06T17:15:11.200Z] 17:15:11     INFO - GECKO(1583) |     #11 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:976:3 (libxul.so+0x20c85a4)
[task 2021-01-06T17:15:11.202Z] 17:15:11     INFO - GECKO(1583) |     #12 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:509:5 (libxul.so+0x20c76c0)
[task 2021-01-06T17:15:11.203Z] 17:15:11     INFO - GECKO(1583) |     #13 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1789:25 (libxul.so+0x4a9edd7)
[task 2021-01-06T17:15:11.204Z] 17:15:11     INFO - GECKO(1583) |     #14 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0xbb36a5)
[task 2021-01-06T17:15:11.205Z] 17:15:11     INFO - GECKO(1583) |     #15 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1468:12 (libxul.so+0x1a60d99)
[task 2021-01-06T17:15:11.205Z] 17:15:11     INFO - GECKO(1583) |     #16 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:965:10 (libxul.so+0x1a60d99)
[task 2021-01-06T17:15:11.206Z] 17:15:11     INFO - GECKO(1583) |     #17 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:503:13 (libxul.so+0x6844059)
[task 2021-01-06T17:15:11.208Z] 17:15:11     INFO - GECKO(1583) |     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:594:12 (libxul.so+0x6844059)
[task 2021-01-06T17:15:11.208Z] 17:15:11     INFO - GECKO(1583) |     #19 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.209Z] 17:15:11     INFO - GECKO(1583) |     #20 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:664:8 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.211Z] 17:15:11     INFO - GECKO(1583) |     #21 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:788:10 (libxul.so+0x68465f5)
[task 2021-01-06T17:15:11.211Z] 17:15:11     INFO - GECKO(1583) |     #22 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2131:12 (libxul.so+0x6afdbf1)
[task 2021-01-06T17:15:11.212Z] 17:15:11     INFO - GECKO(1583) |     #23 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2161:12 (libxul.so+0x6afdbf1)
[task 2021-01-06T17:15:11.213Z] 17:15:11     INFO - GECKO(1583) |     #24 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2306:14 (libxul.so+0x6afdbf1)
[task 2021-01-06T17:15:11.213Z] 17:15:11     INFO - GECKO(1583) |     #25 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2343:10 (libxul.so+0x6afdbf1)
[task 2021-01-06T17:15:11.214Z] 17:15:11     INFO - GECKO(1583) |     #26 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:116:10 (libxul.so+0x68375b0)
[task 2021-01-06T17:15:11.214Z] 17:15:11     INFO - GECKO(1583) |     #27 GetObjectElementOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:452:10 (libxul.so+0x68375b0)
[task 2021-01-06T17:15:11.215Z] 17:15:11     INFO - GECKO(1583) |     #28 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:559:10 (libxul.so+0x68375b0)
[task 2021-01-06T17:15:11.216Z] 17:15:11     INFO - GECKO(1583) |     #29 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3116:14 (libxul.so+0x68375b0)
[task 2021-01-06T17:15:11.216Z] 17:15:11     INFO - GECKO(1583) |     #30 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:473:13 (libxul.so+0x682bf5c)
[task 2021-01-06T17:15:11.217Z] 17:15:11     INFO - GECKO(1583) |     #31 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:619:13 (libxul.so+0x68448f0)
[task 2021-01-06T17:15:11.218Z] 17:15:11     INFO - GECKO(1583) |     #32 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.219Z] 17:15:11     INFO - GECKO(1583) |     #33 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:664:8 (libxul.so+0x6845476)
[task 2021-01-06T17:15:11.219Z] 17:15:11     INFO - GECKO(1583) |     #34 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:2798:10 (libxul.so+0x6d0c8ad)
[task 2021-01-06T17:15:11.220Z] 17:15:11     INFO - GECKO(1583) |     #35 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:970:17 (libxul.so+0x1a58274)
[task 2021-01-06T17:15:11.221Z] 17:15:11     INFO - GECKO(1583) |     #36 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0xbb461a)
[task 2021-01-06T17:15:11.221Z] 17:15:11     INFO - GECKO(1583) |     #37 SharedStub <null> (libxul.so+0xbb3992)
[task 2021-01-06T17:15:11.222Z] 17:15:11     INFO - GECKO(1583) |     #38 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:982:11 (libxul.so+0x671dd18)
[task 2021-01-06T17:15:11.222Z] 17:15:11     INFO - GECKO(1583) |     #39 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4930:18 (libxul.so+0x670d9c9)
[task 2021-01-06T17:15:11.223Z] 17:15:11     INFO - GECKO(1583) |     #40 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5351:8 (libxul.so+0x670ebc8)
[task 2021-01-06T17:15:11.223Z] 17:15:11     INFO - GECKO(1583) |     #41 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5410:21 (libxul.so+0x670ef54)
[task 2021-01-06T17:15:11.223Z] 17:15:11     INFO - GECKO(1583) |     #42 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6719312)
[task 2021-01-06T17:15:11.224Z] 17:15:11     INFO - GECKO(1583) |     #43 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c60)
[task 2021-01-06T17:15:11.225Z] 17:15:11     INFO - GECKO(1583) |     #44 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c60)
[task 2021-01-06T17:15:11.227Z] 17:15:11     INFO - GECKO(1583) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/gfx/src/X11Util.cpp:62:19 in mozilla::ScopedXErrorHandler::ScopedXErrorHandler(bool)
[task 2021-01-06T17:15:11.228Z] 17:15:11     INFO - GECKO(1583) | ==================
[task 2021-01-06T17:15:11.229Z] 17:15:11     INFO - GECKO(1583) | Exiting due to channel error.
[task 2021-01-06T17:15:11.230Z] 17:15:11     INFO - GECKO(1583) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=74.6188) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=77.1169) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2021-01-06T17:15:11.231Z] 17:15:11     INFO - GECKO(1583) | Exiting due to channel error.
[task 2021-01-06T17:15:11.231Z] 17:15:11     INFO - GECKO(1583) | Exiting due to channel error.
[task 2021-01-06T17:15:11.233Z] 17:15:11     INFO - GECKO(1583) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=86.2728) Exiting due to channel error.
[task 2021-01-06T17:15:12.372Z] 17:15:12     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2021-01-06T17:15:12.373Z] 17:15:12     INFO - Buffered messages logged at 17:15:09```

---

## Comment 1 by orangefactor@bots.tld
*2021-01-11T06:24:00Z*

1 failures in 2956 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-01-04&endday=2021-01-10&tree=all

---

## Comment 2 by a.beingessner@gmail.com
*2021-01-14T01:29:47Z*

It looks like ScopedXErrorHandler isn't properly threadsafe, which the comments even state:

```
// Off main thread usage is not safe in general, but OMTC GL layers uses
// this with the main thread blocked, which makes it safe.
```
I'm unclear what the mechanism for blocking the main thread is, but tsan doesn't seem confident that when the main thread unblocks it will properly see the changes made to sXErrorPtr. Seems like something the graphics folks would need to chime in on for the proper solution.

[Permalink to problematic lines](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/gfx/src/X11Util.cpp#62-63)

---

## Comment 3 by orangefactor@bots.tld
*2021-01-25T06:25:43Z*

1 failures in 3488 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-01-18&endday=2021-01-24&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2021-02-08T06:43:33Z*

1 failures in 3966 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-02-01&endday=2021-02-07&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2021-03-15T06:10:24Z*

1 failures in 4622 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-03-08&endday=2021-03-14&tree=all

---

## Comment 6 by a.beingessner@gmail.com
*2021-03-30T15:17:50Z*

Lee, could you take a look at this?

---

## Comment 7 by orangefactor@bots.tld
*2021-04-26T06:47:34Z*

1 failures in 3224 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-04-19&endday=2021-04-25&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2021-06-14T06:20:35Z*

1 failures in 3502 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-06-07&endday=2021-06-13&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2021-07-19T06:30:39Z*

1 failures in 2224 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-07-12&endday=2021-07-18&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2021-08-02T06:30:13Z*

4 failures in 3131 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 2
  * opt: 2
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-07-26&endday=2021-08-01&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2021-10-04T06:40:20Z*

2 failures in 3376 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-09-27&endday=2021-10-03&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2021-10-11T06:37:31Z*

1 failures in 3626 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-10-04&endday=2021-10-10&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2021-11-08T06:15:12Z*

2 failures in 3030 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-11-01&endday=2021-11-07&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2021-11-15T06:30:14Z*

1 failures in 2723 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-11-08&endday=2021-11-14&tree=all

---

## Comment 15 by orangefactor@bots.tld
*2021-11-22T06:03:58Z*

2 failures in 3259 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-11-15&endday=2021-11-21&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2021-11-29T06:02:20Z*

3 failures in 2819 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-11-22&endday=2021-11-28&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2021-12-06T06:16:58Z*

2 failures in 3170 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-11-29&endday=2021-12-05&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2021-12-13T06:44:13Z*

2 failures in 3319 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-12-06&endday=2021-12-12&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2021-12-20T06:13:45Z*

1 failures in 3263 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2021-12-13&endday=2021-12-19&tree=all

---

## Comment 20 by orangefactor@bots.tld
*2022-01-31T06:43:56Z*

1 failures in 3445 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-01-24&endday=2022-01-30&tree=all

---

## Comment 21 by orangefactor@bots.tld
*2022-02-14T06:53:07Z*

1 failures in 3711 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-02-07&endday=2022-02-13&tree=all

---

## Comment 22 by orangefactor@bots.tld
*2022-02-21T06:05:12Z*

2 failures in 3281 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-02-14&endday=2022-02-20&tree=all

---

## Comment 23 by orangefactor@bots.tld
*2022-02-28T06:43:15Z*

2 failures in 2992 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-02-21&endday=2022-02-27&tree=all

---

## Comment 24 by orangefactor@bots.tld
*2022-03-07T06:19:28Z*

10 failures in 3063 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 10
  * opt: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-02-28&endday=2022-03-06&tree=all

---

## Comment 25 by orangefactor@bots.tld
*2022-03-14T06:06:21Z*

9 failures in 2837 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 4
* autoland: 5

Platform and build breakdown:
* linux1804-64-tsan-qr: 9
  * opt: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-03-07&endday=2022-03-13&tree=all

---

## Comment 26 by orangefactor@bots.tld
*2022-03-21T06:15:14Z*

11 failures in 3304 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 11
  * opt: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-03-14&endday=2022-03-20&tree=all

---

## Comment 27 by orangefactor@bots.tld
*2022-03-28T06:38:04Z*

6 failures in 3341 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 6
  * opt: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-03-21&endday=2022-03-27&tree=all

---

## Comment 28 by orangefactor@bots.tld
*2022-04-04T06:05:19Z*

6 failures in 3323 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 3
* autoland: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 6
  * opt: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-03-28&endday=2022-04-03&tree=all

---

## Comment 29 by orangefactor@bots.tld
*2022-04-11T06:16:47Z*

4 failures in 2922 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 2
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-04-04&endday=2022-04-10&tree=all

---

## Comment 30 by orangefactor@bots.tld
*2022-04-18T06:01:51Z*

12 failures in 2948 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 4

Platform and build breakdown:
* linux1804-64-tsan-qr: 12
  * opt: 12

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-04-11&endday=2022-04-17&tree=all

---

## Comment 31 by orangefactor@bots.tld
*2022-04-25T06:25:36Z*

8 failures in 3159 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 8
  * opt: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-04-18&endday=2022-04-24&tree=all

---

## Comment 32 by orangefactor@bots.tld
*2022-05-02T06:19:47Z*

2 failures in 3289 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-04-25&endday=2022-05-01&tree=all

---

## Comment 33 by orangefactor@bots.tld
*2022-05-09T06:01:46Z*

4 failures in 3540 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-02&endday=2022-05-08&tree=all

---

## Comment 34 by orangefactor@bots.tld
*2022-05-16T06:03:55Z*

3 failures in 3317 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-09&endday=2022-05-15&tree=all

---

## Comment 35 by csabou@mozilla.com
*2022-05-22T03:56:07Z*

This spiked in linux1804-64-tsan-qr failure rate on web platform tests and mochitest jobs. I suspect it's from Bug 1770088, some backfills [here](https://treeherder.mozilla.org/jobs?repo=autoland&searchStr=Linux%2C18.04%2Cx64%2CWebRender%2Ctsan%2Copt%2CWeb%2Cplatform%2Ctests%2Cwith%2Cfission%2Cenabled%2Ctest-linux1804-64-tsan-qr%2Fopt-web-platform-tests-fis-e10s%2Cwpt22&tochange=c76d046464777f719da400fd3ba89e4358a36d2a&fromchange=6b862925febcc5d39c902359078cb16f1486d20f&group_state=expanded&selectedTaskRun=NYO9nu1gSkWwInoil2lagg.0).

---

## Comment 36 by release-mgmt-account-bot@mozilla.tld
*2022-05-22T04:17:55Z*

Set release status flags based on info from the regressing bug 1770088

---

## Comment 37 by orangefactor@bots.tld
*2022-05-22T06:00:10Z*

19 failures in 66 pushes (0.288 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 13
* mozilla-central: 6

Platform and build breakdown:
* linux1804-64-tsan-qr: 19
  * opt: 19

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-21&endday=2022-05-21&tree=all

---

## Comment 38 by orangefactor@bots.tld
*2022-05-23T06:03:10Z*

43 failures in 2694 pushes (0.016 failures/push) were associated with this bug in the last 7 days.

This is the #27 most frequent failure this week.

** This failure happened more than 30 times this week! Resolving this bug is a high priority. **

** Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled. ** 

Repository breakdown:
* mozilla-central: 9
* autoland: 34

Platform and build breakdown:
* linux1804-64-tsan-qr: 43
  * opt: 43

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-16&endday=2022-05-22&tree=all

---

## Comment 39 by imoraru@mozilla.com
*2022-05-23T19:38:21Z*

4 out of 5 retriggers fail: https://treeherder.mozilla.org/jobs?repo=autoland&selectedTaskRun=JHGr4XiKT0yrzZAtO75DXg.0&group_state=expanded&resultStatus=pending%2Crunning%2Csuccess%2Ctestfailed%2Cbusted%2Cexception%2Crunnable&searchStr=linux%2C18.04%2Cx64%2Cwebrender%2Ctsan%2Copt%2Cmochitests%2Cwith%2Csoftware%2Cwebrender%2Cwith%2Cfission%2Cenabled%2Ctest-linux1804-64-tsan-qr%2Fopt-mochitest-browser-chrome-swr-fis-e10s%2Cbc23&revision=9c02215258911eb4b5d040dc9a2f588c28b0cf63

---

## Comment 40 by orangefactor@bots.tld
*2022-05-24T06:00:12Z*

31 failures in 348 pushes (0.089 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 24
* mozilla-central: 7

Platform and build breakdown:
* linux1804-64-tsan-qr: 31
  * opt: 31

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-23&endday=2022-05-23&tree=all

---

## Comment 41 by lsalzman@mozilla.com
*2022-05-25T04:51:16Z*

Created attachment 9278068
Bug 1685375 - Remove ScopedXErrorHandler. r?jgilbert


Avoid relying on X11 errors to detect failures where alternative means would
suffice (i.e. checking results for failure or MakeCurrent failures). All other
users of ScopedXErrorHandler outside of GLContextProviderGLX use it only to
ignore errors rather than actually check the error result. Given those concerns,
we also change the default X11 error handler to merely ignore errors rather than
abort, such that X11 calls in Gecko no longer require an error trap by default.
This also avoids contention with other libraries that may temporarily override
the error handler such as GDK or Cairo since Gecko will never touch the handler
after startup.

---

## Comment 42 by orangefactor@bots.tld
*2022-05-25T06:00:11Z*

32 failures in 631 pushes (0.051 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 14
* mozilla-central: 18

Platform and build breakdown:
* linux1804-64-tsan-qr: 32
  * opt: 32

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-24&endday=2022-05-24&tree=all

---

## Comment 43 by pulsebot@bmo.tld
*2022-05-26T02:27:22Z*

Pushed by lsalzman@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b1345ce6dcd3
Remove ScopedXErrorHandler. r=jgilbert

---

## Comment 44 by ctuns@mozilla.com
*2022-05-26T04:27:35Z*

Backed out for causing xpcshell failures on test_crash_backgroundtask_moz_crash.js,nsX11ErrorHandler.cpp 
* [Backout link](https://hg.mozilla.org/integration/autoland/rev/75ed731c31661f75e7212694fc24f3f887470be8)
* [Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel&searchStr=xpcshell&revision=b5ba99fa677c6cce7467f331825382faca15550a&selectedTaskRun=SDEewfpcTaewYhWgT9m5oA.0) 
* [Failure Log](https://treeherder.mozilla.org/logviewer?job_id=379321055&repo=autoland) 
* Failure line: TEST-UNEXPECTED-FAIL | toolkit/crashreporter/test/unit/test_crash_backgroundtask_moz_crash.js | xpcshell return code: 0
Hit MOZ_CRASH([32725, Main Thread] ###!!! ASSERTION: No X display: 'display', file /builds/worker/checkouts/gecko/toolkit/xre/nsX11ErrorHandler.cpp:134) at /builds/worker/checkouts/gecko/xpcom/base/nsDebugImpl.cpp:517

---

## Comment 45 by orangefactor@bots.tld
*2022-05-26T06:00:16Z*

21 failures in 629 pushes (0.033 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 17
* mozilla-central: 4

Platform and build breakdown:
* linux1804-64-tsan-qr: 21
  * opt: 21

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-25&endday=2022-05-25&tree=all

---

## Comment 46 by pulsebot@bmo.tld
*2022-05-26T06:43:43Z*

Pushed by lsalzman@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e82629af817f
Remove ScopedXErrorHandler. r=jgilbert

---

## Comment 47 by pulsebot@bmo.tld
*2022-05-26T09:43:56Z*

Backout by nfay@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/e7aef329a267
Backed out changeset b1345ce6dcd3 for causing xpcshell failures on test_crash_backgroundtask_moz_crash.js,nsX11ErrorHandler.cpp CLOSED TREE

---

## Comment 48 by smolnar@mozilla.com
*2022-05-26T15:22:07Z*

This is still failing at a high rate

[Retriggers](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=success%2Ctestfailed%2Cbusted%2Cexception%2Crunning%2Cpending%2Crunnable&searchStr=linux%2C18.04%2Cx64%2Cwebrender%2Ctsan%2Copt%2Cmochitests%2Cwith%2Csoftware%2Cwebrender%2Cwith%2Cfission%2Cenabled%2Ctest-linux1804-64-tsan-qr%2Fopt-mochitest-browser-chrome-swr-fis-e10s%2Cbc23&revision=67475e519671d620a79ab66b131beccdb07234b5&selectedTaskRun=bCfSh3v7QlmAjQd5x0JLPw.0)

---

## Comment 49 by smolnar@mozilla.com
*2022-05-26T15:53:05Z*

https://hg.mozilla.org/mozilla-central/rev/e82629af817f

---

## Comment 50 by pulsebot@bmo.tld
*2022-05-26T16:16:29Z*

Pushed by lsalzman@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b2e68253c41f
Remove ScopedXErrorHandler. r=jgilbert

---

## Comment 51 by apavel@mozilla.com
*2022-05-26T21:40:19Z*

https://hg.mozilla.org/mozilla-central/rev/b2e68253c41f

---

## Comment 52 by orangefactor@bots.tld
*2022-05-30T06:01:33Z*

94 failures in 2624 pushes (0.036 failures/push) were associated with this bug in the last 7 days.

This is the #6 most frequent failure this week.

** This failure happened more than 75 times this week! Resolving this bug is a very high priority. ** 

** Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled. ** 

Repository breakdown:
* autoland: 59
* mozilla-central: 33
* try: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 94
  * opt: 94

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1685375&startday=2022-05-23&endday=2022-05-29&tree=all

---

## Comment 53 by apavel@mozilla.com
*2022-05-30T06:42:57Z*

No more failures since latest push. Closing.

---
