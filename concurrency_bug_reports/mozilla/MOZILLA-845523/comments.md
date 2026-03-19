# Comments for MOZILLA-845523

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T21:24:40Z*

Created attachment 718629
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-02-26T22:26:21Z*

Perhaps another way the sipcc startup code can go wrong, unless this is a "benign" race.

-> adam who's looked at this a lot

---

## Comment 2 by adam@nostrum.com
*2013-02-26T23:51:50Z*

This is another race related to Bug 839647. It looks like we need to move the signaling of the ccAppReadyToStart condition up a level, from CallControlManagerImpl::startSDPMode() to PeerConnectionCtx::Initialize() (immediately before it returns).

This should be fixed, but I would consider it ultralow priority at the moment. The CCApp thread will be doing a lot of stuff before it gets around to reading this variable, giving the main thread a very wide berth for its unsynchronized write (which happens immediately after the CCApp thread is given permission to start processing messages). It's a race that can't be lost.

This should be coupled with a removal of the non-atomic hack to PeerConnectionCtx::onDeviceEvent that moves state into a stack variable "to avoid a data race": once the condition signaling is moved, the race is completely eliminated.

---

## Comment 3 by jsmith@mozilla.com
*2013-02-27T03:56:07Z*

comment 2 sends the impression that this is blocking- now

---

## Comment 4 by adam@nostrum.com
*2013-03-01T23:06:45Z*

Created attachment 720153
Move condition signaling into PeerConnectionCtx init

---

## Comment 5 by adam@nostrum.com
*2013-03-01T23:07:38Z*

I'm going to go ahead and fix this now, since it'll clear up some uncertainty I have regarding the behavior I see in the logs for Bug 839677.

---

## Comment 6 by adam@nostrum.com
*2013-03-01T23:09:30Z*

Comment on attachment 720153
Move condition signaling into PeerConnectionCtx init

Ethan: This is pretty much the same fix you reviewed for Bug 839647, but with the signaling of the condition moved up one frame.

---

## Comment 7 by adam@nostrum.com
*2013-03-01T23:13:45Z*

Here's a try (along with a patch for bug 846942):

https://tbpl.mozilla.org/?tree=Try&rev=a44a035255ff

---

## Comment 8 by adam@nostrum.com
*2013-03-02T05:45:48Z*

Re-try after compile fixes for Linux & Windows:
https://tbpl.mozilla.org/?tree=Try&rev=5157500f9c63

---

## Comment 9 by ethanhugg@gmail.com
*2013-03-02T06:20:19Z*

Comment on attachment 720153
Move condition signaling into PeerConnectionCtx init

Review of attachment 720153:
-----------------------------------------------------------------

lgtm

---

## Comment 10 by adam@nostrum.com
*2013-03-02T19:01:58Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/6e4fd88df150

---

## Comment 11 by ryanvm@gmail.com
*2013-03-03T04:52:35Z*

https://hg.mozilla.org/mozilla-central/rev/6e4fd88df150

---
