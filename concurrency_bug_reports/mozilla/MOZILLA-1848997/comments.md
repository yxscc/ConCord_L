# Comments for MOZILLA-1848997

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-08-16T16:32:13Z*

**Filed by:** ctuns [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=426221615&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/JbDhZQ4rSGGDAnJSTJN_ww/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2023-08-16T15:29:34.520Z] 15:29:34     INFO - TEST-START | dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html
[task 2023-08-16T15:29:35.247Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2023-08-16T15:29:35.250Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2023-08-16T15:29:35.736Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{95def17b-5723-43d3-847d-d10884041285} 1692199769369518 (id=6442450987 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVerifyRtpHeaderExtensions.html)): Destroy
[task 2023-08-16T15:29:35.737Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{df2366dd-d6e1-4d00-affc-23120a04ee2f} 1692199769358527 (id=6442450987 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVerifyRtpHeaderExtensions.html)): Destroy
[task 2023-08-16T15:29:35.738Z] 15:29:35     INFO - GECKO(6128) | Timecard created 1692199769.355565
[task 2023-08-16T15:29:35.739Z] 15:29:35     INFO - GECKO(6128) |  Timestamp   | Delta       | Event                                  | File                         | Function
[task 2023-08-16T15:29:35.740Z] 15:29:35     INFO - GECKO(6128) | ====================================================================================================================================
[task 2023-08-16T15:29:35.741Z] 15:29:35     INFO - GECKO(6128) |     0.000541 |    0.000541 | Constructor Completed                  | PeerConnectionImpl.cpp:389   | PeerConnectionImpl
[task 2023-08-16T15:29:35.741Z] 15:29:35     INFO - GECKO(6128) |     0.002995 |    0.002454 | Initializing PC Ctx                    | PeerConnectionImpl.cpp:474   | Initialize
[task 2023-08-16T15:29:35.744Z] 15:29:35     INFO - GECKO(6128) |     0.711231 |    0.708236 | Create Offer                           | PeerConnectionImpl.cpp:1579  | CreateOffer
[task 2023-08-16T15:29:35.744Z] 15:29:35     INFO - GECKO(6128) |     0.754494 |    0.043263 | Set Local Description                  | PeerConnectionImpl.cpp:1683  | SetLocalDescription
[task 2023-08-16T15:29:35.745Z] 15:29:35     INFO - GECKO(6128) |     0.793232 |    0.038738 | Ice gathering state: gathering         | PeerConnectionImpl.cpp:3428  | IceGatheringStateChange
[task 2023-08-16T15:29:35.746Z] 15:29:35     INFO - GECKO(6128) |     0.797287 |    0.004055 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.746Z] 15:29:35     INFO - GECKO(6128) |     0.797542 |    0.000255 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.747Z] 15:29:35     INFO - GECKO(6128) |     0.806676 |    0.009134 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.747Z] 15:29:35     INFO - GECKO(6128) |     0.807010 |    0.000334 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.748Z] 15:29:35     INFO - GECKO(6128) |     0.819782 |    0.012772 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.751Z] 15:29:35     INFO - GECKO(6128) |     0.820047 |    0.000265 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.752Z] 15:29:35     INFO - GECKO(6128) |     0.828421 |    0.008374 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.753Z] 15:29:35     INFO - GECKO(6128) |     0.828676 |    0.000255 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.753Z] 15:29:35     INFO - GECKO(6128) |     0.835720 |    0.007044 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.754Z] 15:29:35     INFO - GECKO(6128) |     0.835964 |    0.000244 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.755Z] 15:29:35     INFO - GECKO(6128) |     0.845474 |    0.009510 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.755Z] 15:29:35     INFO - GECKO(6128) |     0.846109 |    0.000635 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.756Z] 15:29:35     INFO - GECKO(6128) |     0.892705 |    0.046596 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.756Z] 15:29:35     INFO - GECKO(6128) |     0.893397 |    0.000692 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.757Z] 15:29:35     INFO - GECKO(6128) |     0.903632 |    0.010235 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.758Z] 15:29:35     INFO - GECKO(6128) |     0.905539 |    0.001907 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.759Z] 15:29:35     INFO - GECKO(6128) |     0.915744 |    0.010205 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.761Z] 15:29:35     INFO - GECKO(6128) |     0.916302 |    0.000558 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.765Z] 15:29:35     INFO - GECKO(6128) |     0.924875 |    0.008573 | Ice gathering state: complete          | PeerConnectionImpl.cpp:3431  | IceGatheringStateChange
[task 2023-08-16T15:29:35.766Z] 15:29:35     INFO - GECKO(6128) |     1.353360 |    0.428485 | Set Remote Description                 | PeerConnectionImpl.cpp:1793  | SetRemoteDescription
[task 2023-08-16T15:29:35.767Z] 15:29:35     INFO - GECKO(6128) |     1.624832 |    0.271472 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.768Z] 15:29:35     INFO - GECKO(6128) |     1.717134 |    0.092302 | Ice state: checking                    | PeerConnectionImpl.cpp:3347  | IceConnectionStateChange
[task 2023-08-16T15:29:35.769Z] 15:29:35     INFO - GECKO(6128) |     1.729085 |    0.011951 | Ice state: connected                   | PeerConnectionImpl.cpp:3350  | IceConnectionStateChange
[task 2023-08-16T15:29:35.770Z] 15:29:35     INFO - GECKO(6128) |     1.771649 |    0.042564 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.773Z] 15:29:35     INFO - GECKO(6128) |     1.796069 |    0.024420 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.775Z] 15:29:35     INFO - GECKO(6128) |     1.804886 |    0.008817 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.776Z] 15:29:35     INFO - GECKO(6128) |     1.809279 |    0.004393 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.777Z] 15:29:35     INFO - GECKO(6128) |     4.116239 |    2.306960 | Close                                  | PeerConnectionImpl.cpp:2574  | Close
[task 2023-08-16T15:29:35.777Z] 15:29:35     INFO - GECKO(6128) |     6.381368 |    2.265129 | Destructor Invoked                     | PeerConnectionImpl.cpp:406   | ~PeerConnectionImpl
[task 2023-08-16T15:29:35.778Z] 15:29:35     INFO - GECKO(6128) |     6.381370 |    0.000002 | {df2366dd-d6e1-4d00-affc-23120a04ee2f} | PeerConnectionImpl.cpp:407   | ~PeerConnectionImpl
[task 2023-08-16T15:29:35.779Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:414: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {df2366dd-d6e1-4d00-affc-23120a04ee2f}
[task 2023-08-16T15:29:35.779Z] 15:29:35     INFO - GECKO(6128) | Timecard created 1692199769.368060
[task 2023-08-16T15:29:35.780Z] 15:29:35     INFO - GECKO(6128) |  Timestamp   | Delta       | Event                                  | File                         | Function
[task 2023-08-16T15:29:35.780Z] 15:29:35     INFO - GECKO(6128) | ====================================================================================================================================
[task 2023-08-16T15:29:35.781Z] 15:29:35     INFO - GECKO(6128) |     0.000160 |    0.000160 | Constructor Completed                  | PeerConnectionImpl.cpp:389   | PeerConnectionImpl
[task 2023-08-16T15:29:35.782Z] 15:29:35     INFO - GECKO(6128) |     0.001490 |    0.001330 | Initializing PC Ctx                    | PeerConnectionImpl.cpp:474   | Initialize
[task 2023-08-16T15:29:35.782Z] 15:29:35     INFO - GECKO(6128) |     0.771072 |    0.769582 | Set Remote Description                 | PeerConnectionImpl.cpp:1793  | SetRemoteDescription
[task 2023-08-16T15:29:35.783Z] 15:29:35     INFO - GECKO(6128) |     0.974731 |    0.203659 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.783Z] 15:29:35     INFO - GECKO(6128) |     1.113323 |    0.138592 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.784Z] 15:29:35     INFO - GECKO(6128) |     1.184847 |    0.071524 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.785Z] 15:29:35     INFO - GECKO(6128) |     1.195304 |    0.010457 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.785Z] 15:29:35     INFO - GECKO(6128) |     1.210409 |    0.015105 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.786Z] 15:29:35     INFO - GECKO(6128) |     1.213171 |    0.002762 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.786Z] 15:29:35     INFO - GECKO(6128) |     1.216151 |    0.002980 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.787Z] 15:29:35     INFO - GECKO(6128) |     1.219904 |    0.003753 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.788Z] 15:29:35     INFO - GECKO(6128) |     1.223104 |    0.003200 | Add Ice Candidate                      | PeerConnectionImpl.cpp:1909  | AddIceCandidate
[task 2023-08-16T15:29:35.788Z] 15:29:35     INFO - GECKO(6128) |     1.234929 |    0.011825 | Create Answer                          | PeerConnectionImpl.cpp:1613  | CreateAnswer
[task 2023-08-16T15:29:35.789Z] 15:29:35     INFO - GECKO(6128) |     1.265248 |    0.030319 | Set Local Description                  | PeerConnectionImpl.cpp:1683  | SetLocalDescription
[task 2023-08-16T15:29:35.789Z] 15:29:35     INFO - GECKO(6128) |     1.386316 |    0.121068 | Ice gathering state: gathering         | PeerConnectionImpl.cpp:3428  | IceGatheringStateChange
[task 2023-08-16T15:29:35.790Z] 15:29:35     INFO - GECKO(6128) |     1.389915 |    0.003599 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.791Z] 15:29:35     INFO - GECKO(6128) |     1.390286 |    0.000371 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.791Z] 15:29:35     INFO - GECKO(6128) |     1.399036 |    0.008750 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.792Z] 15:29:35     INFO - GECKO(6128) |     1.399385 |    0.000349 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.792Z] 15:29:35     INFO - GECKO(6128) |     1.411646 |    0.012261 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.793Z] 15:29:35     INFO - GECKO(6128) |     1.411979 |    0.000333 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.794Z] 15:29:35     INFO - GECKO(6128) |     1.420329 |    0.008350 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.794Z] 15:29:35     INFO - GECKO(6128) |     1.420652 |    0.000323 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     1.427831 |    0.007179 | Ice Candidate gathered                 | PeerConnectionImpl.cpp:3251  | CandidateReady
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     1.428146 |    0.000315 | Send Ice Candidate to content          | PeerConnectionImpl.cpp:3315  | SendLocalIceCandidateToContent
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     1.435133 |    0.006987 | Ice gathering state: complete          | PeerConnectionImpl.cpp:3431  | IceGatheringStateChange
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     1.441558 |    0.006425 | Ice state: checking                    | PeerConnectionImpl.cpp:3347  | IceConnectionStateChange
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     1.711317 |    0.269759 | Ice state: connected                   | PeerConnectionImpl.cpp:3350  | IceConnectionStateChange
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     4.117739 |    2.406422 | Close                                  | PeerConnectionImpl.cpp:2574  | Close
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     6.393224 |    2.275485 | Destructor Invoked                     | PeerConnectionImpl.cpp:406   | ~PeerConnectionImpl
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) |     6.393227 |    0.000003 | {95def17b-5723-43d3-847d-d10884041285} | PeerConnectionImpl.cpp:407   | ~PeerConnectionImpl
[task 2023-08-16T15:29:35.795Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:414: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {95def17b-5723-43d3-847d-d10884041285}
[task 2023-08-16T15:29:35.829Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:388: PeerConnectionImpl: PeerConnectionImpl constructor for {dbfe4c67-1f89-4677-8ec2-b2ebd65b7e8a}
[task 2023-08-16T15:29:35.839Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:388: PeerConnectionImpl: PeerConnectionImpl constructor for {40619d65-48ee-4d9b-b4aa-746eb9238df5}
[task 2023-08-16T15:29:35.862Z] 15:29:35     INFO - GECKO(6128) | [Parent 6128: Socket Thread]: D/mtransport NrIceCtx static call to find local stun addresses
[task 2023-08-16T15:29:35.864Z] 15:29:35     INFO - GECKO(6128) | [Parent 6128: Socket Thread]: D/mtransport NrIceCtx static call to find local stun addresses
[task 2023-08-16T15:29:35.893Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2023-08-16T15:29:35.894Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2023-08-16T15:29:35.913Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2023-08-16T15:29:35.916Z] 15:29:35     INFO - GECKO(6128) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2023-08-16T15:29:35.979Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:3903: OnStunAddrsAvailable: receiving (5) stun addrs
[task 2023-08-16T15:29:35.981Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{dbfe4c67-1f89-4677-8ec2-b2ebd65b7e8a} 1692199775829208 (id=6442450989 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html)): SetStunServers
[task 2023-08-16T15:29:35.982Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{dbfe4c67-1f89-4677-8ec2-b2ebd65b7e8a} 1692199775829208 (id=6442450989 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html)): SetTurnServers
[task 2023-08-16T15:29:35.983Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{40619d65-48ee-4d9b-b4aa-746eb9238df5} 1692199775839732 (id=6442450989 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html)): SetStunServers
[task 2023-08-16T15:29:35.984Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Socket Thread]: I/mtransport NrIceCtx(PC:{40619d65-48ee-4d9b-b4aa-746eb9238df5} 1692199775839732 (id=6442450989 url=https://example.com/tests/dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html)): SetTurnServers
[task 2023-08-16T15:29:35.984Z] 15:29:35     INFO - GECKO(6128) | [Child 6242: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:3903: OnStunAddrsAvailable: receiving (5) stun addrs
[task 2023-08-16T15:29:36.135Z] 15:29:36     INFO - GECKO(6128) | console.error: "error in gIndicatorWindow.updateIndicatorState(): gIndicatorWindow.updateIndicatorState is not a function"
[task 2023-08-16T15:29:36.523Z] 15:29:36     INFO - GECKO(6128) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2023-08-16T15:29:36.523Z] 15:29:36     INFO - GECKO(6128) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
<...>
[task 2023-08-16T15:29:52.542Z] 15:29:52     INFO - GECKO(6128) |     #48 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:580:12 (libxul.so+0xaac0859)
[task 2023-08-16T15:29:52.543Z] 15:29:52     INFO - GECKO(6128) |     #49 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:647:10 (libxul.so+0xaac14e7) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.544Z] 15:29:52     INFO - GECKO(6128) |     #50 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:679:8 (libxul.so+0xaac14e7)
[task 2023-08-16T15:29:52.545Z] 15:29:52     INFO - GECKO(6128) |     #51 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:119:10 (libxul.so+0xab62379) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.545Z] 15:29:52     INFO - GECKO(6128) |     #52 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:83:8 (libxul.so+0x5be56b3) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.546Z] 15:29:52     INFO - GECKO(6128) |     #53 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:198:12 (libxul.so+0x3cd1ef0) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.547Z] 15:29:52     INFO - GECKO(6128) |     #54 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:211:12 (libxul.so+0x3cd1ef0)
[task 2023-08-16T15:29:52.547Z] 15:29:52     INFO - GECKO(6128) |     #55 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0x3cd1ef0)
[task 2023-08-16T15:29:52.548Z] 15:29:52     INFO - GECKO(6128) |     #56 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:676:17 (libxul.so+0x3cbe596) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.549Z] 15:29:52     INFO - GECKO(6128) |     #57 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:463:3 (libxul.so+0x3cbf367) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.550Z] 15:29:52     INFO - GECKO(6128) |     #58 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1491:28 (libxul.so+0x4a2238c) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.550Z] 15:29:52     INFO - GECKO(6128) |     #59 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1237:24 (libxul.so+0x3dd712d) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.551Z] 15:29:52     INFO - GECKO(6128) |     #60 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3ddd146) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.552Z] 15:29:52     INFO - GECKO(6128) |     #61 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x48d4fbe) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.552Z] 15:29:52     INFO - GECKO(6128) |     #62 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x48d5a8b) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.553Z] 15:29:52     INFO - GECKO(6128) |     #63 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x484edc8) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.554Z] 15:29:52     INFO - GECKO(6128) |     #64 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.554Z] 15:29:52     INFO - GECKO(6128) |     #65 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.555Z] 15:29:52     INFO - GECKO(6128) |     #66 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8695923) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.556Z] 15:29:52     INFO - GECKO(6128) |     #67 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:717:20 (libxul.so+0xa94683f) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.556Z] 15:29:52     INFO - GECKO(6128) |     #68 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x48d5a3a) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.558Z] 15:29:52     INFO - GECKO(6128) |     #69 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x484edc8) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.558Z] 15:29:52     INFO - GECKO(6128) |     #70 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.559Z] 15:29:52     INFO - GECKO(6128) |     #71 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.560Z] 15:29:52     INFO - GECKO(6128) |     #72 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:652:34 (libxul.so+0xa94657a) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.560Z] 15:29:52     INFO - GECKO(6128) |     #73 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xa952682) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.561Z] 15:29:52     INFO - GECKO(6128) |     #74 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x134b81) (BuildId: e54dc188021635cb2d7a436cde8c2776daf89c2c)
[task 2023-08-16T15:29:52.562Z] 15:29:52     INFO - GECKO(6128) |     #75 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x134b81)
[task 2023-08-16T15:29:52.562Z] 15:29:52     INFO - GECKO(6128) |   Thread T293 'WebrtcC~read #1' (tid=6740, running) created by main thread at:
[task 2023-08-16T15:29:52.563Z] 15:29:52     INFO - GECKO(6128) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xac1cb) (BuildId: e54dc188021635cb2d7a436cde8c2776daf89c2c)
[task 2023-08-16T15:29:52.564Z] 15:29:52     INFO - GECKO(6128) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4509e) (BuildId: ac5b7609f0c36fa43bb9e877db48c8c56eb2bf13)
[task 2023-08-16T15:29:52.564Z] 15:29:52     INFO - GECKO(6128) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3a124) (BuildId: ac5b7609f0c36fa43bb9e877db48c8c56eb2bf13)
[task 2023-08-16T15:29:52.565Z] 15:29:52     INFO - GECKO(6128) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:634:18 (libxul.so+0x3dd40f5) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.566Z] 15:29:52     INFO - GECKO(6128) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:550:12 (libxul.so+0x3ddbd52) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.567Z] 15:29:52     INFO - GECKO(6128) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x3de4746) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.567Z] 15:29:52     INFO - GECKO(6128) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x3ddeaff) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.568Z] 15:29:52     INFO - GECKO(6128) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:126:17 (libxul.so+0x3ddeaff)
[task 2023-08-16T15:29:52.569Z] 15:29:52     INFO - GECKO(6128) |     #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:380:3 (libxul.so+0x3de04e4) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.569Z] 15:29:52     INFO - GECKO(6128) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x3de04e4)
[task 2023-08-16T15:29:52.570Z] 15:29:52     INFO - GECKO(6128) |     #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:75:28 (libxul.so+0x3db88ee) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.571Z] 15:29:52     INFO - GECKO(6128) |     #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:121:26 (libxul.so+0x3db57b6) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.572Z] 15:29:52     INFO - GECKO(6128) |     #12 mozilla::TaskQueue::Dispatch(already_AddRefed<nsIRunnable>, mozilla::AbstractThread::DispatchReason) /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:88:14 (libxul.so+0x3db8fa7) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.572Z] 15:29:52     INFO - GECKO(6128) |     #13 DispatchTaskGroup /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:278:20 (libxul.so+0x3dbe71c) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.573Z] 15:29:52     INFO - GECKO(6128) |     #14 mozilla::AutoTaskDispatcher::~AutoTaskDispatcher() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:123:7 (libxul.so+0x3dbe71c)
[task 2023-08-16T15:29:52.574Z] 15:29:52     INFO - GECKO(6128) |     #15 mozilla::AutoTaskDispatcher::~AutoTaskDispatcher() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:110:25 (libxul.so+0x3dbe8c5) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.574Z] 15:29:52     INFO - GECKO(6128) |     #16 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/unique_ptr.h:81:2 (libxul.so+0x3db8395) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.575Z] 15:29:52     INFO - GECKO(6128) |     #17 reset /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/unique_ptr.h:385:4 (libxul.so+0x3db8395)
[task 2023-08-16T15:29:52.576Z] 15:29:52     INFO - GECKO(6128) |     #18 MaybeFireTailDispatcher /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:191:23 (libxul.so+0x3db8395)
[task 2023-08-16T15:29:52.576Z] 15:29:52     INFO - GECKO(6128) |     #19 OnProcessNextEvent /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:153:5 (libxul.so+0x3db8395)
[task 2023-08-16T15:29:52.577Z] 15:29:52     INFO - GECKO(6128) |     #20 non-virtual thunk to mozilla::XPCOMThreadWrapper::OnProcessNextEvent(nsIThreadInternal*, bool) /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp (libxul.so+0x3db8395)
[task 2023-08-16T15:29:52.578Z] 15:29:52     INFO - GECKO(6128) |     #21 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1117:3 (libxul.so+0x3dd6771) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.578Z] 15:29:52     INFO - GECKO(6128) |     #22 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3ddd146) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.579Z] 15:29:52     INFO - GECKO(6128) |     #23 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x48d4fbe) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.580Z] 15:29:52     INFO - GECKO(6128) |     #24 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x48d5a8b) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.580Z] 15:29:52     INFO - GECKO(6128) |     #25 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x484edc8) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.581Z] 15:29:52     INFO - GECKO(6128) |     #26 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.582Z] 15:29:52     INFO - GECKO(6128) |     #27 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.582Z] 15:29:52     INFO - GECKO(6128) |     #28 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8695923) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.583Z] 15:29:52     INFO - GECKO(6128) |     #29 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:717:20 (libxul.so+0xa94683f) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.584Z] 15:29:52     INFO - GECKO(6128) |     #30 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x48d5a3a) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.584Z] 15:29:52     INFO - GECKO(6128) |     #31 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x484edc8) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.585Z] 15:29:52     INFO - GECKO(6128) |     #32 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.586Z] 15:29:52     INFO - GECKO(6128) |     #33 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x484edc8)
[task 2023-08-16T15:29:52.586Z] 15:29:52     INFO - GECKO(6128) |     #34 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:652:34 (libxul.so+0xa94657a) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.587Z] 15:29:52     INFO - GECKO(6128) |     #35 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xa952682) (BuildId: 0d6e938aa8d6ea699cf72a5dd41ed73fc8e7101b)
[task 2023-08-16T15:29:52.588Z] 15:29:52     INFO - GECKO(6128) |     #36 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x134b81) (BuildId: e54dc188021635cb2d7a436cde8c2776daf89c2c)
[task 2023-08-16T15:29:52.588Z] 15:29:52     INFO - GECKO(6128) |     #37 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x134b81)
[task 2023-08-16T15:29:52.589Z] 15:29:52     INFO - GECKO(6128) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:106:21 in RefPtr
[task 2023-08-16T15:29:52.589Z] 15:29:52     INFO - GECKO(6128) | ==================
[task 2023-08-16T15:29:52.767Z] 15:29:52    ERROR - GECKO(6128) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2023-08-16T15:29:53.261Z] 15:29:53     INFO - GECKO(6128) | 1692199793259	Marionette	TRACE	Received observer notification quit-application
[task 2023-08-16T15:29:53.262Z] 15:29:53     INFO - GECKO(6128) | 1692199793260	Marionette	INFO	Stopped listening on port 2828
[task 2023-08-16T15:29:53.269Z] 15:29:53     INFO - GECKO(6128) | 1692199793268	Marionette	DEBUG	Marionette stopped listening
[task 2023-08-16T15:29:53.471Z] 15:29:53     INFO - GECKO(6128) | [Parent 6128, IPC I/O Parent] WARNING: process 6242 exited on signal 6: file /builds/worker/checkouts/gecko/ipc/chromium/src/base/process_util_posix.cc:265
[task 2023-08-16T15:29:53.601Z] 15:29:53     INFO - GECKO(6128) | console.error: ({})
[task 2023-08-16T15:29:56.587Z] 15:29:56     INFO - TEST-INFO | Main app process: exit 245
[task 2023-08-16T15:29:56.587Z] 15:29:56     INFO - Buffered messages logged at 15:29:35
[task 2023-08-16T15:29:56.587Z] 15:29:56     INFO - TEST-PASS | dom/media/webrtc/tests/mochitests/test_peerConnection_basicAudioVideo.html | A valid string reason is expected 
```

---

## Comment 1 by twsmith@mozilla.com
*2023-08-16T21:19:52Z*

Created attachment 9349300
tsan_log.txt

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2023-08-17T09:42:33Z*

Set release status flags based on info from the regressing bug 1848749

---

## Comment 3 by apehrson@mozilla.com
*2023-08-17T11:12:29Z*

Created attachment 9349388
Bug 1848997 - Don't addref PeerConnectionImpl::mCall on the call thread. r?bwc!

---

## Comment 4 by pulsebot@bmo.tld
*2023-08-17T14:34:56Z*

Pushed by pehrsons@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/776fbad50915
Don't addref PeerConnectionImpl::mCall on the call thread. r=bwc

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2023-08-17T21:50:46Z*

https://hg.mozilla.org/mozilla-central/rev/776fbad50915

---

## Comment 6 by orangefactor@bots.tld
*2024-04-08T07:01:12Z*

2 failures in 3805 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1848997&startday=2024-04-01&endday=2024-04-07&tree=all

---
