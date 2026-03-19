# Comments for MOZILLA-821292

## Comment 0 by hskupin@gmail.com
*2012-12-13T14:30:25Z*

Firefox is showing a deadlock on shutdown running my pc video test on bug 796888. I haven't see this before the patch on bug 792175 landed.

Steps:
1. Apply my patch from bug 796888
2. Run make to update /dom/media code and tests
3. Run ./mach mochitest-plain dom/media/tests/mochitest

On shutdown you will notice a hang for more than a minute followed by a crash.

Apple report for a debug Nightly build:

Thread 19 Crashed:
0   XUL                           	0x00000001028a8497 mozilla::DeadlockDetector<mozilla::BlockingResourceBase::DeadlockDetectorEntry>::CheckAcquisition(mozilla::BlockingResourceBase::DeadlockDetectorEntry const*, mozilla::BlockingResourceBase::DeadlockDetectorEntry const*, mozilla::CallStack const&) + 71 (DeadlockDetector.h:402)
1   XUL                           	0x00000001028a7a12 mozilla::BlockingResourceBase::CheckAcquire(mozilla::CallStack const&) + 114 (BlockingResourceBase.cpp:105)
2   XUL                           	0x00000001028a7f7e mozilla::Mutex::Lock() + 30 (BlockingResourceBase.cpp:228)
3   XUL                           	0x000000010107d01b nsSocketTransportService::Dispatch(nsIRunnable*, unsigned int) + 107 (nsCOMPtr.h:764)
4   XUL                           	0x0000000102e88e24 mozilla::MediaPipeline::SendPacket(mozilla::TransportFlow*, void const*, int) + 372 (MediaPipeline.cpp:263)
5   XUL                           	0x0000000102e8afb3 mozilla::MediaPipeline::PipelineTransport::SendRtcpPacket(void const*, int) + 915 (MediaPipeline.cpp:518)
6   XUL                           	0x0000000102e4b86d non-virtual thunk to mozilla::WebrtcVideoConduit::SendRTCPPacket(int, void const*, int) + 93 (VideoConduit.cpp:597)
7   XUL                           	0x0000000102d840fb webrtc::ViESender::SendRTCPPacket(int, void const*, int) + 155 (vie_sender.cc:187)
8   XUL                           	0x0000000102d95323 webrtc::RTCPSender::SendRTCP(unsigned int, int, unsigned short const*, bool, unsigned long long) + 1251 (rtcp_sender.cc:1947)
9   XUL                           	0x0000000102d8d81d webrtc::ModuleRtpRtcpImpl::Process() + 605 (rtp_rtcp_impl.cc:1971)
10  XUL                           	0x0000000102d1c026 webrtc::ProcessThreadImpl::Process() + 294 (process_thread_impl.cc:183)
11  XUL                           	0x0000000102d1bcb9 webrtc::ProcessThreadImpl::Run(void*) + 9 (process_thread_impl.cc:138)
12  XUL                           	0x0000000102d465f1 webrtc::ThreadPosix::Run() + 161 (thread_posix.cc:361)
13  XUL                           	0x0000000102d46409 StartThread + 9 (thread_posix.cc:72)
14  libsystem_c.dylib             	0x00007fff894a38bf _pthread_start + 335
15  libsystem_c.dylib             	0x00007fff894a6b75 thread_start + 13

---

## Comment 1 by hskupin@gmail.com
*2012-12-13T14:31:58Z*

I have only tested on OS X given that I do not have a dev environment for other platforms.

This blocks us from landing our first peer connection test. Can we get this bug prioritized appropriately? Thanks.

---

## Comment 2 by ekr@rtfm.com
*2012-12-13T14:53:32Z*

This is a known issue.

The best thing to do here is to land the peerconnection tests anyway. Yes, they will crash, but they're still useful for command line testing, and since they are not landing on M-C, that doesn't really matter.

---

## Comment 3 by ekr@rtfm.com
*2012-12-17T20:31:52Z*

Created attachment 693064
Diagnose shutdown crash

---

## Comment 4 by ekr@rtfm.com
*2012-12-17T20:32:35Z*

The following patch when combined with the current patch for bug 8201012, runs this test cleanly on my machine.

---

## Comment 5 by ekr@rtfm.com
*2012-12-18T01:07:01Z*

Comment on attachment 693064
Diagnose shutdown crash

Review of attachment 693064:
-----------------------------------------------------------------

Can you see if this makes the audio stream receiving side shut down for you?

---

## Comment 6 by hskupin@gmail.com
*2012-12-18T10:40:46Z*

Comment on attachment 693064
Diagnose shutdown crash

This patch seems to depend on other changes which are not in mozilla-central yet. So I can't test it.

