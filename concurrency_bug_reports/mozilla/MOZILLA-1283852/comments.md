# Comments for MOZILLA-1283852

## Comment 0 by jseward@acm.org
*2016-07-01T13:47:06Z*

TSan complains about double-checked locking in class nsThreadStartupEvent.
Following recent race removal across Gecko, this is now one of the more
frequently reported races in general surfing -- 3rd most common in a 
simple startup and load of gnome.org, kde.org and techcrunch.com in 3
tabs.

This was already discussed in bug 848331.  The conclusion there was to
ignore it, but

(1) double-checked locking is known to be broken in C++, and is
    undefined behaviour per C++11

(2) it adds noise/confusion to our efforts to achieve a Gecko with no
    dynamically observable races.

I'd rather collect information about what performance this is buying us,
if any, and if minimal or none, remove the double checked locking.

---

## Comment 1 by jseward@acm.org
*2016-07-01T13:49:15Z*

Created attachment 8767170
TSan complaint, one of several

---

## Comment 2 by froydnj+bz@gmail.com
*2016-07-01T13:56:40Z*

Is that "double-checked locking is broken in C++ if you do it wrong" (i.e. without appropriate instructions and memory barriers) or "double-checked locking is broken, period"?

If it's the former, we can fix that; we have the technology...

---

## Comment 3 by jseward@acm.org
*2016-07-02T11:52:00Z*

(In reply to Nathan Froyd [:froydnj] from comment #2)
> Is that "double-checked locking is broken in C++ if you do it wrong" (i.e.
> without appropriate instructions and memory barriers)

Ah, I meant the first, really.  Yes.  I later thought of that too.

That said .. the optimisation seems to me to be pointless.  I added debug
printing as shown in the patch below, and ran my working session (122 tabs)
on it for about half an hour.  There were 3 processes involved, 10459, 10740
and 10762.  Results are:

10459: 82 calls to Wait(), 6 early exits via "// Maybe avoid locking..."
10740: 15 calls to Wait(), 2 early exits
10762: 19 calls to Wait(), 3 early exits

That, spread over a half hour of surfing.  I think we'd need a call rate
at least 4 orders of magnitude higher before any performance effects were
even detectable.

Do we know of any potential scenarios where nsThreadStartupEvent::Wait() will get
called very much more frequently?  If not, I propose simply to delete the shortcut.

-------------------

diff --git a/xpcom/threads/nsThread.cpp b/xpcom/threads/nsThread.cpp
--- a/xpcom/threads/nsThread.cpp
+++ b/xpcom/threads/nsThread.cpp
@@ -186,32 +186,35 @@ NS_INTERFACE_MAP_BEGIN(nsThread)
     static nsThreadClassInfo sThreadClassInfo;
     foundInterface = static_cast<nsIClassInfo*>(&sThreadClassInfo);
   } else
 NS_INTERFACE_MAP_END
 NS_IMPL_CI_INTERFACE_GETTER(nsThread, nsIThread, nsIThreadInternal,
                             nsIEventTarget, nsISupportsPriority)
 
 //-----------------------------------------------------------------------------
-
+static int nWaitCalls = 0;
+static int nWaitAvoid = 0;
 class nsThreadStartupEvent : public Runnable
 {
 public:
   nsThreadStartupEvent()
     : mMon("nsThreadStartupEvent.mMon")
     , mInitialized(false)
   {
   }
 
   // This method does not return until the thread startup object is in the
   // completion state.
   void Wait()
   {
+    fprintf(stderr, "QQQQ %d nWaitCalls %d\n", getpid(), ++nWaitCalls);
     if (mInitialized) {
       // Maybe avoid locking...
+      fprintf(stderr, "QQQQ %d nWaitAvoid %d\n", getpid(), ++nWaitAvoid);
       return;
     }
 
     ReentrantMonitorAutoEnter mon(mMon);
     while (!mInitialized) {
       mon.Wait();
     }
   }

---

## Comment 4 by jseward@acm.org
*2016-07-06T12:56:32Z*

Created attachment 8768384
bug1283852-1.cset

Removes the "optimisation" as it appears to be unnecessary.

---

## Comment 5 by froydnj+bz@gmail.com
*2016-07-06T13:04:12Z*

Comment on attachment 8768384
bug1283852-1.cset

Review of attachment 8768384:
-----------------------------------------------------------------

Sure.

---

## Comment 6 by pulsebot@bmo.tld
*2016-07-11T12:15:34Z*

Pushed by jseward@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/c4079d4ede18
TSan: data race on nsThreadStartupEvent::mInitialized. r=nfroyd.

---

## Comment 7 by kwierso@gmail.com
*2016-07-11T20:57:09Z*

https://hg.mozilla.org/mozilla-central/rev/c4079d4ede18

---
