# Comments for MOZILLA-1932468

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2024-11-20T19:13:06Z*

**Filed by:** smolnar [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=483513719&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/FE1kKEh-Q--4cXF41_AGAw/runs/0/artifacts/public/logs/live_backing.log

---
```
TEST-START | /eventsource/format-field-retry-empty.any.worker.html
[...]
WARNING: ThreadSanitizer: data race (pid=16110)
  Write of size 8 at 0x725400072a08 by thread T23:
    #0 assign_assuming_AddRef /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:66:13 (libxul.so+0x54240b9) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #1 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:180:5 (libxul.so+0x54240b9)
    #2 ReleaseWorkerRef /builds/worker/checkouts/gecko/dom/base/EventSource.cpp:1823:14 (libxul.so+0x54240b9)
    #3 mozilla::dom::EventSourceImpl::CloseInternal() /builds/worker/checkouts/gecko/dom/base/EventSource.cpp:461:5 (libxul.so+0x54240b9)
    #4 Close /builds/worker/checkouts/gecko/dom/base/EventSource.cpp:427:3 (libxul.so+0x542b3c9) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #5 mozilla::dom::EventSource::Close() /builds/worker/checkouts/gecko/dom/base/EventSource.cpp:2031:14 (libxul.so+0x542b3c9)
    #6 mozilla::dom::EventSource_Binding::close(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/./EventSourceBinding.cpp:480:24 (libxul.so+0x62fadc7) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
[...]
  Previous read of size 8 at 0x725400072a08 by thread T4 (mutexes: write M0, write M1):
    #0 get /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:314:27 (libxul.so+0x54259ae) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #1 operator-> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:344:12 (libxul.so+0x54259ae)
    #2 mozilla::dom::EventSourceImpl::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/dom/base/EventSource.cpp:1853:13 (libxul.so+0x54259ae)
    #3 non-virtual thunk to mozilla::dom::EventSourceImpl::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/dom/base/EventSource.cpp (libxul.so+0x542a632) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #4 mozilla::net::ChannelEventQueue::ResumeInternal() /builds/worker/checkouts/gecko/netwerk/ipc/ChannelEventQueue.cpp:163:15 (libxul.so+0x3ea478c) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #5 mozilla::net::ChannelEventQueue::RunOrEnqueue(mozilla::net::ChannelEvent*, bool) /builds/worker/workspace/obj-build/dist/include/mozilla/net/ChannelEventQueue.h:259:7 (libxul.so+0x3be3ea4) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #6 mozilla::net::HttpChannelChild::ProcessOnStopRequest(nsresult const&, mozilla::net::ResourceTimingStructArgs const&, mozilla::net::nsHttpHeaderArray const&, nsTArray<mozilla::net::ConsoleReportCollected>&&, bool, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/HttpChannelChild.cpp:902:14 (libxul.so+0x3c8bdba) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
    #7 mozilla::net::HttpBackgroundChannelChild::RecvOnStopRequest(nsresult const&, mozilla::net::ResourceTimingStructArgs const&, mozilla::TimeStamp const&, mozilla::net::nsHttpHeaderArray const&, nsTArray<mozilla::net::ConsoleReportCollected>&&, bool const&, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/netwerk/protocol/http/HttpBackgroundChannelChild.cpp:316:22 (libxul.so+0x3c8b4cb) (BuildId: d473dbd027357affc488b757b646eb49c0500d66)
```

---

## Comment 1 by continuation@gmail.com
*2024-11-20T20:00:20Z*

Created attachment 9438923
Full TSan report

---

## Comment 2 by continuation@gmail.com
*2024-11-20T20:03:02Z*

This looks like event support for workers and involves ReleaseWorkerRef so I'll move it to DOM: workers.

---

## Comment 3 by echuang@mozilla.com
*2025-02-25T11:32:02Z*

Created attachment 9468275
Bug 1932468 - Making EventSourceImpl::mWorkerRef accessing be thread-safe. r=#dom-worker-reviewers


EventSourceImpl::mWorkerRef is not accessed on the Worker thread only.
When EventSourceImpl::Dispatch is called, it could be on any thread, so the race could happen if Worker is shuttdown at the same time.
This patch uses DataMutex to protect EventSourceImpl::mWorkerRef.

---

## Comment 4 by pulsebot@bmo.tld
*2025-02-26T08:04:54Z*

Pushed by echuang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/784c94a2e7b9
Making EventSourceImpl::mWorkerRef accessing be thread-safe. r=dom-worker-reviewers,asuth

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2025-02-27T09:18:13Z*

https://hg.mozilla.org/mozilla-central/rev/784c94a2e7b9

---

## Comment 6 by echuang@mozilla.com
*2025-03-11T15:19:07Z*

Comment on attachment 9468275
Bug 1932468 - Making EventSourceImpl::mWorkerRef accessing be thread-safe. r=#dom-worker-reviewers

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: User could meet UAF when navigaiting page and postMessage to a worker in the original page with event.source.
* **User impact if declined**: Content process could crash.
* **Fix Landed on Version**: 137
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: This patch only protecting EventSourceImpl::mWorkerRef by DataMutex such that race could not happen while accessing it and releasing it.

---

## Comment 7 by pulsebot@bmo.tld
*2025-03-20T11:10:03Z*

https://hg.mozilla.org/releases/mozilla-esr128/rev/685f34da0f66

---
