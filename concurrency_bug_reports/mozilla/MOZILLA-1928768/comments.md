# Comments for MOZILLA-1928768

## Comment 0 by nika@thelayzells.com
*2024-11-01T23:13:41Z*

Us spinning a nested event loop while holding a mutex is the cause of bug 1924819. We should add some checks to prevent issues like this in the future.

---

## Comment 1 by nika@thelayzells.com
*2024-11-01T23:40:20Z*

Created attachment 9434948
Bug 1928768 - Assert we're not holding a lock while spinning the event loop, r=#xpcom-reviewers!


This currently requires exceptions due to bug 1928770 and bug 1928772, which
are done using hard-coded allowed lock names. In addition, reentrant monitors
and recursive mutexes are allowed, as they don't lead to a direct deadlock, and
flag locks such as ChannelEventQueue::mRunningMutex.

---

## Comment 2 by pulsebot@bmo.tld
*2024-11-18T17:31:10Z*

Pushed by nlayzell@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/dcec3ac44ced
Assert we're not holding a lock while spinning the event loop, r=xpcom-reviewers,jstutte

---

## Comment 3 by pstanciu@mozilla.com
*2024-11-19T05:21:12Z*

https://hg.mozilla.org/mozilla-central/rev/dcec3ac44ced

---
