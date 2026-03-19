# Comments for MOZILLA-1472018

## Comment 0 by madperson@gmx.at
*2018-06-28T21:47:04Z*

This bug was filed from the Socorro interface and is
report bp-27d35015-6c37-463e-8572-7caa90180628.
=============================================================

Top 10 frames of crashing thread:

0 ntdll.dll KiFastSystemCallRet 
1 ntdll.dll ZwWaitForKeyedEvent 
2 ntdll.dll RtlpWaitCouldDeadlock 
3 mozglue.dll mozilla::detail::MutexImpl::lock mozglue/misc/Mutex_windows.cpp:27
4 xul.dll mozilla::dom::WebCryptoThreadPool::DispatchInternal dom/crypto/WebCryptoThreadPool.cpp:67
5 xul.dll mozilla::dom::WebCryptoTask::DispatchWithPromise dom/crypto/WebCryptoTask.cpp:361
6 xul.dll mozilla::dom::SubtleCrypto::Digest dom/base/SubtleCrypto.cpp:99
7 xul.dll static bool mozilla::dom::SubtleCryptoBinding::digest dom/bindings/SubtleCryptoBinding.cpp:5897
8 xul.dll static class JSFlatString* FinishStringFlat<unsigned char, mozilla::Vector<unsigned char, 64, js::TempAllocPolicy> > js/src/util/StringBuffer.cpp:95
9 xul.dll static bool mozilla::dom::SubtleCryptoBinding::digest_promiseWrapper dom/bindings/SubtleCryptoBinding.cpp:5911

=============================================================

this shutdowncrash is regressing on windows since firefox 61.0b6 - this apparently started with the changes from bug 1364624.

hi eric, could you steer this bug into the right direction as well? thnx

---

## Comment 1 by ericrahm+bz@gmail.com
*2018-06-28T22:24:25Z*

In bug 1364624 we switched over to SRWLock which doesn't allow for re-entrancy (generally speaking mozilla::Mutex never officially supported re-entrancy). DispatchInternal is attempting to acquire mMutex [1]. Shutdown also wants the lock [2]. What's most likely happening is:

#1 - Shutdown is called, it grabs the mutex
#2 - There's already a WebCrypto task in the queue
#3 - We call mThreadPool->Shutdown
#4 - That calls Thread->Shutdown on each thread in the pool [3]
#5 - They process some events during shutdown waiting for an ack [4]

I think the solution is to just scope the lock in WebCryptoThreadPool::Shutdown.

[1] https://searchfox.org/mozilla-central/rev/d2966246905102b36ef5221b0e3cbccf7ea15a86/dom/crypto/WebCryptoThreadPool.cpp#67
[2] https://searchfox.org/mozilla-central/rev/d2966246905102b36ef5221b0e3cbccf7ea15a86/dom/crypto/WebCryptoThreadPool.cpp#88
[3] https://searchfox.org/mozilla-central/rev/d2966246905102b36ef5221b0e3cbccf7ea15a86/xpcom/threads/nsThreadPool.cpp#346-348
[4] https://searchfox.org/mozilla-central/rev/d2966246905102b36ef5221b0e3cbccf7ea15a86/xpcom/threads/nsThread.cpp#797-801

---

## Comment 2 by ericrahm+bz@gmail.com
*2018-06-28T22:36:15Z*

Created attachment 8988625
Limit the lock scope in WebCryptoThreadPool::Shutdown

In bug 1364624 we switched over to SRWLock on Windows for our internal
implementation of mozilla::Mutex. This doesn't allow for re-entrancy. The
WebCryptThreadPool shutdown code has potential for re-entrancy due to the
spinning of the main thread event loop while shutting down the worker threads.

By limiting the scope of the lock protecting mPool during shutdown we can avoid
the re-entrancy.

Boris feel free to redirect, but as far as I can tell you're the only person
left around that has looked at this code.

---

## Comment 3 by bzbarsky@mit.edu
*2018-06-29T00:00:15Z*

Comment on attachment 8988625
Limit the lock scope in WebCryptoThreadPool::Shutdown

> WebCryptThreadPool shutdown code has potential for re-entrancy due to the

WebCryptoThreadPool.

So I'm trying to understand why Shutdown is taking the mutex at all.  It would be good to document that.

