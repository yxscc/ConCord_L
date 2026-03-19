# Comments for MOZILLA-817841

## Comment 0 by rjesup@jesup.org
*2012-12-03T23:26:19Z*

We have a number of hard-to-reproduce reports of crashes due to a Release off-main-thread in ~MediaOperationRunnable(), which deletes a nsDOMMediaStream (which is a cycle-collected object, and thus main-thread only).

It tries to proxy to mainthread by resending itself there and letting the post-Run release kill it, but if MainThread runs *before* the off-main-thread Run() exists, it gets deleted off-main-thread (boom).

A better solution (though it means allocating) is to proxy to main thread just the Release() via NS_ProxyRelease().  This code isn't a performance hotspot so the alloc is not a big deal.

---

## Comment 1 by rjesup@jesup.org
*2012-12-03T23:27:32Z*

Created attachment 688006
Proxy deletion of nsDOMMediaStreams with NS_ProxyRelease()

---

## Comment 2 by rjesup@jesup.org
*2012-12-03T23:28:43Z*

Comment on attachment 688006
Proxy deletion of nsDOMMediaStreams with NS_ProxyRelease()

Seems to work fine for me; I don't have a working reproducible case (though p.franc does I think) so I can't verify it fixes the problem directly.

---

## Comment 3 by rjesup@jesup.org
*2012-12-04T05:59:24Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/d9bcbec33260

Once baked we should consider uplift to Aurora

---

## Comment 4 by jduell.mcbugs@gmail.com
*2012-12-04T06:22:29Z*

backed out (f88a7f4b3792) for compiler error (warning->error: comma at end of enum list) and relanded: (I hope that's acceptable procedure: wanted to make sure we don't repeat same problem on aurora/beta if we copy patch to them)

  https://hg.mozilla.org/integration/mozilla-inbound/rev/857e8fdd2d5d

---

## Comment 5 by rjesup@jesup.org
*2012-12-04T07:00:05Z*

As per IRC: thanks

---

## Comment 6 by hskupin@gmail.com
*2012-12-04T12:18:37Z*

Looks like bug 817976 is a dupe, right?

---

## Comment 7 by emorley@mozilla.com
*2012-12-04T15:26:01Z*

https://hg.mozilla.org/mozilla-central/rev/857e8fdd2d5d

---

## Comment 8 by jsmith@mozilla.com
*2012-12-04T16:32:44Z*

comment 2 implies there isn't a reproducible test case. If there is one, feel free to comment to explain it.

---

## Comment 9 by rjesup@jesup.org
*2012-12-04T17:04:10Z*

*** Bug 817976 has been marked as a duplicate of this bug. ***

---

## Comment 10 by hskupin@gmail.com
*2012-12-04T18:51:04Z*

Test cases from crash reports are:

http://mozilla.github.com/webrtc-landing/gum_test.html
http://alexandre.alapetite.fr/doc-alex/html5-webcam/
https://apprtc.appspot.com/
http://mozilla.github.com/webrtc-landing/pc_test.html

---

## Comment 11 by jsmith@mozilla.com
*2012-12-04T18:55:08Z*

Sounds like the best course of action here is probably then is to only reopen if we reproduce this crash again. It looks like the URLs in comment 10 imply that general gum usage could reproduce this.

---

## Comment 12 by p.franc@gmail.com
*2012-12-09T21:11:12Z*

I can not reproduce this particular crash anymore with current nightly.

---

## Comment 13 by jsmith@mozilla.com
*2013-03-29T01:59:02Z*

Already fixed at this point, no need to get a reduced test case here.

---
