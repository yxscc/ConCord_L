# Comments for MOZILLA-1825985

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-04-02T12:37:25Z*

**Filed by:** nbeleuzu [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=411118518&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/T71NiYbDSLu5NbFmfCqBJw/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2023-04-02T11:28:13.595Z] 11:28:13     INFO - PID 1020 |     #97 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134c29)
[task 2023-04-02T11:28:13.595Z] 11:28:13     INFO - PID 1020 |   Thread T18 'Cache2 I/O' (tid=2897, running) created by main thread at:
[task 2023-04-02T11:28:13.596Z] 11:28:13     INFO - PID 1020 |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox-bin+0xb3dbd) (BuildId: 87f9552a9177b321ea4e4304537721ddfe18f4f8)
[task 2023-04-02T11:28:13.596Z] 11:28:13     INFO - PID 1020 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4948f) (BuildId: 2773435a878369e966f07cf6e8eebfe8ee4842fb)
[task 2023-04-02T11:28:13.596Z] 11:28:13     INFO - PID 1020 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3e2a5) (BuildId: 2773435a878369e966f07cf6e8eebfe8ee4842fb)
[task 2023-04-02T11:28:13.597Z] 11:28:13     INFO - PID 1020 |     #3 mozilla::net::CacheIOThread::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:193:7 (libxul.so+0x488ad41) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.597Z] 11:28:13     INFO - PID 1020 |     #4 mozilla::net::CacheFileIOManager::InitInternal() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1175:19 (libxul.so+0x488ac72) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.598Z] 11:28:13     INFO - PID 1020 |     #5 mozilla::net::CacheFileIOManager::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1163:24 (libxul.so+0x488a86e) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.598Z] 11:28:13     INFO - PID 1020 |     #6 mozilla::net::CacheObserver::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheObserver.cpp:206:5 (libxul.so+0x48bfbc1) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.599Z] 11:28:13     INFO - PID 1020 |     #7 NotifyObservers /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0x40fa543) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.599Z] 11:28:13     INFO - PID 1020 |     #8 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:291:19 (libxul.so+0x40fa543)
[task 2023-04-02T11:28:13.599Z] 11:28:13     INFO - PID 1020 |     #9 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:753:13 (libxul.so+0xb9e15c0) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.600Z] 11:28:13     INFO - PID 1020 |     #10 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5388:18 (libxul.so+0xb9cf2fb) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.600Z] 11:28:13     INFO - PID 1020 |     #11 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5843:8 (libxul.so+0xb9d053b) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.601Z] 11:28:13     INFO - PID 1020 |     #12 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xb9d0bf1) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.601Z] 11:28:13     INFO - PID 1020 |     #13 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xb9dd752) (BuildId: f3c4baf2d7282f28b37e575ebcb4c167ec6cb14a)
[task 2023-04-02T11:28:13.601Z] 11:28:13     INFO - PID 1020 |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134c29) (BuildId: 87f9552a9177b321ea4e4304537721ddfe18f4f8)
[task 2023-04-02T11:28:13.602Z] 11:28:13     INFO - PID 1020 |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134c29)
[task 2023-04-02T11:28:13.602Z] 11:28:13     INFO - PID 1020 | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpHandler.cpp:2078:23 in mozilla::net::nsHttpHandler::Observe(nsISupports*, char const*, char16_t const*)
[task 2023-04-02T11:28:13.603Z] 11:28:13     INFO - PID 1020 | ==================
[task 2023-04-02T11:29:23.123Z] 11:29:23     INFO - PID 1020 | 1680434963122	mozrunner::runner	DEBUG	Killing process 2874
[task 2023-04-02T11:29:23.162Z] 11:29:23     INFO - PID 1020 | Exiting due to channel error.
[task 2023-04-02T11:29:23.163Z] 11:29:23     INFO - PID 1020 | Exiting due to channel error.
[task 2023-04-02T11:29:23.163Z] 11:29:23     INFO - PID 1020 | Exiting due to channel error.
[task 2023-04-02T11:29:23.165Z] 11:29:23     INFO - PID 1020 | Exiting due to channel error.
[task 2023-04-02T11:29:23.165Z] 11:29:23     INFO - PID 1020 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=75.9353) 1680434963160	geckodriver::browser	DEBUG	Browser process stopped: signal: 9 (SIGKILL)
[task 2023-04-02T11:29:23.171Z] 11:29:23     INFO - PID 1020 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: CompositorBridgeChild receives IPC close with reason=AbnormalShutdown (t=73.2398) 1680434963161	webdriver::server	DEBUG	<- 200 OK {"value":null}

