# Comments for MOZILLA-1011214

## Comment 0 by rjesup@jesup.org
*2014-05-15T20:42:46Z*

Created attachment 8423390
deadlock

This may well be the cause of the problems in bug 1003749, since with the patch I can make multiple calls without rebooting.

Alfredo, you should try this patch and see if the problem goes away. I'll note you told me that you saw the problem in pure gUM though, with no H264 encoder, so this may merely get rid of the "fails every time" aspect of that problem.

---

## Comment 1 by jolin@mozilla.com
*2014-05-16T04:16:04Z*

Comment on attachment 8423390
deadlock

Review of attachment 8423390:
-----------------------------------------------------------------

LGTM. Thanks!

---

## Comment 2 by rjesup@jesup.org
*2014-05-16T08:39:06Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/c8e329647317

---

## Comment 3 by ayang@mozilla.com
*2014-05-16T09:18:52Z*

The normal "Hang up" is ok with this patch.
The bug is still there if you kill the tab directly. (without pressing hangout button)

---

## Comment 4 by rjesup@jesup.org
*2014-05-16T09:50:48Z*

That may be (very likely is) a different bug about failure to release something; please file a bug on that issue.

---

## Comment 5 by ayang@mozilla.com
*2014-05-16T11:01:06Z*

Bug 1003749 has updated title "Can't consistently reopen audio device", that's the bug for this symptom.

---

## Comment 6 by ryanvm@gmail.com
*2014-05-16T19:00:28Z*

https://hg.mozilla.org/mozilla-central/rev/c8e329647317

---

## Comment 7 by ayang@mozilla.com
*2014-05-20T02:38:21Z*

*** Bug 1003749 has been marked as a duplicate of this bug. ***

---