In particular, it looks to me like nsThreadPool::Dispatch does an unsynchronized mShutdown check up front and then proceeds to queue the event.  Queueing the event (nsThreadPool::PutEvent) does do another mShutdown check under a lock on the threadpools mMutex, and nsThreadPool::Shutdown also holds that mutex immediately, so PutEvent would fail out if we manage to call Shutdown() before we get to it.  If the Dispatch is without DISPATCH_SYNC, then that's all there is to it: we'll return success from Dispatch(), but not actually queue the event; what that means depends on the caller.

With DISPATCH_SYNC, we can end up in a situation where we enter Dispatch() then on a different thread do Shutdown(), fail to queue the event, and then spin forever in the SpinEventLoopUntil that nsThreadPool::Dispatch does.  The only good news is that WebCryptoThreadPool::DispatchInternal doesn't use DISPATCH_SYNC.

So back to what the mutex is protecting against.  I suppose we could land in Shutdown with a null mPool, and then have construction of it start on a background thread in WebCryptoThreadPool::DispatchInternal, and then we'd maybe end up doing Shutdown on it while it's trying to dispatch?  Is that what we're trying to avoid?  But in the new setup, if the pool gets set up after we drop the mutex we would just end up with a pool we never shut down, which also seems bad...

I guess we could have this problem in the old code too, if we entered Shutdown with a null mPool and then processed DispatchInternal after Shutdown finished?

---

## Comment 4 by bzbarsky@mit.edu
*2018-06-29T00:00:53Z*

And yes, I know I reviewed this code initially....

---

## Comment 5 by ericrahm+bz@gmail.com
*2018-06-29T00:54:59Z*