```

---

## Comment 1 by continuation@gmail.com
*2023-04-03T14:31:12Z*

Created attachment 9326637
full TSan report

---

## Comment 2 by continuation@gmail.com
*2023-04-03T14:34:20Z*

Main thread is running an observer for AppShutdownNetTeardown. Race is on nsHttpHandler::mSessionStartTime, which looks like it is only used to make cache-related decisions. We could probably unhide this, as it doesn't look exploitable at all to me.

---

## Comment 3 by continuation@gmail.com
*2023-04-03T14:34:36Z*

Or we could just make it sec-low or something.

---

## Comment 4 by valentin.gosu@gmail.com
*2023-04-05T09:52:59Z*

Not really exploitable. The cache check just decides if a cache push need revalidation or not. We still should fix this, but I think it's sec-low.

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2023-04-13T13:37:53Z*

*** Bug 1827902 has been marked as a duplicate of this bug. ***

---

## Comment 6 by continuation@gmail.com
*2023-04-19T15:32:07Z*

*** Bug 1828928 has been marked as a duplicate of this bug. ***

---

## Comment 7 by aryx.bugmail@gmx-topmail.de
*2023-06-06T11:30:28Z*

*** Bug 1836950 has been marked as a duplicate of this bug. ***

---

## Comment 8 by valentin.gosu@gmail.com
*2023-06-13T14:44:18Z*

*** Bug 1835818 has been marked as a duplicate of this bug. ***

---

## Comment 9 by smayya@mozilla.com
*2023-07-10T08:59:53Z*

Created attachment 9343034
Bug 1825985 - make nsHttpHandler::mSessionStartTime atomic. r=#necko

---

## Comment 10 by pulsebot@bmo.tld
*2023-07-10T11:31:39Z*

Pushed by smayya@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/eab450cbb0c8
make nsHttpHandler::mSessionStartTime atomic. r=necko-reviewers,kershaw

---

## Comment 11 by aryx.bugmail@gmx-topmail.de
*2023-07-10T16:00:13Z*

https://hg.mozilla.org/mozilla-central/rev/eab450cbb0c8

---

## Comment 12 by ryanvm@gmail.com
*2023-07-10T18:27:12Z*

We're seeing this intermittently on other branches as well - please nominate this for Beta and ESR115 approval when you get a chance. The patch grafts cleanly to both.

---

## Comment 13 by smayya@mozilla.com
*2023-07-12T10:28:55Z*

Comment on attachment 9343034
Bug 1825985 - make nsHttpHandler::mSessionStartTime atomic. r=#necko

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: The issue is seen intermittently on this branch
* **User impact if declined**: Undefined behavior due to data-race
* **Fix Landed on Version**: firefox117
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Changes does not change any functional behavior and no user impact seen. We make a member variable atomic.

### Beta/Release Uplift Approval Request
* **User impact if declined**: Undefined behavior due to data-race
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Changes does not change any functional behavior and no user impact seen. We make a member variable atomic.
* **String changes made/needed**: 
* **Is Android affected?**: Yes

---

## Comment 14 by ryanvm@gmail.com
*2023-07-12T16:41:31Z*

Comment on attachment 9343034
Bug 1825985 - make nsHttpHandler::mSessionStartTime atomic. r=#necko

Approved for 116.0b5 and 115.1esr.

---

## Comment 15 by pulsebot@bmo.tld
*2023-07-12T18:58:40Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/43bc6b49c122

---

## Comment 16 by pulsebot@bmo.tld
*2023-07-12T19:08:35Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/7be183ecf2f3

---
