# Comments for MOZILLA-1346356

## Comment 0 by mstange.moz@gmail.com
*2017-03-10T19:40:45Z*

Example call stacks:

> [...]
> NS_InvokeByIndex
> nsProfiler::StopProfiler
> profiler_stop
> locked_profiler_stop <-- !!
> nsObserverService::NotifyObservers
> SharedStub
> PrepareAndDispatch
> nsXPCWrappedJSClass::CallMethod
> JS_CallFunctionValue
> js::Call
> [... js stuff]
> mozilla::dom::Element::SetAttr
> mozilla::dom::Element::SetAttrAndNotify
> nsNodeUtils::AttributeChanged
> mozilla::PresShell::AttributeChanged
> mozilla::GeckoRestyleManager::AttributeChanged
> nsImageBoxFrame::AttributeChanged
> mozilla::PresShell::FrameNeedsReflow
> nsRefreshDriver::AddLayoutFlushObserver
> profiler_get_backtrace
> PR_Lock

> [...]
> mozilla::dom::ContentChild::RecvStopProfiler
> profiler_stop
> locked_profiler_stop <-- !!
> nsObserverService::NotifyObservers
> SharedStub
> PrepareAndDispatch
> nsXPCWrappedJSClass::CallMethod
> JS_CallFunctionValue
> js::Call
> js::InternalCallOrConstruct
> js::RunScript
> [... js stuff]
> js::jit::Bailout
> js::jit::BailoutIonToBaseline
> ProfilerJSEventMarker
> PR_Lock

---

## Comment 1 by n.nethercote@gmail.com
*2017-03-10T22:49:38Z*

Bleh. I'll take a look on Monday.

---

## Comment 2 by mstange.moz@gmail.com
*2017-03-11T23:10:24Z*

Created attachment 8846352
Bug 1346356 - Do not notify observers while gPSMutex is locked.

Observers that are implemented in JavaScript can trigger arbitrary
interactions with the profiler, most of which will attempt to lock gPSMutex
again, which would result in a deadlock.

This patch fixes profiler_start, profiler_stop, profiler_shutdown,
profiler_pause and profiler_resume.

It does not fix StreamJSON which notifies "profiler-subprocess" observers
while the mutex is locked. That notification is used as a way to synchronously
ask observers to add their JSON to the current place in the JSON buffer, so
moving it to a different place would break things. Luckily, our current
"profiler-subprocess" observers are in C++ code that currently does not try to
touch the profiler.

Review commit: https://reviewboard.mozilla.org/r/119408/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/119408/

---

## Comment 3 by mstange.moz@gmail.com
*2017-03-11T23:16:17Z*

Comment on attachment 8846352
Bug 1346356 - Do not notify observers while gPSMutex is locked.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/119408/diff/1-2/

---

## Comment 4 by n.nethercote@gmail.com
*2017-03-12T03:25:38Z*

Oh dear. I assigned this to myself and said I would look at it on Monday, but I ended up looking at it yesterday and writing some patches. They are quite similar to yours, but do a bit more refactoring as well, and I fixed a leak I found along the way.

Also, I think yours misses the fact that profiler_init() calls profiler_start().

How about I upload them now for your consideration? They're a little under-tested, but I might as well show you them now given the circumstances.

---

## Comment 5 by n.nethercote@gmail.com
*2017-03-12T03:26:54Z*

Created attachment 8846385
(part 1) - Fix SamplerThread leak in profiler_start()

profiler_start() can call locked_profiler_stop(). In that case it must then
call SamplerThread::Join() in order to free the SamplerThread, but it currently
doesn't.

This patch adds such a call. It also marks locked_profiler_start() with
MOZ_MUST_USE to make this mistake less likely in the future.

---

## Comment 6 by n.nethercote@gmail.com
*2017-03-12T03:27:39Z*

Created attachment 8846386
(part 2) - Merge SamplerThread::Join() into ~SamplerThread()

SamplerThread::Join() is always called just before the SamplerThread object is
deleted. Might as well combine them.

---

## Comment 7 by n.nethercote@gmail.com
*2017-03-12T03:28:27Z*

Created attachment 8846387
(part 3) - Do most NotifyObserver() calls when gPSMutex is unlocked

Calling NotifyObserver() with gPSMutex locked is a bad idea; arbitrary code can
run in observers, which can easily include code that calls other profiler
functions that themselves lock gPSMutex, causing deadlock. This has been seen
in practise with locked_profiler_stop().

This patch moves all but one of the NotifyObserver() calls in platform.cpp to
after the sections where gPSMutex is locked. The remaining call (for the
"profiler-subprocess") is harmless, because it just calls a simple callback
implemented within platform.cpp, and hard to move.