(In reply to Boris Zbarsky [:bz] (no decent commit message means r-) from comment #3)
> Comment on attachment 8988625
> Limit the lock scope in WebCryptoThreadPool::Shutdown
> 
> > WebCryptThreadPool shutdown code has potential for re-entrancy due to the
> 
> WebCryptoThreadPool.
> 
> So I'm trying to understand why Shutdown is taking the mutex at all.  It
> would be good to document that.
> 
> In particular, it looks to me like nsThreadPool::Dispatch does an
> unsynchronized mShutdown check up front and then proceeds to queue the
> event.  Queueing the event (nsThreadPool::PutEvent) does do another
> mShutdown check under a lock on the threadpools mMutex, and
> nsThreadPool::Shutdown also holds that mutex immediately, so PutEvent would
> fail out if we manage to call Shutdown() before we get to it.  If the
> Dispatch is without DISPATCH_SYNC, then that's all there is to it: we'll
> return success from Dispatch(), but not actually queue the event; what that
> means depends on the caller.

I think at least in debug builds we'll assert due to an already_AddRefed not getting consumed.

> With DISPATCH_SYNC, we can end up in a situation where we enter Dispatch()
> then on a different thread do Shutdown(), fail to queue the event, and then
> spin forever in the SpinEventLoopUntil that nsThreadPool::Dispatch does. 
> The only good news is that WebCryptoThreadPool::DispatchInternal doesn't use
> DISPATCH_SYNC.

Indeed, bug 1469603, comment 1 is an example of DISPATCH_SYNC causing issues.

> So back to what the mutex is protecting against.  I suppose we could land in
> Shutdown with a null mPool, and then have construction of it start on a
> background thread in WebCryptoThreadPool::DispatchInternal, and then we'd
> maybe end up doing Shutdown on it while it's trying to dispatch? Is that
> what we're trying to avoid?  But in the new setup, if the pool gets set up
> after we drop the mutex we would just end up with a pool we never shut down,
> which also seems bad...

AFAICT the mutex is intended to protect the *creation* of `mPool` as Dispatch can be called from any thread.

> I guess we could have this problem in the old code too, if we entered
> Shutdown with a null mPool and then processed DispatchInternal after
> Shutdown finished?

I noticed this when I was writing the patch but decided we're no worse than before, we just won't deadlock now. If we want to fix this now we'd could probably add a mShutdown flag that would prevent attempting to create mPool in DispatchInternal.

---

## Comment 6 by bzbarsky@mit.edu
*2018-06-29T03:02:45Z*

> AFAICT the mutex is intended to protect the *creation* of `mPool`

Right, this makes sense.

I guess my point was: why do we need a mutex in Shutdown at all?  As things stand, I don't think we do.

I do think it makes sense to add an mShutdown flag to WebCryptoThreadPool and check it under the mutex in DispatchInternal.  Then in WebCryptoThreadPool::Shutdown we would take the mutex, set the mShutdown flag, release the mutex, then go ahead and do mPool->Shutdown() if mPool is non-null; at that point we can't get any more creation of the pool, right?

Are you willing to do that?

---

## Comment 7 by ericrahm+bz@gmail.com
*2018-06-29T19:12:29Z*

Created attachment 8988851
Limit the lock scope in WebCryptoThreadPool::Shutdown

In bug 1364624 we switched over to SRWLock on Windows for our internal
implementation of mozilla::Mutex. This doesn't allow for re-entrancy. The
WebCryptoThreadPool shutdown code has potential for re-entrancy due to the
spinning of the main thread event loop while shutting down the worker threads.

By limiting the scope of the lock protecting mPool during shutdown we can avoid
the re-entrancy. Addtionally we track the shutdown status to avoid dispatching
events once shutdown has started.

---

## Comment 8 by bzbarsky@mit.edu
*2018-06-29T19:26:35Z*

Comment on attachment 8988851
Limit the lock scope in WebCryptoThreadPool::Shutdown

Thank you!

---

## Comment 9 by ericrahm+bz@gmail.com
*2018-06-29T21:20:25Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/862315b16bb7005abf7767f17ca2cec911dd2a0c
Bug 1472018 - Limit the lock scope in WebCryptoThreadPool::Shutdown. r=bz

---

## Comment 10 by apavel@mozilla.com
*2018-06-30T10:03:28Z*

https://hg.mozilla.org/mozilla-central/rev/862315b16bb7

---

## Comment 11 by ryanvm@gmail.com
*2018-07-02T14:15:51Z*

No crashes on Nightly since this landed. Please request Beta/Release/ESR60 approval on this when you get a chance.

---

## Comment 12 by ericrahm+bz@gmail.com
*2018-07-02T17:30:30Z*

Comment on attachment 8988851
Limit the lock scope in WebCryptoThreadPool::Shutdown

[Approval Request Comment]
If this is not a sec:{high,crit} bug, please state case for ESR consideration:
User impact if declined: Shutdown hangs.
Fix Landed on Version: 63
Risk to taking this patch (and alternatives if risky): Low, this just limits the usage of a lock during shutdown to avoid re-entrant deadlocking.
String or UUID changes made by this patch: N/A

See https://wiki.mozilla.org/Release_Management/ESR_Landing_Process for more info.

Approval Request Comment
[Feature/Bug causing the regression]: Bug 1371435
[User impact if declined]: Shutdown hangs.
[Is this code covered by automated tests?]: Yes.
[Has the fix been verified in Nightly?]: Yes.
[Needs manual test from QE? If yes, steps to reproduce]: No.
[List of other uplifts needed for the feature/fix]: N/A
[Is the change risky?]: Low risk.
[Why is the change risky/not risky?]: 
This just limits the usage of a lock during shutdown to avoid re-entrant deadlocking.
[String changes made/needed]: N/A

---

## Comment 13 by ryanvm@gmail.com
*2018-07-02T20:21:53Z*

Comment on attachment 8988851
Limit the lock scope in WebCryptoThreadPool::Shutdown

Cleanup some new shutdown hangs introduced by bug 1364624. Approved for 62.0b6 and 61.0.1.

---

## Comment 14 by ryanvm@gmail.com
*2018-07-02T20:23:08Z*

https://hg.mozilla.org/releases/mozilla-release/rev/d7133ef39f36

---

## Comment 15 by aiakab@mozilla.com
*2018-07-03T15:13:35Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/fb489313aa89

---

## Comment 16 by ryanvm@gmail.com
*2018-07-15T16:44:29Z*

Crashes are completely eliminated from Beta and Release \m/

---

## Comment 17 by ryanvm@gmail.com
*2018-07-15T16:44:44Z*

Comment on attachment 8988851
Limit the lock scope in WebCryptoThreadPool::Shutdown

Approved for ESR 60.2 as well.

---

## Comment 18 by ryanvm@gmail.com
*2018-07-15T16:48:35Z*

https://hg.mozilla.org/releases/mozilla-esr60/rev/5ece581f9c7b

---
