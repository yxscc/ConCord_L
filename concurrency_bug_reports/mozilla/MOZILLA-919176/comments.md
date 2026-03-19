# Comments for MOZILLA-919176

## Comment 0 by jruderman@gmail.com
*2013-09-21T15:20:14Z*

Created attachment 808171
stacks (gdb)

1. Reproduce any large leak, such as bug 914015 or bug 700768, in a debug build.

Result: Late in shutdown, crash [@ mozilla::DeadlockDetector::CheckAcquisition]

The first bad revision is:
changeset:   http://hg.mozilla.org/mozilla-central/rev/3456780c25fa
user:        Paul Adenot
date:        Mon Jan 28 19:22:37 2013 +0100
summary:     Bug 904617: Part 3 - Log latency, and adds a python script to understand the log r=padenot,jesup,ehugg

---

## Comment 1 by jruderman@gmail.com
*2013-09-21T15:24:26Z*

Created attachment 808177
bisect.txt

---

## Comment 2 by rjesup@jesup.org
*2013-09-21T15:31:25Z*

See bug 917419 - I believe the patch to change how the Latency logger is shut down should fix this

---

## Comment 3 by rjesup@jesup.org
*2013-09-21T15:33:37Z*

Bug 917491, sorry

---

## Comment 4 by roc@ocallahan.org
*2013-09-22T21:15:56Z*

Is this the same as bug 912180?

---

## Comment 5 by rjesup@jesup.org
*2013-09-23T00:22:56Z*

(In reply to Robert O'Callahan (:roc) (Mozilla Corporation) from comment #4)
> Is this the same as bug 912180?

No, this is a bug that can be triggered by a major leak like that and bug 917491.  I probably should move the patch from bug 917491 to here now that that bug is targeting the leak.  It's up for review to bsmedberg.

---

## Comment 6 by wootroot13@gmail.com
*2013-10-04T02:37:14Z*

Thanks!

---

## Comment 7 by rjesup@jesup.org
*2013-11-22T19:26:16Z*

Since bug 917491 is fixed, I assume we should close this one

---
