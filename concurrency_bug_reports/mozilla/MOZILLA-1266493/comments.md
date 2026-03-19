# Comments for MOZILLA-1266493

## Comment 0 by jseward@acm.org
*2016-04-21T17:46:21Z*

From a quick look, it appears that nsPACMan::mShutdown is used to 
tell the "Proxy R~olution" thread when to quit, without any attempt
at synchronisation.

STR: do a TSan enabled build.  Then:

TSAN_OPTIONS=suppressions=/home/sewardj/MOZ/SUPPS/tsan-empty.txt DISPLAY=:1.0 \
   ./mach xpcshell-test --sequential --log-mach - \
   netwerk/test/unit/test_bug586908.js 2>&1 \
   | grep SUMMARY

It isn't always reported, but is quite often.

---

## Comment 1 by jseward@acm.org
*2016-04-21T17:47:26Z*

Created attachment 8743965
race-nsPACMan

TSan complaints

---

## Comment 2 by valentin.gosu@gmail.com
*2016-04-22T09:42:18Z*

Daniel, I'm assigning this to you for now. If you don't have time for it, let me know and I'll try to get to it.

---

## Comment 3 by daniel@haxx.se
*2016-05-02T11:38:51Z*

Created attachment 8747660
0001-bug-1266493-only-shutdown-on-main-thread-to-avoid-ra.patch

There are a bunch of asserts in the code that is supposed to trigger when tried to shutdown from the wrong (non-main) thread.

I'm suggesting a patch that moves the thread-check from the destructor to the shutdown method as that's used from multiple threads already.

I personally don't have any TSan-enabled build up atm, so I've not actually race tested this approach.

---

## Comment 4 by valentin.gosu@gmail.com
*2016-05-02T12:34:50Z*

Comment on attachment 8747660
0001-bug-1266493-only-shutdown-on-main-thread-to-avoid-ra.patch

Review of attachment 8747660:
-----------------------------------------------------------------

::: netwerk/base/nsPACMan.cpp
@@ +333,5 @@
>  {
> +  if (!NS_IsMainThread()) {
> +    // only shutdown on the main thread
> +    RefPtr<ShutdownThread> runnable = new ShutdownThread(mPACThread);
> +    NS_DispatchToMainThread(runnable);

Are you sure this is what we want?
Shouldn't we call dispatch a call to nsPACMan::Shutdown on the main thread, instead of just shutting down the thread?
Otherwise, can you add some comments explaining how the PACMan shutdown is supposed to work?

---

## Comment 5 by mcmanus@ducksong.com
*2016-05-02T13:34:32Z*

I think you just need to make mShutdown atomic,relaxed here..

---

## Comment 6 by daniel@haxx.se
*2016-05-02T21:24:19Z*

> I think you just need to make mShutdown atomic

Ah yes, that is indeed simpler. Thanks!

---

## Comment 7 by daniel@haxx.se
*2016-05-02T21:34:38Z*

Created attachment 8747952
v2-0001-bug-1266493-make-mShutdown-atomic-to-avoid-race-r.patch

Scrap the complicated first approach. Here's an updated version: a very small change that just makes mShutdown atomic

---

## Comment 8 by pulsebot@bmo.tld
*2016-05-03T21:31:26Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/b5eb49f785a2

---

## Comment 9 by cbook@mozilla.com
*2016-05-04T09:59:17Z*

https://hg.mozilla.org/mozilla-central/rev/b5eb49f785a2

---
