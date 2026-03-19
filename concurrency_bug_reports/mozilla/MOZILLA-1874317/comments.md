# Comments for MOZILLA-1874317

## Comment 0 by rob@robwu.nl
*2024-01-11T23:26:15Z*

Created attachment 9372370
TSAN stack trace with relevant stacks highlighted, from log at https://bugzilla.mozilla.org/show_bug.cgi?id=1861445#c6

TSAN has detected a data race in existing code, triggered through a new unit test in bug 1861445. I attached the relevant parts of the TSAN log from the log linked from https://bugzilla.mozilla.org/show_bug.cgi?id=1861445#c6.

The root cause of this is that [`RevocableStore`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/ipc/chromium/src/base/revocable_store.h#13-14,75-76) (and anything inheriting from it) is not thread-safe. I'll demonstrate this by an analysis of the specific data race identified in the TSAN log.

Relevant context:
- `mMainThreadTaskFactory` is guarded by `mMonitor` ([source: ProcessHangMonitor.cpp](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/dom/ipc/ProcessHangMonitor.cpp#326,333-334))

The data race is as follows:
- [`HangMonitorParent::RecvHangEvidence`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/dom/ipc/ProcessHangMonitor.cpp#966,989-992): on thread "ProcessHangMon", takes mutex `mMonitor` and calls `NS_DispatchToMainThread(mMainThreadTaskFactory.NewRunnableMethod`:
  1. `mMainThreadTaskFactory.NewRunnableMethod` constructs a `TaskWrapper` that references itself (i.e. `mMainThreadTaskFactory`) in a member `revocable_` ([source: `TaskFactory` in `ipc/glue/TaskFactory.h`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/ipc/glue/TaskFactory.h#27,33-34,57,63-64))
  2. Data modified: `++mMainThreadTaskFactory.count_` (inherit from `RevocableStore`) as part of `revocable_` construction ([source: `RevocableStore::Revocable::Revocable` and `RevocableStore::Add` in `revocable_store.cc`](https://searchfox.org/mozilla-central/rev/b1a029fadaaabb333d8139f9ec3924a20c0c941f/ipc/chromium/src/base/revocable_store.cc#11,15,35-38))

- On the main thread: A previously queued task (by [`HangMonitorParent::RecvHangEvidence` or `HangMonitorParent::RecvClearHang`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/dom/ipc/ProcessHangMonitor.cpp#989-992,1007-1010)) is processed. After running the task on the main thread, the `TaskWrapper` is destroyed ([`mozilla::RunnableTask::Run`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/xpcom/threads/TaskController.cpp#568-569)):
  1. Destruction of `TaskWrapper` includes invoking the destructor of its member `revocable_`.
  2. Data modified: `--mMainThreadTaskFactory.count_` by the `Revocable` destructor ([source: `Revocable::~Revocable`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/ipc/chromium/src/base/revocable_store.cc#18-23))

The data race happens because the `TaskWrapper` destruction on the main thread is not guarded by a mutex.

`count_` is used by [`RevocableStore::empty()`](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/ipc/chromium/src/base/revocable_store.h#63)). A fix could be to use two separate counters for adding/destructing, and making sure that the `mMonitor` mutex is taken before using the `empty()` method. This only works if the tasks are dispatched to the same thread; if they are run on different threads, multiple threads could be trying to decrement the counter simultaneously - another data race. An alternative is to remove all `Revocable.count_` logic (this is an option if there are no callers of the `empty()` method).

The above analysis shows that `RevocableStore` is not thread-safe, and that it is broader than HangMonitor. Anything that creates and dispatches tasks from these factories on different threads is prone to this race condition. This characteristic is also described by a different subclass of `RevocableStore` ([ipc/chromium/src/base/task.h](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/ipc/chromium/src/base/task.h#88-92)):

```
//     // The factories are not thread safe, so always invoke on
//     // |MessageLoop::current()|.
```

As an example of other code prone to this race condition, see [gfx/ipc/GPUProcessHost.cpp#96-104](https://searchfox.org/mozilla-central/rev/961a9e56a0b5fa96ceef22c61c5e75fb6ba53395/gfx/ipc/GPUProcessHost.cpp#96-104). Clearly, it attempts to take precautions (as seen by taking the monitor/mutex), but then it is dispatched to a different thread (the main thread), which is unsafe.

Note: I marked two bugs as regressions:
- bug 903386 introduced ScopedMethodFactory (since renamed to `TaskFactory` as seen here), which already had this design flaw.
- bug 1343639 introduced TaskFactory to HangMonitor, which triggered a concrete data race that I have investigated.

---

## Comment 1 by jld@mozilla.com
*2024-01-13T03:26:47Z*

Removing `empty()` and related code seems to work ([Try run][]) so I'll see if I can land that.

[Try run]: https://treeherder.mozilla.org/jobs?repo=try&revision=411977ca26873a6fb75223754700d3bea5ad8bfc

---

## Comment 2 by jld@mozilla.com
*2024-01-13T03:34:08Z*

Created attachment 9372673
Bug 1874317 - Prune dead code from RevocableStore.

We aren't using the `empty()` method, which means we can remove `count_`
and replace the pointer back to the `RevocableStore` with a boolean.

---

## Comment 3 by jld@mozilla.com
*2024-01-20T01:54:29Z*

Created attachment 9375561
Bug 1874317 - Remove unused `Scoped{RunnableMethod,Task}Factory` classes.

---

## Comment 4 by pulsebot@bmo.tld
*2024-01-30T02:39:01Z*

Pushed by jedavis@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8dc6ba4f31e0
Prune dead code from RevocableStore. r=nika
https://hg.mozilla.org/integration/autoland/rev/ab57d25172ca
Remove unused `Scoped{RunnableMethod,Task}Factory` classes. r=nika

---

## Comment 5 by ctuns@mozilla.com
*2024-01-30T21:50:46Z*

https://hg.mozilla.org/mozilla-central/rev/8dc6ba4f31e0
https://hg.mozilla.org/mozilla-central/rev/ab57d25172ca

---
