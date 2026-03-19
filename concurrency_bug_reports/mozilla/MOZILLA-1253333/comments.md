# Comments for MOZILLA-1253333

## Comment 0 by rjesup@jesup.org
*2016-03-03T17:30:30Z*

The AsyncShutdown hang I started hitting in bug 1250934 was due to a race where NotifyFinished (from MSG) happened after MediaManager shuts down.  Calling Get() was causing a second MediaManager to be created, which we have an assert for in debug.

---

## Comment 1 by jib@mozilla.com
*2016-03-03T17:32:24Z*

MOZ_RELEASE_ASSERT is the bomb.

---

## Comment 2 by rjesup@jesup.org
*2016-03-03T17:33:01Z*

Created attachment 8726286
Don't cause a second MediaManager to be created if there's a race with NotifyFinished

MozReview-Commit-ID: J4GArKKncYx

---

## Comment 3 by jib@mozilla.com
*2016-03-03T17:38:00Z*

Comment on attachment 8726286
Don't cause a second MediaManager to be created if there's a race with NotifyFinished

Review of attachment 8726286:
-----------------------------------------------------------------

r=me. It's a little troubling knowing stuff is going on this late.

---

## Comment 4 by pulsebot@bmo.tld
*2016-03-07T21:46:36Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/42356eefad43

---

## Comment 5 by kwierso@gmail.com
*2016-03-09T00:07:29Z*

https://hg.mozilla.org/mozilla-central/rev/42356eefad43

---
