# Comments for MOZILLA-1311702

## Comment 0 by jcoppeard@mozilla.com
*2016-10-20T14:38:50Z*

When I first tried to land the fix for bug 1309615 it got backed out for triggering a deadlock.  I updated the patch and pushed again but the deadlock was an pre-existing issue that was caused by bug 1291292, and is still present in FF 51.  I should probably have split this out into a separate bug at the time.

---

## Comment 1 by jcoppeard@mozilla.com
*2016-10-20T14:45:47Z*

Created attachment 8802923
bug1311702-nursery-resize-deadlock

The problem is in Nursery::updateNumChunksLocked where we have a AutoMaybeStartBackgroundAllocation while we already hold the GC lock.  The destructor of AutoMaybeStartBackgroundAllocation calls GCRuntime::startBackgroundAllocTaskIfIdle which takes the helper thread state lock.  We need to ensure a consistent lock ordering between these two locks to prevent the possibility of deadlock.  Elsewhere we only take the GC lock after taking the helper thread state lock so we need observe that ordering here too.  This just means moving AutoMaybeStartBackgroundAllocation up into the callers until it's outside the scope of AutoLockGC.

---

## Comment 2 by sphink@gmail.com
*2016-10-20T16:08:08Z*

Comment on attachment 8802923
bug1311702-nursery-resize-deadlock

Review of attachment 8802923:
-----------------------------------------------------------------

Would tsan catch something like this? Does it monitor lock orderings? I really ought to fix up that build, in case it's already detecting this case.

---

## Comment 3 by sphink@gmail.com
*2016-10-20T16:09:46Z*

Ah. It's there, but experimental (as of Aug 2015).

TSAN_OPTIONS=detect_deadlocks=1

---

## Comment 4 by jcoppeard@mozilla.com
*2016-10-20T16:20:40Z*

(In reply to Steve Fink [:sfink] [:s:] from comment #3)
Interesting!  We should try and turn this on if possible.

---

## Comment 5 by jcoppeard@mozilla.com
*2016-10-20T16:22:20Z*

Comment on attachment 8802923
bug1311702-nursery-resize-deadlock

Approval Request Comment
[Feature/regressing bug #]: Bug 1291292.
[User impact if declined]: Potential hang.
[Describe test coverage new/current, TreeHerder]: This fix has been on m-c since 14th October as part of the fix for bug 1309615.
[Risks and why]: Low.
[String/UUID change made/needed]: None.

---

## Comment 6 by gchang@mozilla.com
*2016-10-21T02:51:40Z*

Comment on attachment 8802923
bug1311702-nursery-resize-deadlock

Fix a potential hang issue. Take it in 51 aurora.

---

## Comment 7 by ryanvm@gmail.com
*2016-10-21T03:10:43Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/903cce16fa75

---
