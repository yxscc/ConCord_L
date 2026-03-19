# Comments for MOZILLA-1041525

## Comment 0 by gfritzsche@mozilla.com
*2014-07-21T13:45:55Z*

Main thread stack: https://pastebin.mozilla.org/5586355
GMP thread stack: https://pastebin.mozilla.org/5586330

> <jesup> gfritzsche: looks like it's a deadlock: OOPInit SyncRunnable's to MainThread, and MainThread is SyncRunnableing to GMPThread
> <jesup> cpearce had a patch to proxy SyncLaunch to MainThread, but bsmedberg didn't want to do that, and updated things to keep SyncLaunch on GMPThread. Forget the bug number

---

## Comment 1 by rjesup@jesup.org
*2014-07-21T13:49:56Z*

Created attachment 8459583
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

tested on Linux m-c opt --enable-crashreporter build that failed before in a possible SyncRunnable-to-mainthread deadlock

---

## Comment 2 by rjesup@jesup.org
*2014-07-21T13:52:29Z*

Created attachment 8459587
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

remove unrelated change

---

## Comment 3 by rjesup@jesup.org
*2014-07-21T14:01:00Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/40954106dc7a

---

## Comment 4 by rjesup@jesup.org
*2014-07-21T14:04:54Z*

Created attachment 8459592
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

---

## Comment 5 by rjesup@jesup.org
*2014-07-21T14:18:26Z*

Created attachment 8459601
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

---

## Comment 6 by rjesup@jesup.org
*2014-07-21T14:26:40Z*

Incorrect patch landed; backout and landed correct one:
https://hg.mozilla.org/integration/mozilla-inbound/rev/81215b610d8d
https://hg.mozilla.org/integration/mozilla-inbound/rev/fa68d4a514cd

---

## Comment 7 by rjesup@jesup.org
*2014-07-21T15:42:32Z*

Comment on attachment 8459601
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

NOTE: request for Aurora/33, not 32, under the assumption this patch doesn't get included in the uplift (which seems likely)

