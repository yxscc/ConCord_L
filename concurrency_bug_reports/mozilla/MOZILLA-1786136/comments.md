# Comments for MOZILLA-1786136

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-08-20T13:00:57Z*

**Filed by:** mlaza [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=387945220&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/eJWS2yjLQmCYg3uTDC6E4A/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-08-20T11:10:48.238Z] 11:10:48     INFO - PID 17364 |     #47 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:892:20 (libxul.so+0x853c999) (BuildId: 7ff4bae6fbb5b8170c023901f93f39d263d191ee)
[task 2022-08-20T11:10:48.239Z] 11:10:48     INFO - PID 17364 |     #48 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x1e43b0d) (BuildId: 7ff4bae6fbb5b8170c023901f93f39d263d191ee)
[task 2022-08-20T11:10:48.240Z] 11:10:48     INFO - PID 17364 |     #49 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x1d6161c) (BuildId: 7ff4bae6fbb5b8170c023901f93f39d263d191ee)
[task 2022-08-20T11:10:48.240Z] 11:10:48     INFO - PID 17364 |     #50 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x1d6161c)
[task 2022-08-20T11:10:48.241Z] 11:10:48     INFO - PID 17364 |     #51 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x1d6161c)
[task 2022-08-20T11:10:48.242Z] 11:10:48     INFO - PID 17364 |     #52 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:751:34 (libxul.so+0x853c13c) (BuildId: 7ff4bae6fbb5b8170c023901f93f39d263d191ee)
[task 2022-08-20T11:10:48.242Z] 11:10:48     INFO - PID 17364 |     #53 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x8545732) (BuildId: 7ff4bae6fbb5b8170c023901f93f39d263d191ee)
[task 2022-08-20T11:10:48.243Z] 11:10:48     INFO - PID 17364 |     #54 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xdefa7) (BuildId: 61771a56da68479d7902082de7e73144a77484cf)
[task 2022-08-20T11:10:48.244Z] 11:10:48     INFO - PID 17364 |     #55 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:362:18 (firefox+0xdefa7)
[task 2022-08-20T11:10:48.244Z] 11:10:48     INFO - PID 17364 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/gfx/UserData.h:78:25 in RemoveAndDestroy
[task 2022-08-20T11:10:48.245Z] 11:10:48     INFO - PID 17364 | ==================
[task 2022-08-20T11:10:48.268Z] 11:10:48     INFO - PID 17364 | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2022-08-20T11:10:48.278Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b6400172000 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.279Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b640018ce00 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.280Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b6400027600 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.281Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b6400278d00 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.282Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b640011a300 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.283Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b64001e3700 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.283Z] 11:10:48     INFO - PID 17364 | [Parent 17364, Main Thread] WARNING: ContentParent: id=7b640028e100 - BlockShutdown: NotifyImpendingShutdown.: file /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:3626
[task 2022-08-20T11:10:48.791Z] 11:10:48     INFO - PID 17364 | 1660993848789	Marionette	INFO	Stopped listening on port 45571
[task 2022-08-20T11:10:49.051Z] 11:10:49     INFO - Browser not responding, setting status to CRASH
[task 2022-08-20T11:10:49.052Z] 11:10:49     INFO - TEST-UNEXPECTED-CRASH | /webcodecs/video-encoder.https.any.worker.html | expected OK
[task 2022-08-20T11:10:49.052Z] 11:10:49     INFO - TEST-INFO took 3222ms
```

---

## Comment 1 by continuation@gmail.com
*2022-08-21T21:50:38Z*

Created attachment 9290825
full TSan report

---

## Comment 2 by continuation@gmail.com
*2022-08-21T21:54:25Z*

It looks like the main thread is tearing down a CanvasRenderingContext2D at the same time as a DOM worker is looking at some kind of glyph cache.

---

## Comment 3 by dveditz@mozilla.com
*2022-08-24T21:44:15Z*

Looks like a race that would result in a UAF if we lose, and all the parts are controllable by web content. going with sec-high

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2022-08-30T12:10:49Z*

The severity field for this bug is set to S3. However, the bug is flagged with the `sec-high` keyword.
:lsalzman, could you consider increasing the severity of this security bug?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#severity_high_security.py).

---

## Comment 5 by lsalzman@mozilla.com
*2022-08-30T16:18:41Z*

This is just a race, not a use-after-free. This is just two threads stepping on ScaledFont's user data at the same time.

---

## Comment 6 by lsalzman@mozilla.com
*2022-08-30T17:56:34Z*

Created attachment 9292317
Bug 1786136 - Make UserData thread-safe. r?jrmuizel

---

## Comment 7 by lsalzman@mozilla.com
*2022-08-30T17:59:26Z*

This only affects accelerated canvas, which is only enabled in nightly.

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2022-09-01T10:02:08Z*

Make UserData thread-safe. r=jrmuizel
https://hg.mozilla.org/integration/autoland/rev/dbd5c8759f72e371fd3ce76fc3c1199b956eaa17
https://hg.mozilla.org/mozilla-central/rev/dbd5c8759f72

---
