# Comments for MOZILLA-1642726

## Comment 0 by mstange.moz@gmail.com
*2020-06-02T18:39:24Z*

Created attachment 9153520
profiler-allocations-chunk-deadlock.txt

I'm getting deadlocks when profiling allocations on macOS.

Stacks are attached, but here's the lock ordering that causes the deadlock:

1. Main thread grabs `CFRunLoop` lock (internally to the macOS event loop).
2. SamplerThread [grabs profiler lock in `ProfileBufferChunkManagerWithLocalLimit::GetChunk`](https://searchfox.org/mozilla-central/rev/559b25eb41c1cbffcb90a34e008b8288312fcd25/mozglue/baseprofiler/public/ProfileBufferChunkManagerWithLocalLimit.h#58)
3. Main thread grabs the profiler lock when grabbing a call stack for an allocation marker, for an allocation inside the macOS event loop, while the `CFRunLoop` lock is held.
4. SamplerThread [tries to dispatch something to the main thread in the chunk update callback](https://searchfox.org/mozilla-central/rev/559b25eb41c1cbffcb90a34e008b8288312fcd25/tools/profiler/gecko/ProfilerParent.cpp#164); `NS_DispatchToMainThread` calls `nsAppShell::ScheduleNativeEventCallback()` which calls `CFRunLoopWakeUp` which tries to grab the `CFRunLoop` lock.

I think we should call the update callback outside of the profiler lock, if possible.

---

## Comment 1 by mozbugz@squelart.com
*2020-06-03T01:48:46Z*

Thank you Markus for the detailed report.

Oh wow, this will be ... interesting! 😱
I think I initially attempted to invoke the update callback outside of the lock, but it was not trivial enough (due to the access to the list of lock-protected chunks).

But it seems necessary.
So I believe I'll need to create the `ProfileBufferControlledChunkManager::Update` object under lock, and then invoke the update callback with that after releasing the lock.
And there are other invocations, e.g., in [ReleaseChunks()](https://searchfox.org/mozilla-central/source/mozglue/baseprofiler/public/ProfileBufferChunkManagerWithLocalLimit.h#139).

---

## Comment 2 by mozbugz@squelart.com
*2020-06-03T05:57:38Z*

Oh, I remember the *real* roadblock now:
The [`mUpdateCallback`](https://searchfox.org/mozilla-central/rev/559b25eb41c1cbffcb90a34e008b8288312fcd25/mozglue/baseprofiler/public/ProfileBufferChunkManagerWithLocalLimit.h#357) member (that stores the callback) needs synchronization, so how am I going to invoke it outside the buffer lock? I may need yet another mutex just for it...

---

## Comment 3 by mozbugz@squelart.com
*2020-06-03T08:33:20Z*

Oh noes, I should have examined the attached log before!
The problem is actually deeper than the `GetChunk` code linked in comment 0, which uses its own mutex, not the main profiler mutex. (Comment 0 correctly mentions the "profiler lock", but I focused on the code.)

Extract:

com.apple.main-thread
>     XRE_main(int, char**, mozilla::BootstrapConfig const&)  (in XUL)
>                 -[GeckoNSApplication nextEventMatchingMask:untilDate:inMode:dequeue:]  (in XUL)
>                   -[NSApplication(NSEvent) _nextEventMatchingEventMask:untilDate:inMode:dequeue:]  (in AppKit)
>        *** 1 or 2. CFRunLoop locked ***
>                             CFRunLoopRunSpecific  (in CoreFoundation)
>                               malloc_zone_malloc  (in libsystem_malloc.dylib)
>                                   mozilla::profiler::AllocCallback(void*, unsigned long)  (in XUL)
>                                     profiler_add_native_allocation_marker(int, long long, unsigned long)  (in XUL)
>                                       profiler_get_backtrace()  (in XUL)
>        *** 3 or 4. Trying to lock gPSMutex ***
>                                         mozilla::detail::MutexImpl::lock()  (in libmozglue.dylib)
>                                               __psynch_mutexwait  (in libsystem_kernel.dylib)

SamplerThread
>       SamplerThread::Run()  (in XUL)
>        *** 1 or 2. gPSMutex locked ***
>         mozilla::ProfileBufferChunkManagerWithLocalLimit::FulfillChunkRequests()  (in XUL)
>           mozilla::ProfileBufferChunkManagerWithLocalLimit::GetChunk(BaseProfilerAutoLock const&)  (in XUL)
>             ProfileBufferGlobalController update callback  (in XUL)
>               NS_DispatchToMainThread(already_AddRefed<nsIRunnable>&&, unsigned int)  (in XUL)
>                   nsAppShell::ScheduleNativeEventCallback()  (in XUL)
>                     CFRunLoopWakeUp  (in CoreFoundation)
>        *** 3 or 4. Trying to lock CFRunLoop ***
>                           __psynch_mutexwait  (in libsystem_kernel.dylib)

To avoid this, as Markus hinted, we would need to invoke the callback outside of the gPSMutex locked scope in the sampler thread.
Unfortunately the callback object is stored inside ActivePS, which should only be accessed when gPSMutex is locked! (Otherwise it could be destroyed while we're invoking that callback.)

From the other side, the problem is that we're interrupting system code when it's probably not expecting user code to run.

I'll need to think about it more... Ideas welcome!

---

## Comment 4 by mozbugz@squelart.com
*2020-06-04T08:57:22Z*

I'm now thinking that any operation the profiler does that can interrupt the program at any point is dangerous!
This bug shows the problem with interrupting the system when it does a malloc when it's not expecting user code to run.

But I can imagine it could also happen with the I/O interposer (e.g., if the macOS did some I/O while it's holding some other lock).

And there's the stack sampler, but its "critical" section (when the target thread is suspended) has already been carefully designed not to do anything other than read some data from memory and store it in a pre-allocated buffer.

So at the moment I can think of two potential solutions:
1. As already hinted, somehow we shouldn't end up dispatching a task while holding any profiler lock.
So we'd need a way to save this data somewhere (without using blocking synchronization) and later find it and deal with it. It feels quite complex to me at the moment, I'll need to think more about the technical details.

2. A possible easier fix for this situation is on the other side: Knowing that the memory hook could happen in unfriendly code, the profiler should attempt a try-lock early and bail out if the profiler lock cannot be immediately taken. We'd lose some data, but the native allocations feature already does statistical sampling, so it's not critical.

cc: Greg (who wrote this feature) -- Ideas? 😅

---

## Comment 5 by mozbugz@squelart.com
*2020-06-09T01:18:50Z*

(In reply to Gerald Squelart [:gerald] (he/him) from comment #4)
> 2. A possible easier fix for this situation is on the other side: Knowing that the memory hook could happen in unfriendly code, the profiler should attempt a try-lock early and bail out if the profiler lock cannot be immediately taken. We'd lose some data, but the native allocations feature already does statistical sampling, so it's not critical.
> 
> cc: Greg (who wrote this feature) -- Ideas? 😅

Greg confirmed to me that losing some allocation markers this way would be acceptable.

I'm still trying to think how this problem could be fixed the other way (delaying the dispatch).
But in the meantime I'll start working on the try-lock solution.

---

## Comment 6 by mozbugz@squelart.com
*2020-06-12T04:41:54Z*

Created attachment 9156161
Bug 1642726 - PSAutoTryLock - r?gregtatum


PSAutoTryLock attempts to lock the mutex, but gives up immediately if it's already locked.
This may be used in profiler functions that may be called from unknown code, to avoid deadlocks involving the profiler mutex and another mutex that could be used by the profiler itself.

---

## Comment 7 by mozbugz@squelart.com
*2020-06-12T04:42:17Z*

Created attachment 9156162
Bug 1642726 - locked_profiler_get_backtrace - r?gregtatum


`locked_profiler_get_backtrace` can be used internally from places that already hold the profiler lock.

Depends on D79410

---

## Comment 8 by mozbugz@squelart.com
*2020-06-12T04:42:41Z*

Created attachment 9156163
Bug 1642726 - maybelocked_profiler_add_marker_for_thread - r?gregtatum



Depends on D79411

---

## Comment 9 by mozbugz@squelart.com
*2020-06-12T04:43:04Z*

Created attachment 9156164
Bug 1642726 - Abort profiler_add_native_allocation_marker if profiler mutex is already locked - r?gregtatum



Depends on D79412

---

## Comment 10 by mozbugz@squelart.com
*2020-06-19T07:34:56Z*

*** Bug 1646927 has been marked as a duplicate of this bug. ***

---

## Comment 11 by hskupin@gmail.com
*2020-06-22T07:18:30Z*

I have seen the same deadlock (reported over on bug 1646927) and I tested the attached patches. With these it works all fine for me.

---

## Comment 12 by pulsebot@bmo.tld
*2020-06-23T00:16:48Z*

Pushed by gsquelart@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/3727ee911432
PSAutoTryLock - r=gregtatum
https://hg.mozilla.org/integration/autoland/rev/b1978bd39ffc
locked_profiler_get_backtrace - r=gregtatum
https://hg.mozilla.org/integration/autoland/rev/4c184cad2b41
maybelocked_profiler_add_marker_for_thread - r=gregtatum
https://hg.mozilla.org/integration/autoland/rev/4d82928df3f7
Abort profiler_add_native_allocation_marker if profiler mutex is already locked - r=gregtatum

---

## Comment 13 by abutkovits@mozilla.com
*2020-06-23T16:21:19Z*

https://hg.mozilla.org/mozilla-central/rev/3727ee911432
https://hg.mozilla.org/mozilla-central/rev/b1978bd39ffc
https://hg.mozilla.org/mozilla-central/rev/4c184cad2b41
https://hg.mozilla.org/mozilla-central/rev/4d82928df3f7

---
