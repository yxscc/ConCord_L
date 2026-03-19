# Comments for MOZILLA-763013

## Comment 0 by jvarga@igalia.com
*2012-06-08T19:28:24Z*

nsAsyncStreamCopier::AsyncCopy() calls NS_AsyncCopy()
The background thread can copy the stream so quickly that it calls the complete callback before NS_AsyncCopy() finishes.

So the main thread calls NS_AsyncCopy() and executes:
*aCopierCtx = static_cast<nsISupports*>(
              static_cast<nsIRunnable*>(copier));

context switch

The background thread finishes copying, calls nsAsyncStreamCopier::OnAsyncCopyComplete() and then nsAsyncStreamCopier::Complete()
which executes:
MutexAutoLock lock(mLock);
mCopierCtx = nsnull;

context switch

The main thread executes:
NS_ADDREF(*aCopierCtx);
which is now null


Testing a fix on try ...

---

## Comment 1 by jvarga@igalia.com
*2012-06-08T19:36:47Z*

seems like there's a similar bug filed already, bug 559927

---

## Comment 2 by jvarga@igalia.com
*2012-06-09T10:58:48Z*

Created attachment 631648
fix

---

## Comment 3 by jvarga@igalia.com
*2012-06-09T10:59:12Z*

the fix passed on try

---

## Comment 4 by jvarga@igalia.com
*2012-06-09T11:11:19Z*

we need this to fix bug 762024

---

## Comment 5 by jvarga@igalia.com
*2012-06-10T05:05:34Z*

http://hg.mozilla.org/mozilla-central/rev/72419c5d84df

---

## Comment 6 by jvarga@igalia.com
*2012-06-10T05:09:24Z*

*** Bug 559927 has been marked as a duplicate of this bug. ***

---
