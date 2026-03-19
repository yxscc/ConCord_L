# Comments for MOZILLA-916753

## Comment 0 by bzbarsky@mit.edu
*2013-09-16T12:39:20Z*

I got up this morning to Firefox being frozen.  When I sampled it, all mainthread samples were under __psynch_mutexwait when acquiring the lock in JSRuntime::triggerOperationCallback.

The attachment has the stacks for all threads.

I assume we somehow deadlocked on this lock...

---

## Comment 1 by bzbarsky@mit.edu
*2013-09-16T12:40:04Z*

Created attachment 805265
Stacks

---

## Comment 2 by jdemooij@mozilla.com
*2013-09-16T12:42:04Z*

This could be the same issue as bug 916531... Unfortunately I don't see a useful stack there so it's hard to say for sure.

---

## Comment 3 by bzbarsky@mit.edu
*2013-09-16T12:51:40Z*

And indeed.  The mainthread stack has CodeGenerator::link (which locks the operation callback lock) calling newCode (done while the lock is held), which ends up allocating an arena, which ends up calling TriggerZoneGC (inlined?) which does TriggerOperationCallback (also inlined?).

The AutoLockForOperationCallback in link() was added in bug 864220, looks like.

---

## Comment 4 by jdemooij@mozilla.com
*2013-09-16T12:56:02Z*

Thanks Boris, requesting needinfo from bhackett to make sure we don't forget about this.

---

## Comment 5 by bzbarsky@mit.edu
*2013-09-16T12:57:16Z*

Bug 916531 does have stacks.  See the breakpad incidents, and show all threads.  They look unrelated to this issue.

---

## Comment 6 by bhackett1024@gmail.com
*2013-09-16T14:30:34Z*

Created attachment 805311
patch

We need to prevent the main thread from trying to reenter the operation callback lock, and in this case can't really do so when allocating the IonCode as that allocation happens in the same call that allocates the code memory from the Ion executable allocator (accesses to which need to be protected by the operation callback lock).  The cleanest solution seems to be to make rt->currentThreadOwnsOperationCallbackLock() available to release builds, and just avoid triggering GCs when allocating in such cases.

---

## Comment 7 by bzbarsky@mit.edu
*2013-09-16T14:34:27Z*

Comment on attachment 805311
patch

Is PR_GetCurrentThread cheap enough or AutoLockForOperationCallback rare enough?

---

## Comment 8 by bhackett1024@gmail.com
*2013-09-16T14:35:59Z*

(In reply to Boris Zbarsky [:bz] from comment #7)
> Comment on attachment 805311
> patch
> 
> Is PR_GetCurrentThread cheap enough or AutoLockForOperationCallback rare
> enough?

Both.

---

## Comment 9 by jdemooij@mozilla.com
*2013-09-16T16:23:25Z*

Comment on attachment 805311
patch

Review of attachment 805311:
-----------------------------------------------------------------

::: js/src/vm/Runtime.h
@@ -737,1 @@
>              rt->operationCallbackOwner = PR_GetCurrentThread();

Can we JS_ASSERT(!rt->currentThreadOwnsOperationCallbackLock()) here, to turn this deadlock into an assertion failure next time?

---

## Comment 10 by bhackett1024@gmail.com
*2013-09-17T17:30:19Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/4bcf9b261b94

---

## Comment 11 by ryanvm@gmail.com
*2013-09-18T00:37:11Z*

https://hg.mozilla.org/mozilla-central/rev/4bcf9b261b94

---

## Comment 12 by ryanvm@gmail.com
*2013-09-19T18:04:54Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/290e1e44e8b3

---

## Comment 13 by avihpit@yahoo.com
*2013-09-24T03:38:04Z*

According to bug 918862, this bug supposedly caused some regressions:
- Inbound-non-pgo: TART (tab animations) on Ubuntu (3.4%), Ubuntu 64 (5.8%), TP5-optimized win8 (2.7%), Paint win8 (4.2%).
- Aurora (pgo?): TART Ubuntu 64 (9.4%), Ubuntu (5%), win XP (2.7%).

- Are these expected from this bug or can be explained in retrospective?
- Is this a legitimate price to pay for this bug? If not, can the cost be reduced?

---

## Comment 14 by bzbarsky@mit.edu
*2013-09-24T03:43:58Z*

> - Are these expected from this bug or can be explained in retrospective?

You're asking me?  Shouldn't you be asking Brian?

---
