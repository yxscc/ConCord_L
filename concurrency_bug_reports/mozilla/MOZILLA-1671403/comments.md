# Comments for MOZILLA-1671403

## Comment 0 by florian@mozilla.com
*2020-10-15T14:00:53Z*

Created attachment 9181781
bt all from lldb

I profiled a speedtest from https://www.speedtest.net/ (https://share.firefox.dev/340I2FN) and the memory track had an interesting shape so I was curious to see the allocations and tried to profile again using the nativeallocation feature of the profiler. The speedtest never finished as the content process froze; I attached lldb to the content process. I'm attaching the output of `bt all` here.

---

## Comment 1 by florian@mozilla.com
*2020-10-15T14:07:27Z*

Created attachment 9181782
patch I had locally

Seeing the stack in `thread #40, name = 'StreamT~ns #713'` it seems the `profiler_get_backtrace` call in a marker I had added locally might play a role. I'm attaching the patch to add that marker, for context.

---

## Comment 2 by florian@mozilla.com
*2020-10-15T14:24:15Z*

Created attachment 9181785
bt all from lldb 2

I removed the `profiler_get_backtrace()` from my marker, and ran into another deadlock. Attaching the stack that doesn't involve my locally added marker.

---

## Comment 3 by mozbugz@squelart.com
*2020-10-15T21:31:22Z*

Still happening 😢 Thank you for the bt's, very useful.

At a quick glance, I see a few profiler-related mutexes are locked, including quite a few due to native allocations happening during other mutexed operations in the profiler buffer and the IPC handler, during which I would not expect the main profiler mutex to be taken.

I think I'll need to find a way to prevent native allocation from interrupting those inner profiler operations -- Which is desirable anyway, as the user is probably not interested in whatever the profiler itself does with memory.

---

## Comment 4 by gtatum@mozilla.com
*2020-10-16T15:04:09Z*

Both of these cases look re-entrant.
```
    frame #12: 0x0000000112f1517d XUL`mozilla::profiler::AllocCallback(aPtr=0x00000001258d2ee0, aReqSize=<unavailable>) at memory_hooks.cpp:391:7 [opt]
    frame #13: 0x0000000112f14c67 XUL`replace_malloc(aSize=<unavailable>) at memory_hooks.cpp:452:3 [opt]
    frame #14: 0x0000000109c9ff8e libmozglue.dylib`::moz_xmalloc(size=40) at mozalloc.cpp:52:15 [opt]
    frame #15: 0x000000010f29162c XUL`nsTArrayInfallibleAllocator::ResultTypeProxy nsTArray_base<nsTArrayInfallibleAllocator, nsTArray_RelocateUsingMemutils>::EnsureCapacity<nsTArrayInfallibleAllocator>(unsigned long, unsigned long) [inlined] nsTArrayInfallibleAllocator::Malloc(aSize=<unavailable>) at nsTArray.h:256:12 [opt]
    frame #16: 0x000000010f291624 XUL`nsTArrayInfallibleAllocator::ResultTypeProxy nsTArray_base<nsTArrayInfallibleAllocator, nsTArray_RelocateUsingMemutils>::EnsureCapacity<nsTArrayInfallibleAllocator>(this=0x0000700007af7ba8, aCapacity=2, aElemSize=16) at nsTArray-inl.h:162 [opt]
    frame #17: 0x0000000112f42e55 XUL`mozilla::ProfilerChild::ResolveChunkUpdate(std::__1::function<void (mozilla::ProfileBufferChunkManagerUpdate const&)>&) [inlined] nsTArrayInfallibleAllocator::ResultType nsTArray_Impl<mozilla::ProfileBufferChunkMetadata, nsTArrayInfallibleAllocator>::SetCapacity<nsTArrayInfallibleAllocator>(this=0x0000700007af7ba8, aCapacity=<unavailable>) at nsTArray.h:2175:47 [opt]
    frame #18: 0x0000000112f42e48 XUL`mozilla::ProfilerChild::ResolveChunkUpdate(this=<unavailable>, aResolve=<unavailable>)>&) at ProfilerChild.cpp:54 [opt]