Approval Request Comment
[Feature/regressing bug #]: GMP code as a whole (exact bug not relevant)

[User impact if declined]: OpenH264 will not work (crash/lockup) in opt builds with CrashReporter turned on

[Describe test coverage new/current, TBPL]: Dummy OpenH264 plugin and test in-tree; only runnable by hand until we get some help from the build peers this week.  (Bug 1037125 and follow-ons)  Note that this only fails in crashreporter-enabled builds!

[Risks and why]: minimal risk; specific disabling to the GMP plugin, where there are a few small missing pieces in getting GMP crash reporting up. (see bug 1041226, which may be related)

[String/UUID change made/needed]: none

---

## Comment 8 by kwierso@gmail.com
*2014-07-22T01:02:37Z*

https://hg.mozilla.org/mozilla-central/rev/fa68d4a514cd

---

## Comment 9 by kwierso@gmail.com
*2014-07-22T01:03:11Z*

(In reply to Wes Kocher (:KWierso) from comment #8)
> https://hg.mozilla.org/mozilla-central/rev/fa68d4a514cd

This didn't make the cut for 33, for the record.

---

## Comment 10 by rjesup@jesup.org
*2014-07-22T03:52:39Z*

Created attachment 8459998
some api proposals

Some unfinished WIP for API changes

---

## Comment 11 by sledru@mozilla.com
*2014-07-22T09:12:52Z*

Deadlock are a pain. Tracking it.

---

## Comment 12 by gfritzsche@mozilla.com
*2014-07-22T16:50:47Z*

Comment on attachment 8459601
Disable GMP OOPInit() during SyncLaunch() until crashreporting fully hooked up

https://hg.mozilla.org/releases/mozilla-aurora/rev/e263af5237ff

---

## Comment 13 by gfritzsche@mozilla.com
*2014-07-22T17:35:10Z*

I can't reproduce this and the stacks in pastebin are gone already.
I'm not sure if we have any useful next steps for now.

---

## Comment 14 by gfritzsche@mozilla.com
*2014-07-22T17:41:34Z*

Maybe jesup still has the stacks somewhere?

---

## Comment 15 by rjesup@jesup.org
*2014-07-22T19:16:37Z*

IIRC, new profile; download, go to http://mozilla.github.com/webrtc-landing/pc_test.html, click h264, start.

Needed to be an opt build with --enable-crashreporter.

---

## Comment 16 by gfritzsche@mozilla.com
*2014-07-22T20:05:40Z*

Thanks, i tried with that today.
I can try some variations tomorrow and speculative reading of the code.

If that doesn't work i propose we re-enable this later tomorrow together with bug 1041226 fixed. Then we either see it's gone or should get crash-/hangreports.

---

## Comment 17 by gfritzsche@mozilla.com
*2014-07-22T20:06:26Z*

(This is given the time-frame here we're working with for re-enabling)

---

## Comment 18 by gfritzsche@mozilla.com
*2014-07-23T12:28:38Z*

adalucinet got a hang with an Aurora build from before workaround landed and produced a crash report with proper stacks:
bp-51371aef-307c-4c20-b72a-829752140723

---

## Comment 19 by gfritzsche@mozilla.com
*2014-07-24T15:44:57Z*

Reliably reproduced this on OS X & m-c rev 9383ccd71289 with --disable-debug, --enable-optimize, --enable-crashreporter.

The problem this ran into is two SyncRunnables blocking each other:
* main thread: http://hg.mozilla.org/mozilla-central/annotate/06ac51c2b8a8/media/webrtc/signaling/src/media-conduit/WebrtcGmpVideoCodec.cpp#l131
* gmp thread: http://hg.mozilla.org/mozilla-central/annotate/06ac51c2b8a8/toolkit/crashreporter/nsExceptionHandler.cpp#l2557

Suggested simple and - per spot-checking - working fix: for the main-thread dispatch, use mGMPThread->Dispatch(..., NS_DISPATCH_SYNC) so it keeps spinning the event loop.

---

## Comment 20 by gfritzsche@mozilla.com
*2014-07-24T15:46:03Z*

Created attachment 8461627
Dispatch using NS_DISPATCH_SYNC

---

## Comment 21 by gfritzsche@mozilla.com
*2014-07-24T15:46:45Z*

Comment on attachment 8459998
some api proposals

This wasn't meant for this bug.

---

## Comment 22 by gfritzsche@mozilla.com
*2014-07-24T16:08:19Z*

Comment on attachment 8461627
Dispatch using NS_DISPATCH_SYNC

I can explain the related bug 1042348 now and local testing looks good.

---

## Comment 23 by gfritzsche@mozilla.com
*2014-07-24T16:17:37Z*

Created attachment 8461643
Dispatch using NS_DISPATCH_SYNC

Forgot putting the re-enabling part up as well.

---

## Comment 24 by rjesup@jesup.org
*2014-07-25T02:15:47Z*

Comment on attachment 8461643
Dispatch using NS_DISPATCH_SYNC

Review of attachment 8461643:
-----------------------------------------------------------------

r+ to land just the GeckoChildProcessHost.cpp part (I landed fixes for the Dispatch on another bug already)

---

## Comment 25 by rjesup@jesup.org
*2014-07-25T04:41:59Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2ee16696f61e

---

## Comment 26 by kwierso@gmail.com
*2014-07-25T23:06:09Z*

https://hg.mozilla.org/mozilla-central/rev/2ee16696f61e

---

## Comment 27 by rjesup@jesup.org
*2014-07-27T19:48:26Z*

Comment on attachment 8461643
Dispatch using NS_DISPATCH_SYNC

Approval Request Comment
[Feature/regressing bug #]: N/A

[User impact if declined]: No GMP crashreporter in Aurora/33

[Describe test coverage new/current, TBPL]: Marked test for GMP plugins for uplift; this gets called on every plug invocation

[Risks and why]: Failures if bug 1041232 isn't landed on Aurora first

[String/UUID change made/needed]: None

---

## Comment 28 by rjesup@jesup.org
*2014-07-27T22:04:36Z*

NOTE: it appears that we need to land bug 1041232 and this bug on Aurora to stop Aurora (especially Mac) crashes

---

## Comment 29 by rjesup@jesup.org
*2014-07-30T15:59:36Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/a107c16ebe66

---

## Comment 30 by rjesup@jesup.org
*2014-07-30T20:23:18Z*

*** Bug 1044249 has been marked as a duplicate of this bug. ***

---

## Comment 31 by u279076@disabled.tld
*2014-08-11T21:43:07Z*

Nils, could you please verify this is fixed? It's probably sufficient to verify via testing that bug 1044249 no longer reproduces.

---

## Comment 32 by drno@ohlmeier.org
*2014-08-12T20:47:50Z*

As we did not have exact procedure to reproduce the crashes I placed lots of manual H264 calls on pc_tes.html with FF 33 and 34 on Mac and Windows and I was not able to reproduce any crash any more.

---

## Comment 33 by u279076@disabled.tld
*2014-08-12T20:48:56Z*

Thanks for your help, Nils.

---
