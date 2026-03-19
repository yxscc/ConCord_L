# Comments for MOZILLA-1675406

## Comment 0 by mstange.moz@gmail.com
*2020-11-05T00:08:39Z*

Created attachment 9185862
activity monitor sample

My browser started hanging during profiling. I got the callstacks using Activity Monitor. The main thread is waiting on a lock but I didn't look further than that.
This profile shows the settings I was profiling with: https://share.firefox.dev/3eqJLI9

---

## Comment 1 by mozbugz@squelart.com
*2020-11-05T00:22:13Z*

Thank you for the report and trace.
Yes, at a glance it's probably a deadlock when the `ProfilerParent` sends an IPC, and we then try to store a marker, which may itself trigger an IPC!
This is similar in spirit with memory allocation deadlocks (bug 1671403), it'd be nice if there was a generic way to avoid these re-entrancy issues.
I'll need more time to confirm and then fix...

---

## Comment 2 by mozbugz@squelart.com
*2020-11-11T08:08:16Z*

On it now. Brain dump:

Here's the deadlock scenario:
* SamplerThread
  - Run() locks gPSMutex (not important here).
  - It writes to the buffer with ProfileChunkedBuffer::PutObject() -> Reserve, which locks ProfileChunkedBuffer::mMutex.
  - During the reserve, an older chunk gets released -> ReleaseChunks -> ProfileBufferGlobalController's constructor lambda wants to lock mParentChunkManagerAndPendingUpdate.
* Main thread
  - Receives and IPC with a ProfileBufferControlledChunkManager::Update -> ProfileBufferGlobalController::HandleChunkManagerUpdate, which locks mParentChunkManagerAndPendingUpdate.
  - ProfileBufferGlobalController decides to destroy some chunks in a child process -> SendDestroyReleasedChunksAtOrBefore -> IPC world -> profiler_add_marker -> ProfileChunkedBuffer::PutObject wants to lock ProfileChunkedBuffer::mMutex.

A solution here would be to SendDestroyReleasedChunksAtOrBefore outside of the mParentChunkManagerAndPendingUpdate-locked scope.
This could create a race between different outgoing messages, but I *think* it's ok if messages gets jumbled (to be verified).
Alternatively, ProfileChunkedBuffer should produce updates outside of its mMutex-locked scopes; once again I *think* it would be ok if their processing order was not preserved.

Similar to what I wrote in bug 1671403 comment 6:
The deadlock in bug 1671403 is different, but somewhat related in that the 3 mutexes (gPSMutex, ProfileChunkedBuffer::mMutex, and one of the Profiler-Parent/Child mutexes) can become entangled, usually through callbacks.
We need to enforce a strict order in which they should be locked.

---

## Comment 3 by mozbugz@squelart.com
*2020-11-13T08:08:39Z*

Created attachment 9187594
Bug 1675406 - Don't record IPC markers if one of the profiler mutexes is locked on the current thread - r?canaltinova


Check `profiler_is_locked_on_current_thread()` before recording an IPC marker.

This removes the deadlock found in bug 1675406:
- SamplerThread: During sampling, some data is recorded into the profile buffer, which locks ProfileChunkedBuffer::mMutex, this triggers some chunk updates that are sent to ProfileBufferGlobalController, which attempts to lock its mutex.
- Main thread: An IPC with an update arrives, ProfileBufferGlobalController locks its mutex, then it sends an IPC out, this records a marker into ProfileChunkedBuffer, which attempts to lock its mMutex.
With this patch and bug 1671403, that last IPC will not record a marker anymore.

Depends on D96970

---

## Comment 4 by pulsebot@bmo.tld
*2020-11-19T11:58:38Z*

Pushed by gsquelart@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fd9ed9581584
Don't record IPC markers if one of the profiler mutexes is locked on the current thread - r=canaltinova

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2020-11-19T21:48:08Z*

https://hg.mozilla.org/mozilla-central/rev/fd9ed9581584

---
