# Comments for MOZILLA-1657739

## Comment 0 by docfaraday@gmail.com
*2020-08-06T21:07:28Z*

Seen here: https://firefoxci.taskcluster-artifacts.net/BfeoCQ0mQ26Zh8gxI8IteQ/0/public/logs/live_backing.log

https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc#1509

vs

https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc#1025

Racy call on a function pointer, fairly dangerous.

    [task 2020-08-06T19:58:57.139Z] 19:58:57     INFO - GECKO(1813) | WARNING: ThreadSanitizer: data race (pid=1876)
    [task 2020-08-06T19:58:57.140Z] 19:58:57     INFO - GECKO(1813) |   Write of size 8 at 0x7f1299774f48 by thread T46 (mutexes: write M596299481122252456, write M604462427248275536, write M604743902224986248):
    [task 2020-08-06T19:58:57.141Z] 19:58:57     INFO - GECKO(1813) |     #0 webrtc::WebRtcAec_CreateAec(int) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc:1509:23 (libxul.so+0x5e8e58f)
    [task 2020-08-06T19:58:57.141Z] 19:58:57     INFO - GECKO(1813) |     #1 webrtc::WebRtcAec_Create() /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/echo_cancellation.cc:131:16 (libxul.so+0x5e761d9)
    [task 2020-08-06T19:58:57.142Z] 19:58:57     INFO - GECKO(1813) |     #2 Canceller /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc:83:14 (libxul.so+0x5e86ac8)
    [task 2020-08-06T19:58:57.146Z] 19:58:57     INFO - GECKO(1813) |     #3 webrtc::EchoCancellationImpl::Initialize(int, unsigned long, unsigned long, unsigned long) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc:433:32 (libxul.so+0x5e86ac8)
    [task 2020-08-06T19:58:57.148Z] 19:58:57     INFO - GECKO(1813) |     #4 webrtc::EchoCancellationImpl::Enable(bool) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc:220:5 (libxul.so+0x5e868cf)
    [task 2020-08-06T19:58:57.148Z] 19:58:57     INFO - GECKO(1813) |     #5 mozilla::AudioInputProcessing::UpdateAECSettings(bool, bool, webrtc::EchoCancellation::SuppressionLevel, webrtc::EchoControlMobile::RoutingMode) /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:711:5 (libxul.so+0x41449e2)
    [task 2020-08-06T19:58:57.149Z] 19:58:57     INFO - GECKO(1813) |     #6 mozilla::MediaEngineWebRTCMicrophoneSource::UpdateAECSettings(bool, bool, webrtc::EchoCancellation::SuppressionLevel, webrtc::EchoControlMobile::RoutingMode)::$_10::operator()() const::Message::Run() /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:189:31 (libxul.so+0x4157506)
    [task 2020-08-06T19:58:57.152Z] 19:58:57     INFO - GECKO(1813) |     #7 mozilla::MediaTrackGraphImpl::RunMessagesInQueue() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1165:20 (libxul.so+0x3da9548)
    [task 2020-08-06T19:58:57.155Z] 19:58:57     INFO - GECKO(1813) |     #8 mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1410:3 (libxul.so+0x3dab71b)
    [task 2020-08-06T19:58:57.155Z] 19:58:57     INFO - GECKO(1813) |     #9 mozilla::GraphRunner::Run() /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:116:32 (libxul.so+0x3c41b5f)
    [task 2020-08-06T19:58:57.155Z] 19:58:57     INFO - GECKO(1813) |     #10 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb24e3b)
    [task 2020-08-06T19:58:57.155Z] 19:58:57     INFO - GECKO(1813) |     #11 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xb2a082)
    [task 2020-08-06T19:58:57.161Z] 19:58:57     INFO - GECKO(1813) |     #12 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x140b7ee)
    [task 2020-08-06T19:58:57.161Z] 19:58:57     INFO - GECKO(1813) |     #13 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.161Z] 19:58:57     INFO - GECKO(1813) |     #14 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.165Z] 19:58:57     INFO - GECKO(1813) |     #15 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.166Z] 19:58:57     INFO - GECKO(1813) |     #16 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xb20fa5)
    [task 2020-08-06T19:58:57.166Z] 19:58:57     INFO - GECKO(1813) |     #17 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
    [task 2020-08-06T19:58:57.169Z] 19:58:57     INFO - GECKO(1813) |   Previous read of size 8 at 0x7f1299774f48 by thread T82 (mutexes: write M1688436, write M1688471):
    [task 2020-08-06T19:58:57.169Z] 19:58:57     INFO - GECKO(1813) |     #0 EchoSubtraction /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc:1025:3 (libxul.so+0x5e94aac)
    [task 2020-08-06T19:58:57.172Z] 19:58:57     INFO - GECKO(1813) |     #1 webrtc::ProcessNearendBlock(webrtc::AecCore*, float*, float (*) [64], float (*) [64]) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc:1430:3 (libxul.so+0x5e94aac)
    [task 2020-08-06T19:58:57.173Z] 19:58:57     INFO - GECKO(1813) |     #2 webrtc::WebRtcAec_ProcessFrames(webrtc::AecCore*, float const* const*, unsigned long, unsigned long, int, float* const*) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/aec_core.cc:1913:5 (libxul.so+0x5e925c7)
    [task 2020-08-06T19:58:57.173Z] 19:58:57     INFO - GECKO(1813) |     #3 ProcessExtended /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/echo_cancellation.cc:749:5 (libxul.so+0x5e77038)
    [task 2020-08-06T19:58:57.173Z] 19:58:57     INFO - GECKO(1813) |     #4 webrtc::WebRtcAec_Process(void*, float const* const*, unsigned long, float* const*, unsigned long, short, int) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/aec/echo_cancellation.cc:350:5 (libxul.so+0x5e77038)
    [task 2020-08-06T19:58:57.184Z] 19:58:57     INFO - GECKO(1813) |     #5 webrtc::EchoCancellationImpl::ProcessCaptureAudio(webrtc::AudioBuffer*, int) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc:176:13 (libxul.so+0x5e8669a)
    [task 2020-08-06T19:58:57.185Z] 19:58:57     INFO - GECKO(1813) |     #6 webrtc::AudioProcessingImpl::ProcessCaptureStreamLocked() /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/audio_processing_impl.cc:1213:5 (libxul.so+0x5edcf60)
    [task 2020-08-06T19:58:57.188Z] 19:58:57     INFO - GECKO(1813) |     #7 webrtc::AudioProcessingImpl::ProcessStream(float const* const*, webrtc::StreamConfig const&, webrtc::StreamConfig const&, float* const*) /builds/worker/checkouts/gecko/media/webrtc/trunk/webrtc/modules/audio_processing/audio_processing_impl.cc:873:3 (libxul.so+0x5edb5b6)
    [task 2020-08-06T19:58:57.189Z] 19:58:57     INFO - GECKO(1813) |     #8 mozilla::AudioInputProcessing::PacketizeAndProcess(mozilla::MediaTrackGraphImpl*, float const*, unsigned long, int, unsigned int) /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:1031:23 (libxul.so+0x4148e23)
    [task 2020-08-06T19:58:57.189Z] 19:58:57     INFO - GECKO(1813) |     #9 mozilla::AudioInputProcessing::NotifyInputData(mozilla::MediaTrackGraphImpl*, float const*, unsigned long, int, unsigned int) /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:1140:5 (libxul.so+0x414932e)
    [task 2020-08-06T19:58:57.189Z] 19:58:57     INFO - GECKO(1813) |     #10 ProcessInputData /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:867:15 (libxul.so+0x3dab66e)
    [task 2020-08-06T19:58:57.189Z] 19:58:57     INFO - GECKO(1813) |     #11 mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1398:3 (libxul.so+0x3dab66e)
    [task 2020-08-06T19:58:57.189Z] 19:58:57     INFO - GECKO(1813) |     #12 mozilla::GraphRunner::Run() /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:116:32 (libxul.so+0x3c41b5f)
    [task 2020-08-06T19:58:57.193Z] 19:58:57     INFO - GECKO(1813) |     #13 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb24e3b)
    [task 2020-08-06T19:58:57.194Z] 19:58:57     INFO - GECKO(1813) |     #14 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xb2a082)
    [task 2020-08-06T19:58:57.194Z] 19:58:57     INFO - GECKO(1813) |     #15 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:332:5 (libxul.so+0x140b858)
    [task 2020-08-06T19:58:57.199Z] 19:58:57     INFO - GECKO(1813) |     #16 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.201Z] 19:58:57     INFO - GECKO(1813) |     #17 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.205Z] 19:58:57     INFO - GECKO(1813) |     #18 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x1399dac)
    [task 2020-08-06T19:58:57.205Z] 19:58:57     INFO - GECKO(1813) |     #19 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xb20fa5)
    [task 2020-08-06T19:58:57.205Z] 19:58:57     INFO - GECKO(1813) |     #20 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
    [task 2020-08-06T19:58:57.205Z] 19:58:57     INFO - GECKO(1813) |   Location is global 'webrtc::WebRtcAec_FilterFar' of size 8 at 0x7f1299774f48 (libxul.so+0x00000b67bf48)