```

```
    frame #13: 0x0000000112f14c67 XUL`replace_malloc(aSize=<unavailable>) at memory_hooks.cpp:452:3 [opt]
    frame #14: 0x0000000109c9ff8e libmozglue.dylib`::moz_xmalloc(size=69632) at mozalloc.cpp:52:15 [opt]
    frame #15: 0x0000000112f401ca XUL`profiler_capture_backtrace() [inlined] operator new[](size=69632) at cxxalloc.h:42:10 [opt]
    frame #16: 0x0000000112f401c2 XUL`profiler_capture_backtrace() [inlined] mozilla::detail::UniqueSelector<mozilla::ProfileBufferChunk::Create(unsigned int)::ChunkStruct []>::UnknownBound mozilla::MakeUnique<mozilla::ProfileBufferChunk::Create(aN=<unavailable>)::ChunkStruct []>(unsigned long) at UniquePtr.h:613 [opt]
    frame #17: 0x0000000112f401be XUL`profiler_capture_backtrace() [inlined] mozilla::ProfileBufferChunk::Create(aMinBufferBytes=65536) at ProfileBufferChunk.h:111 [opt]
    frame #18: 0x0000000112f401ad XUL`profiler_capture_backtrace() [inlined] mozilla::ProfileBufferChunkManagerSingle::ProfileBufferChunkManagerSingle(this=0x0000000127f3a380, aChunkMinBufferBytes=65536) at ProfileBufferChunkManagerSingle.h:42 [opt]
    frame #19: 0x0000000112f401a3 XUL`profiler_capture_backtrace() [inlined] mozilla::ProfileBufferChunkManagerSingle::ProfileBufferChunkManagerSingle(this=0x0000000127f3a380, aChunkMinBufferBytes=65536) at ProfileBufferChunkManagerSingle.h:43 [opt]
    frame #20: 0x0000000112f401a3 XUL`profiler_capture_backtrace() [inlined] mozilla::detail::UniqueSelector<mozilla::ProfileBufferChunkManagerSingle>::SingleObject mozilla::MakeUnique<mozilla::ProfileBufferChunkManagerSingle, unsigned int const&>(unsigned int const&) at UniquePtr.h:606 [opt]
    frame #21: 0x0000000112f40196 XUL`profiler_capture_backtrace() at platform.cpp:5369 [opt]
    frame #22: 0x0000000112f40439 XUL`profiler_get_backtrace() at platform.cpp:5379:44 [opt]
    frame #23: 0x000000010f363f5a XUL`nsThreadPool::ShutdownThread(this=<unavailable>, aThread=<unavailable>) at nsThreadPool.cpp:180:25 [opt]
    frame #24: 0x000000010f3647d3 XUL`nsThreadPool::Run(this=<unavailable>) at nsThreadPool.cpp:329:5 [opt]
