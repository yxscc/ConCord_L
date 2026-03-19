# Comments for MOZILLA-1656064

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-07-29T20:03:56Z*

**Filed by:** bcampen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=311427409&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/AezTkbN5S8mu2EMeZZ6WUg/runs/0/artifacts/public/logs/live_backing.log

---

---

## Comment 1 by docfaraday@gmail.com
*2020-07-29T20:52:09Z*

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/MediaTrackGraph.cpp#649

vs

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/MediaTrackGraphImpl.h#545

---

## Comment 2 by docfaraday@gmail.com
*2020-07-29T20:53:57Z*

This is a racy access to a void*. Pretty dangerous.

---

## Comment 3 by docfaraday@gmail.com
*2020-07-29T21:02:54Z*

Making this an atomic would probably be enough here to make this safer, but I think it would still be buggy. If we get two calls to this function rapidly:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#543

We will dispatch two of these, with different deviceID values:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#562-572

Which seems to defeat this checking code earlier in the function:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#554-559

---

## Comment 4 by docfaraday@gmail.com
*2020-07-29T21:08:15Z*

Hmm, wait a minute. There are two failures here, and I've been investigating the wrong one for this summary...

---

## Comment 5 by padenot@mozilla.com
*2020-07-30T10:33:49Z*

(In reply to Byron Campen [:bwc] from comment #3)
> Making this an atomic would probably be enough here to make this safer, but I think it would still be buggy. If we get two calls to this function rapidly:
> 
> https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#543
> 
> We will dispatch two of these, with different deviceID values:
> 
> https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#562-572
> 
> Which seems to defeat this checking code earlier in the function:
> 
> https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webrtc/MediaEngineWebRTCAudio.cpp#554-559

There are multiple levels of checks on multiple thread, it's fine. We'll be sorting this out when we implement multiple input. In the meantime an atomic will make this safe.

---

## Comment 6 by padenot@mozilla.com
*2020-07-30T10:53:28Z*

Created attachment 9167010
Bug 1656064 - Use an atomic for mInputDeviceID until we refactor for multi-input. r?karlt

---

## Comment 7 by karlt@mozbugz.karlt.net
*2020-08-04T04:36:07Z*

```
Write of size 8 at 0x7b54000235c0 by thread T46 (mutexes: write M454999042813243976):
  #0 mozilla::MediaTrackGraphImpl::OpenAudioInputImpl(void const*, mozilla::AudioDataListener*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:649:20 (libxul.so+0x3d62113)
  #1 mozilla::MediaTrackGraphImpl::OpenAudioInput(void const*, mozilla::AudioDataListener*)::Message::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:673:35 (libxul.so+0x3d85df3)
  #2 mozilla::MediaTrackGraphImpl::RunMessagesInQueue() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1151:20 (libxul.so+0x3d652f8)
  #3 mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1394:3 (libxul.so+0x3d672d7)
  #4 mozilla::GraphRunner::Run() /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:114:32 (libxul.so+0x3c00f20)
  #5 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb23bdb)
  #6 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xb28dd2)
  #7 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:332:5 (libxul.so+0x13f58d8)
  #8 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x138429c)
  #9 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x138429c)
  #10 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x138429c)
  #11 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xb1fc65)
  #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
Previous read of size 8 at 0x7b54000235c0 by thread T27:
  #0 InputDeviceID /builds/worker/checkouts/gecko/dom/media/MediaTrackGraphImpl.h:545:54 (libxul.so+0x40f76e0)
  #1 mozilla::MediaEngineWebRTCMicrophoneSource::Start() /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:554:28 (libxul.so+0x40f76e0)
  #2 Start /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:1080:19 (libxul.so+0x3d45f82)
  #3 operator() /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:4106:45 (libxul.so+0x3d45f82)
  #4 operator() /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:2112:66 (libxul.so+0x3d45f82)
  #5 mozilla::detail::RunnableFunction<RefPtr<mozilla::MozPromise<bool, RefPtr<mozilla::MediaMgrError>, true> > mozilla::MediaManager::Dispatch<mozilla::MozPromise<bool, RefPtr<mozilla::MediaMgrError>, true>, mozilla::SourceListener::InitializeAsync()::$_98>(char const*, mozilla::SourceListener::InitializeAsync()::$_98&&)::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:577:5 (libxul.so+0x3d45f82)
  #6 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:158:20 (libxul.so+0xb12f22)
  #7 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:299:14 (libxul.so+0xb2b286)
  #8 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1234:14 (libxul.so+0xb23bdb)
  #9 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:513:10 (libxul.so+0xb28dd2)
  #10 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x13f586e)
  #11 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:334:10 (libxul.so+0x138429c)
  #12 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:327:3 (libxul.so+0x138429c)
  #13 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:309:3 (libxul.so+0x138429c)
  #14 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:447:10 (libxul.so+0xb1fc65)
  #15 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44daf)
```

---

## Comment 8 by padenot@mozilla.com
*2020-08-04T09:45:59Z*

Comment on attachment 9167010
Bug 1656064 - Use an atomic for mInputDeviceID until we refactor for multi-input. r?karlt

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: The worst that can happen (I think) is a delay in closing a mic, or to signal a failure to open a mic.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which older supported branches are affected by this flaw?**: all
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: Very easy, but might need some light rebasing.
* **How likely is this patch to cause regressions; how much testing does it need?**: I don't think this changes anything on x86, and this code path is not used on ARM (because of differences in device enumeration).

---

## Comment 9 by tom@mozilla.com
*2020-08-05T05:26:00Z*

Comment on attachment 9167010
Bug 1656064 - Use an atomic for mInputDeviceID until we refactor for multi-input. r?karlt

Approved to land

---

## Comment 10 by tom@mozilla.com
*2020-08-05T05:29:40Z*

I'm not sure this needs uplift based on the impact.

---

## Comment 11 by release-mgmt-account-bot@mozilla.tld
*2020-08-05T06:16:51Z*

Changing the priority to p2 as the bug is tracked by a release manager for the current nightly.
See [What Do You Triage](https://firefox-source-docs.mozilla.org/bug-mgmt/guides/priority.html) for more information

---

## Comment 12 by padenot@mozilla.com
*2020-08-05T14:18:40Z*

(In reply to Tom Ritter [:tjr] (ni? for response to sec-[advisories/bounties/ratings/cves]) from comment #10)
> I'm not sure this needs uplift based on the impact.

I think it doesn't.

---

## Comment 13 by aryx.bugmail@gmx-topmail.de
*2020-08-05T16:54:06Z*

https://hg.mozilla.org/integration/autoland/rev/ac3eb08831107a036d490148d140a1ce75ea3619
https://hg.mozilla.org/mozilla-central/rev/ac3eb0883110

---

## Comment 14 by ryanvm@gmail.com
*2020-08-05T16:56:13Z*

Sounds like we should revisit the sec rating of this bug given the impact noted in comment 8.

---