patching file media/mtransport/runnable_utils.h
Hunk #2 FAILED at 33
1 out of 2 hunks FAILED -- saving rejects to file media/mtransport/runnable_utils.h.rej
patching file media/webrtc/signaling/src/mediapipeline/MediaPipeline.h
Hunk #2 FAILED at 347
1 out of 2 hunks FAILED -- saving rejects to file media/webrtc/signaling/src/mediapipeline/MediaPipeline.h.rej

---

## Comment 7 by rjesup@jesup.org
*2012-12-18T14:01:35Z*

Per comment 4, it applies on top of the patch for bug 820102 (though ekr typoed the number).

---

## Comment 8 by hskupin@gmail.com
*2012-12-19T13:44:46Z*

Sorry that I missed that. I'm building now and will test in a bit.

---

## Comment 9 by hskupin@gmail.com
*2012-12-19T14:12:47Z*

This is strange. So I have applied both patches now and rebuilt the application. When I run the mochitests without the debugger Firefox always hangs on shutdown and crashes. But whenever I use gdb I don't see this hang/crash and the application exit immediately.

---

## Comment 10 by hskupin@gmail.com
*2012-12-19T17:37:49Z*

So this actually happens when you run at least two of the peer connection tests. Each one runs fine independently but causes this deadlock when run in sequence.

---

## Comment 11 by rjesup@jesup.org
*2012-12-20T20:01:14Z*

Comment on attachment 693064
Diagnose shutdown crash

Review of attachment 693064:
-----------------------------------------------------------------

Seems good, but note the test results from whimboo

::: media/webrtc/signaling/src/mediapipeline/MediaPipeline.h
@@ +353,5 @@
>                                            TrackRate rate,
>                                            TrackTicks offset,
>                                            uint32_t events,
> +                                          const MediaSegment& queued_media) {
> +    }

all the changes to this file seem moot....

---

## Comment 12 by ekr@rtfm.com
*2012-12-20T20:07:53Z*

Can you please supply a new crash report? The one above does not reflect 820102.

---

## Comment 13 by ekr@rtfm.com
*2012-12-21T14:23:26Z*

whimboo: I'm not following your description of how to reproduce this in c10. Can you please provide a recipe (preferably a command line) and a crash report?

---

## Comment 14 by ekr@rtfm.com
*2012-12-21T14:40:12Z*

Applying both this patch and the patch in 822158 appears to remove the crash.

whimboo, can you confirm?

---

## Comment 15 by ekr@rtfm.com
*2012-12-21T15:03:31Z*

Patch landed at:

https://hg.mozilla.org/integration/mozilla-inbound/rev/21409a401d75

This should fix the deadlock, but you may still see crashes until bug 822158 is fixed.

---

## Comment 16 by emorley@mozilla.com
*2012-12-21T16:15:48Z*

Backed out for conflicting with the backout of bug 820102:
https://hg.mozilla.org/integration/mozilla-inbound/rev/0134b2193fe5

---

## Comment 17 by Ms2ger@gmail.com
*2012-12-22T14:42:16Z*

https://hg.mozilla.org/mozilla-central/rev/3bb824035131

---

## Comment 18 by jsmith@mozilla.com
*2012-12-22T14:57:26Z*

Okay I'm confused. Was this backed out or did this land?

---

## Comment 19 by ekr@rtfm.com
*2012-12-22T15:54:25Z*

Backed out and then re-landed.

---

## Comment 20 by hskupin@gmail.com
*2012-12-23T22:26:55Z*

(In reply to Eric Rescorla (:ekr) from comment #13)
> whimboo: I'm not following your description of how to reproduce this in c10.
> Can you please provide a recipe (preferably a command line) and a crash
> report?

Run the in-tree mochitests via './mach mochitest-plain dom/media/tests/mochitest/' and you will notice.

:abr was also able to reproduce via bug 818714. So he might also be able to verify this is fixed while I'm away.

---

## Comment 21 by ekr@rtfm.com
*2012-12-23T23:40:15Z*

I don't see this on my machine and the above changes should fix it. Feel free to reopen if it appears again.

---

## Comment 22 by jsmith@mozilla.com
*2012-12-30T18:20:53Z*

in-testsuite+ since this already covered by an existing mochitest

---

## Comment 23 by dholbert@mozilla.com
*2013-01-17T00:55:45Z*

Landed a trivial followup to remove semicolon after "NS_INLINE_DECL_THREADSAFE_REFCOUNTING(Destructor);"
 https://hg.mozilla.org/integration/mozilla-inbound/rev/836eb526e5fe

(As shown by this MXR search, that macro doesn't take a semicolon at the end:
  https://mxr.mozilla.org/mozilla-central/search?string=NS_INLINE_DECL_THREADSAFE_REFCOUNTING
)

---

## Comment 24 by emorley@mozilla.com
*2013-01-17T10:53:17Z*

https://hg.mozilla.org/mozilla-central/rev/836eb526e5fe

---