In the future we plan to allow profiler_start() and profiler_stop() to be
called from different threads. When that happens, it will be possible for the
"profiler-start" and "profiler-stop" notifications to arrive out of order.
Unfortunately this seems difficult to avoid. (Well, recursive mutexes would
make this problem much easier, but we don't have those...)

---

## Comment 8 by n.nethercote@gmail.com
*2017-03-12T03:29:11Z*

Created attachment 8846388
(part 4) - Clean up notification in the profiler

This patch does the following.

- Introduces NotifyObservers() for the simple notification cases in
  platform.cpp.

- Removes profiler_lock() and profiler_unlock() because they do notifications
  that the profiler add-on no longer listens for.

---

## Comment 9 by n.nethercote@gmail.com
*2017-03-12T03:32:52Z*

It sounds like you have confirmed that this deadlock is the cause of bug 1273422? Good to know.

---

## Comment 10 by mstange.moz@gmail.com
*2017-03-12T03:35:59Z*

(In reply to Nicholas Nethercote [:njn] from comment #4)

Oh, oops. Well, I didn't spend very much time on it, and I trust your patches more than I trust mine. :)

(In reply to Nicholas Nethercote [:njn] from comment #9)
> It sounds like you have confirmed that this deadlock is the cause of bug
> 1273422? Good to know.

I'm not 100% certain but the log does say "###!!! ERROR: Potential deadlock detected:" so I think it's fairly likely.

Thanks for uploading your patches. On the other hand now I can't promise I'll look at them before Monday (your Tuesday)...

---

## Comment 11 by n.nethercote@gmail.com
*2017-03-12T03:51:49Z*

Comment on attachment 8846352
Bug 1346356 - Do not notify observers while gPSMutex is locked.

https://reviewboard.mozilla.org/r/119408/#review121304

I will r- because my changes subsume yours, and ultimately I think leave the code in a better state overall. Sorry for the overlap!

---

## Comment 12 by n.nethercote@gmail.com
*2017-03-12T03:54:02Z*

> Thanks for uploading your patches. On the other hand now I can't promise
> I'll look at them before Monday (your Tuesday)...

It's a public holiday here on Monday anyway :)

---

## Comment 13 by mstange.moz@gmail.com
*2017-03-13T22:25:35Z*

Comment on attachment 8846385
(part 1) - Fix SamplerThread leak in profiler_start()

Review of attachment 8846385:
-----------------------------------------------------------------

::: tools/profiler/core/platform.cpp
@@ +2359,4 @@
>    LOG("END   profiler_start");
>  }
>  
> +static MOZ_MUST_USE SamplerThread*

Nice, I was about to suggest adding a MOZ_MUST_USE here.

---

## Comment 14 by mstange.moz@gmail.com
*2017-03-13T22:36:29Z*

Comment on attachment 8846387
(part 3) - Do most NotifyObserver() calls when gPSMutex is unlocked

Review of attachment 8846387:
-----------------------------------------------------------------

::: tools/profiler/core/platform.cpp
@@ +2394,1 @@
>    if (samplerThread) {

Using samplerThread is much better than the separate wasActive variable that I was using.

---

## Comment 15 by n.nethercote@gmail.com
*2017-03-14T02:47:51Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/3ec4e9dbdcb3f2a47e0618b6c97a3f753f92f1c9
Bug 1346356 (part 1) - Fix SamplerThread leak in profiler_start(). r=mstange.

https://hg.mozilla.org/integration/mozilla-inbound/rev/8b0bfd19d13b861440f99b973249ac70f53cd457
Bug 1346356 (part 2) - Merge SamplerThread::Join() into ~SamplerThread(). r=mstange.

https://hg.mozilla.org/integration/mozilla-inbound/rev/cbfe870385c09f0a63c46b586eeadb113cbde08a
Bug 1346356 (part 3) - Do most NotifyObserver() calls when gPSMutex is unlocked. r=mstange.

https://hg.mozilla.org/integration/mozilla-inbound/rev/e4725643ead636a7cb9b8f2103f68a31fe278dbe
Bug 1346356 (part 4) - Clean up notification in the profiler. r=mstange.

---

## Comment 16 by n.nethercote@gmail.com
*2017-03-14T02:49:37Z*

mstange, how did you encounter this? Just running the browser manually?

---

## Comment 17 by cbook@mozilla.com
*2017-03-14T13:26:00Z*

https://hg.mozilla.org/mozilla-central/rev/3ec4e9dbdcb3
https://hg.mozilla.org/mozilla-central/rev/8b0bfd19d13b
https://hg.mozilla.org/mozilla-central/rev/cbfe870385c0
https://hg.mozilla.org/mozilla-central/rev/e4725643ead6

---

## Comment 18 by mstange.moz@gmail.com
*2017-03-14T17:06:40Z*

(In reply to Nicholas Nethercote [:njn] from comment #16)
> mstange, how did you encounter this? Just running the browser manually?

Yes, and starting and stopping the profiler. I didn't do anything special.

---

## Comment 19 by thinker.li@gmail.com
*2017-03-27T14:55:12Z*

*** Bug 1347059 has been marked as a duplicate of this bug. ***

---