```

---

## Comment 5 by mozbugz@squelart.com
*2020-10-27T09:28:11Z*

NI: myself, I need to work on this!

---

## Comment 6 by mozbugz@squelart.com
*2020-11-11T07:49:36Z*

On it now. Brain dump:

I see the deadlock, it's the same in both bt attachments:
* ProfilerChild thread:
  - ProcessPendingUpdate() locks ProfilerChild::sPendingChunkManagerUpdate
  - Something does an allocation -> profiler_add_native_allocation_marker -> ... -> profiler_capture_backtrace_into wants to lock gPSMutex.
* SamplerThread:
  - Run() locks gPSMutex.
  - FulfillChunkRequests -> update callback lambda (in ProfilerChild::SetupChunkManager) wants to lock ProfilerChild::sPendingChunkManagerUpdate

I think the safest solution here would be to run FulfillChunkRequests outside of the gPSMutex-lockeded scope.
The difficulty is that the FulfillChunkRequests' callback object is embedded inside CorePS, and if we don't lock gPSMutex, CorePS and that callback object could be destroyed *while* the callback is being called!

The deadlock in bug 1675406 is different (between ProfileChunkedBuffer::mMutex and ProfileBufferGlobalController::mParentChunkManagerAndPendingUpdate, because of IPC markers), but somewhat related in that the 3 mutexes (gPSMutex, ProfileChunkedBuffer::mMutex, and one of the Profiler-Parent/Child mutex) can become entangled, usually through callbacks.
We need to enforce a strict order in which they should be locked.

---

## Comment 7 by mozbugz@squelart.com
*2020-11-13T08:07:08Z*

Created attachment 9187591
Bug 1671403 - DataMutexBase::Mutex() gives const& access to the mutex - r?sg!,canaltinova


This permits calling const member functions of the underlying mutex, such as `Mutex::AssertCurrentThreadOwns()`.

---

## Comment 8 by mozbugz@squelart.com
*2020-11-13T08:07:22Z*

Created attachment 9187592
Bug 1671403 - Also prevent re-entrant operations when the ProfilerChild mutex is locked on the current thread - r?canaltinova


Expand `profiler_is_locked_on_current_thread()` to also return true if the ProfilerChild mutex is locked on the current thread.
This will prevent some profiler-re-entrant operations (like native allocation markers) from running.

In particular, this removes the potential deadlock found in bug 1671403:
- SamplerThread: In the sampling loop, lock the main profiler mutex, run a ProfilerChild update, which attempts to lock the ProfilerChild mutex.
- ProfilerChild thread: While processing an IPC message with an update, lock the ProfilerChild mutex, then resolve the update, which records a native allocation with a backtrace that attempts to lock the main profiler mutex.
With this patch, the native allocation won't record a marker while the ProfilerChild mutex is locked.

Depends on D96968

---

## Comment 9 by mozbugz@squelart.com
*2020-11-13T08:08:00Z*

Created attachment 9187593
Bug 1671403 - Also prevent re-entrant operations when a mutex is locked in the ProfilerParent - r?canaltinova


Expand `profiler_is_locked_on_current_thread()` to also return true if the ProfileBufferGlobalController mutex is locked on the current thread.
This will prevent some profiler-re-entrant operations (like native allocation markers) from running.

In particular, this removes potential deadlocks similar to the one found in bug 1671403:
- SamplerThread: In the sampling loop, lock the main profiler mutex, run a local update, which attempts to lock the ProfileBufferGlobalController mutex.
- ProfilerChild thread: While processing an IPC message with an update, lock the ProfileBufferGlobalController mutex, then resolve the update, which records a native allocation with a backtrace that attempts to lock the main profiler mutex.
With this patch, the native allocation won't record a marker while the ProfileBufferGlobalController mutex is locked.

Depends on D96969

---

## Comment 10 by pulsebot@bmo.tld
*2020-11-19T11:58:36Z*

Pushed by gsquelart@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8f01528b6653
DataMutexBase::Mutex() gives const& access to the mutex - r=sg
https://hg.mozilla.org/integration/autoland/rev/20df6676f5b2
Also prevent re-entrant operations when the ProfilerChild mutex is locked on the current thread - r=canaltinova
https://hg.mozilla.org/integration/autoland/rev/722bdd2d9bd4
Also prevent re-entrant operations when a mutex is locked in the ProfilerParent - r=canaltinova

---

## Comment 11 by aryx.bugmail@gmx-topmail.de
*2020-11-19T21:47:59Z*

https://hg.mozilla.org/mozilla-central/rev/8f01528b6653
https://hg.mozilla.org/mozilla-central/rev/20df6676f5b2
https://hg.mozilla.org/mozilla-central/rev/722bdd2d9bd4

---