---

## Comment 1 by dminor@mozilla.com
*2020-08-07T14:20:01Z*

In the calls leading up to webrtc::WebRtcAec_CreateAec, we take a lock on cs_capture_ at [1]. In the calls leading up to EchoSubtraction ,we take a lock on cs_capture_ at [2]. Unless I'm missing something, the reads and writes on webrtc::WebRtcAec_FilterFar are properly protected by a critical section.

[1] https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc#415
[2] https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/echo_cancellation_impl.cc#153

---

## Comment 2 by docfaraday@gmail.com
*2020-08-07T14:44:19Z*

Maybe this is happening with two different EchoCancellationImpl?

---

## Comment 3 by docfaraday@gmail.com
*2020-08-07T15:01:21Z*

Yeah, each MediaEngineWebRTCMicrophoneSource is going to have its own [AudioInputProcessing](https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#500-501), which will in turn have its own [webrtc::AudioProcessing](https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#627), which will in turn have its own [AudioProcessingImpl](https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/audio_processing_impl.cc#330-331) (which is where the critical section lives), which will in turn have its own [EchoCancellationImpl](https://searchfox.org/mozilla-central/rev/26b13464c2beb26e0d864d561c30e817a85c348a/media/webrtc/trunk/webrtc/modules/audio_processing/audio_processing_impl.cc#380-381).

---

## Comment 4 by docfaraday@gmail.com
*2020-08-07T15:07:13Z*

I should note that the current webrtc.org code does not look different here. Is Chrome using a single EchoCancellationImpl per process?

Edit: Doesn't look like it.

---

## Comment 5 by docfaraday@gmail.com
*2020-08-07T15:23:03Z*

It seems weird to me that every call to WebRtcAec_CreateAec would re-init these function pointers. Seems like that should be done exactly once.

---

## Comment 6 by docfaraday@gmail.com
*2020-08-07T15:27:16Z*

We probably want to reach out to webrtc.org on this. Who would be a good choice here?

---

## Comment 7 by dminor@mozilla.com
*2020-08-07T15:46:50Z*

I'm not seeing any hits for WebRtcAec_CreateAec in the current webrtc.org code. It looks like the aec implementation has been replaced by aec3. Where are you seeing this upstream? Or is there a similar pattern with the functions just renamed?

---

## Comment 8 by dminor@mozilla.com
*2020-08-07T15:52:41Z*

But to answer your question, mbonadei was very responsive last time I filed a bug like this. I'd suggest filing an upstream bug and cc them, as well as anyone from Mozilla you'd like to have access, and then mark it "restrict-view-google". If you don't have your @webrtc.org credentials handy, I can file the bug.

---

## Comment 9 by docfaraday@gmail.com
*2020-08-07T16:06:31Z*

Hmm. WebRtcAec_CreateAec is still around in the Chromium code search. Must be pretty outdated.

---

## Comment 10 by docfaraday@gmail.com
*2020-08-07T16:07:18Z*

So, if we apply a local fix here, we won't need to re-apply it when we get around to updating webrtc.org?

---

## Comment 11 by dminor@mozilla.com
*2020-08-07T16:25:48Z*

Yes, we should be good to fix our local copy and drop those changes with the next update. Were you planning to have a look at the fix, or would you like me to?

---

## Comment 12 by docfaraday@gmail.com
*2020-08-07T16:27:44Z*

I can handle it.

---

## Comment 13 by docfaraday@gmail.com
*2020-08-07T17:44:17Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=b2c2c392cdd28e2822581b6e8e3952676181d1a5

https://treeherder.mozilla.org/#/jobs?repo=try&revision=043fb05f3f730a19e5ed996e279bf54c5e702936

https://treeherder.mozilla.org/#/jobs?repo=try&revision=1502e7a8cdec6b4731b18f01597c217df110d9f6

https://treeherder.mozilla.org/#/jobs?repo=try&revision=214396c538c3eafc8d10b91c93bc94cb686903d1

---

## Comment 14 by dminor@mozilla.com
*2020-09-11T18:44:36Z*

*** Bug 1664534 has been marked as a duplicate of this bug. ***

---

## Comment 15 by choller@mozilla.com
*2020-09-11T18:51:40Z*

I don't think this needs to be s-s, even if the function pointers were uninitialized, they would be pre-initialized with zero and safely crash.

---

## Comment 16 by choller@mozilla.com
*2020-09-16T09:15:49Z*

(In reply to Christian Holler (:decoder) from comment #15)
> I don't think this needs to be s-s, even if the function pointers were uninitialized, they would be pre-initialized with zero and safely crash.

Hm, thinking about this again: I think it depends if the pointer write is guaranteed to be atomic by the platform. If we can write the half 4 bytes, then switch context, then we can crash badly.

---

## Comment 17 by docfaraday@gmail.com
*2020-09-16T15:04:00Z*

Well, not just that, but if a thread uses that memory as scratch space (see https://software.intel.com/content/www/us/en/develop/blogs/benign-data-races-what-could-possibly-go-wrong.html), bad things could happen.

---

## Comment 18 by mreavy@mozilla.com
*2020-10-03T18:37:53Z*

Hey Byron,  Can you give a summary of where this bug stands?  Are you still working on it?   If so, what are next steps, and do you need anything?  Thanks!

---

## Comment 19 by choller@mozilla.com
*2020-10-14T14:31:56Z*

Created attachment 9181554
Bug 1657739 - Add temporary suppression. r?bwc



Depends on D93508

---

## Comment 20 by aryx.bugmail@gmx-topmail.de
*2020-10-15T21:59:54Z*

Add temporary suppression. r=bwc
https://hg.mozilla.org/integration/autoland/rev/f0bdea19c156fe0d50813050d62555b03879f07c
https://hg.mozilla.org/mozilla-central/rev/f0bdea19c156
Not closing the bug.

---

## Comment 21 by docfaraday@gmail.com
*2020-10-20T19:07:25Z*

Created attachment 9182703
Bug 1657739: Only init WebRtcAec callbacks once, and ensure that they are initted before WebRtcAec_CreateAec returns. r?padenot

---

## Comment 22 by docfaraday@gmail.com
*2020-10-22T15:16:45Z*

Comment on attachment 9182703
Bug 1657739: Only init WebRtcAec callbacks once, and ensure that they are initted before WebRtcAec_CreateAec returns. r?padenot

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: Probably fairly difficult; for this code to be racy, the compiler would have to do silly stuff like using the memory holding these pointers as scratch space, and even then the window of opportunity would be incredibly narrow.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Unknown
* **Which older supported branches are affected by this flaw?**: all
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: Probably trivial.
* **How likely is this patch to cause regressions; how much testing does it need?**: Very unlikely.

---

## Comment 23 by docfaraday@gmail.com
*2020-10-22T19:33:19Z*

Created attachment 9183254
Bug 1657739: Remove temporary suppression. r?decoder



Depends on D94155

---

## Comment 24 by tom@mozilla.com
*2020-10-23T17:40:54Z*

Comment on attachment 9182703
Bug 1657739: Only init WebRtcAec callbacks once, and ensure that they are initted before WebRtcAec_CreateAec returns. r?padenot

Approved to land and uplift

---

## Comment 25 by aryx.bugmail@gmx-topmail.de
*2020-10-28T09:42:44Z*

https://hg.mozilla.org/integration/autoland/rev/5cf9cee71f4c619d9c8d9e77b241a163c3d6f5ec
https://hg.mozilla.org/integration/autoland/rev/d153481fe2bf4730d768392043396819d831f377
https://hg.mozilla.org/mozilla-central/rev/5cf9cee71f4c
https://hg.mozilla.org/mozilla-central/rev/d153481fe2bf

---

## Comment 26 by release-mgmt-account-bot@mozilla.tld
*2020-10-28T17:00:21Z*

As part of a security bug pattern analysis, we are requesting your help with a high level analysis of this bug. It is our hope to develop static analysis (or potentially runtime/dynamic analysis) in the future to identify classes of bugs.

Please visit [this google form](https://docs.google.com/forms/d/e/1FAIpQLSe9uRXuoMK6tRglbNL5fpXbun_oEb6_xC2zpuE_CKA_GUjrvA/viewform?usp=pp_url&entry.2124261401=https%3A%2F%2Fbugzilla.mozilla.org%2Fshow_bug.cgi%3Fid%3D1657739) to reply.

---

## Comment 27 by ryanvm@gmail.com
*2020-10-29T18:27:17Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/d16205fce00e

---

## Comment 28 by ryanvm@gmail.com
*2020-10-30T17:48:30Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/47f4810051e7

---
