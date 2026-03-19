# Comments for MOZILLA-806825

## Comment 0 by cdiehl@mozilla.com
*2012-10-30T13:08:22Z*

Created attachment 676566
callstack

media/webrtc/signaling/src/peerconnection/PeerConnectionCtx.cpp:106
  CSFLogDebug(logTag, "%s - %d : %d", __FUNCTION__, state, mSipccState);


media/webrtc/signaling/src/peerconnection/PeerConnectionCtx.h:51
  void ChangeSipccState(PeerConnectionImpl::SipccState aState) {
    mSipccState = aState;
  }

Tested with m-c changeset: 111684:e19e170d2f6d

---

## Comment 1 by snandaku@cisco.com
*2012-10-31T17:16:31Z*

If i see the call-stack .. this happens during Initialize of PeerConnection and Sipcc.  The race is against peerconnectionimpl's state is with respect to kIdle vs kStarting and changing it to kStarted.

since we handle both the states under the same if() in OnDeviceEvent() in PeerConnectionCtx.cpp, the race shouldn't affect the state of peer-connection...

---

## Comment 2 by snandaku@cisco.com
*2012-10-31T18:56:46Z*

Is there a way to setup my Mac Env to reproduce the race ....

---

## Comment 3 by cdiehl@mozilla.com
*2012-10-31T18:59:58Z*

I have tried to run TSan on MacOS but it didn't work properly. The best is to use a VM with a 32bit Ubuntu. 
In case you have trouble to setup TSan - am working on a small how-to which I hopefully can put online tomorrow.

---

## Comment 4 by snandaku@cisco.com
*2012-10-31T20:39:13Z*

Thanks Christoph .. I shall wait on TSan write up. In the meanwhile let me go through the code flow to do some offline analysis.

---

## Comment 5 by cdiehl@mozilla.com
*2012-10-31T23:47:53Z*

Suhas: https://developer.mozilla.org/en-US/docs/Thread_Sanitizer not finished yet but should provide you with the necessary steps to reproduce this condition. If you run into trouble ping me on IRC.

---

## Comment 6 by rjesup@jesup.org
*2012-11-01T05:02:48Z*

(In reply to Suhas from comment #1)
> If i see the call-stack .. this happens during Initialize of PeerConnection
> and Sipcc.  The race is against peerconnectionimpl's state is with respect
> to kIdle vs kStarting and changing it to kStarted.
> 
> since we handle both the states under the same if() in OnDeviceEvent() in
> PeerConnectionCtx.cpp, the race shouldn't affect the state of
> peer-connection...

Sure it can (depending on the compiler, at least in theory): in kIdle it tests against kStarting and fails, then (on another thread) kIdle changes to kStarting, and then it tests against kIdle, which also (now) fails.  Now, most compilers will not reload the state for each test, but they might for pure-debug builds.

---

## Comment 7 by rjesup@jesup.org
*2012-11-01T05:04:11Z*

You can avoid that issue by loading it once to a local var.  There's still a race against the debug, but the debug isn't important here (you should comment the debug, stating we're ignoring a possible data race on printing the state).

---

## Comment 8 by rjesup@jesup.org
*2012-12-09T15:42:37Z*

This fell off radar; assigning to Suhas.

---

## Comment 9 by ethanhugg@gmail.com
*2013-01-22T19:45:41Z*

Created attachment 705031
Fix possible data race of PeerConnectionCtx::mSipccState

---

## Comment 10 by ethanhugg@gmail.com
*2013-01-22T21:45:33Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/691366b91c6e

---

## Comment 11 by ryanvm@gmail.com
*2013-01-23T16:42:48Z*

https://hg.mozilla.org/mozilla-central/rev/691366b91c6e

---
