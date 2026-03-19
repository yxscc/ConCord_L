# Comments for MOZILLA-1616507

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-02-19T09:08:03Z*

**Filed by:** aciure [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=289483776&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/EQCEWV8mRuSS9M7D9uf2OQ/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-02-19T08:39:02.015Z] 08:39:02     INFO -  PID 13265 |     #48 Interpret(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:1935:17 (libxul.so+0x6442511)
[task 2020-02-19T08:39:02.016Z] 08:39:02     INFO -  PID 13265 |     #49 js::RunScript(JSContext*, js::RunState&) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:449:10 (libxul.so+0x6440fab)
[task 2020-02-19T08:39:02.017Z] 08:39:02     INFO -  PID 13265 |     #50 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value const&, js::AbstractFramePtr, JS::Value*) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:825:13 (libxul.so+0x64605f7)
[task 2020-02-19T08:39:02.017Z] 08:39:02     INFO -  PID 13265 |     #51 js::Execute(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value*) /builds/worker/workspace/build/src/js/src/vm/Interpreter.cpp:858:10 (libxul.so+0x646094d)
[task 2020-02-19T08:39:02.018Z] 08:39:02     INFO -  PID 13265 |     #52 EvaluateSourceBuffer<mozilla::Utf8Unit> /builds/worker/workspace/build/src/js/src/vm/CompilationAndEvaluation.cpp:568:10 (libxul.so+0x65c82f0)
[task 2020-02-19T08:39:02.019Z] 08:39:02     INFO -  PID 13265 |     #53 JS::EvaluateDontInflate(JSContext*, JS::ReadOnlyCompileOptions const&, JS::SourceText<mozilla::Utf8Unit>&, JS::MutableHandle<JS::Value>) /builds/worker/workspace/build/src/js/src/vm/CompilationAndEvaluation.cpp:600:10 (libxul.so+0x65c82f0)
[task 2020-02-19T08:39:02.020Z] 08:39:02     INFO -  PID 13265 |     #54 ProcessArgs /builds/worker/workspace/build/src/js/xpconnect/src/XPCShellImpl.cpp:1001:11 (libxul.so+0x187dde7)
[task 2020-02-19T08:39:02.021Z] 08:39:02     INFO -  PID 13265 |     #55 XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/js/xpconnect/src/XPCShellImpl.cpp:1401:14 (libxul.so+0x187dde7)
[task 2020-02-19T08:39:02.021Z] 08:39:02     INFO -  PID 13265 |     #56 mozilla::BootstrapImpl::XRE_XPCShellMain(int, char**, char**, XREShellData const*) /builds/worker/workspace/build/src/toolkit/xre/Bootstrap.cpp:54:12 (libxul.so+0x6336cdb)
[task 2020-02-19T08:39:02.022Z] 08:39:02     INFO -  PID 13265 |     #57 main /builds/worker/workspace/build/src/js/xpconnect/shell/xpcshell.cpp:66:27 (xpcshell+0xc82d6)
[task 2020-02-19T08:39:02.022Z] 08:39:02     INFO -  PID 13265 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/build/src/netwerk/cache2/CacheFile.cpp:2362:48 in EntryWouldExceedLimit
[task 2020-02-19T08:39:02.023Z] 08:39:02     INFO -  PID 13265 | ==================
[task 2020-02-19T08:39:02.023Z] 08:39:02     INFO -  PID 13265 | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=2.6486) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-02-19T08:39:02.024Z] 08:39:02     INFO -  PID 13265 | Exiting due to channel error.
[task 2020-02-19T08:39:02.025Z] 08:39:02     INFO -  <<<<<<<
[task 2020-02-19T08:39:02.025Z] 08:39:02     INFO -  TEST-START | toolkit/mozapps/update/tests/unit_base_updater/marMissingUpdateSettings.js
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  TEST-PASS | toolkit/mozapps/update/tests/unit_base_updater/marMissingUpdateSettings.js | took 16266ms
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  INFO | Result summary:
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  INFO | Passed: 486
[task 2020-02-19T08:39:18.259Z] 08:39:18  WARNING -  INFO | Failed: 1
[task 2020-02-19T08:39:18.259Z] 08:39:18  WARNING -  One or more unittests failed.
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  INFO | Todo: 0
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  INFO | Retried: 2
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  SUITE-END | took 1759s
[task 2020-02-19T08:39:18.259Z] 08:39:18     INFO -  Node moz-http2 server shutting down ...
[task 2020-02-19T08:39:18.281Z] 08:39:18    ERROR - Return code: 1
[task 2020-02-19T08:39:18.282Z] 08:39:18     INFO - TinderboxPrint: xpcshell-xpcshell<br/>486/<em class="testfail">1</em>/0
[task 2020-02-19T08:39:18.284Z] 08:39:18  WARNING - # TBPL FAILURE #
[task 2020-02-19T08:39:18.284Z] 08:39:18  WARNING - setting return code to 2
[task 2020-02-19T08:39:18.284Z] 08:39:18  WARNING - The xpcshell suite: xpcshell ran with return status: FAILURE

---

## Comment 1 by choller@mozilla.com
*2020-02-19T11:50:40Z*

This is an automated crash issue comment:

Summary: ThreadSanitizer: data race [@ EntryWouldExceedLimit] vs. [@ mozilla::net::CacheFile::OnFileOpened]
Build version: autoland revision 1effb11e8e178a9b1f25ba171f4d52f857ebb713

Looks like we are racing on `mMemoryOnly`. Maybe `EntryWouldExceedLimit` needs a `CacheFileAutoLock`?

---

## Comment 2 by choller@mozilla.com
*2020-02-19T11:50:41Z*

Created attachment 9127524
Detailed Crash Information

---

## Comment 3 by orangefactor@bots.tld
*2020-02-24T06:21:02Z*

1 failures in 4045 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1616507&startday=2020-02-17&endday=2020-02-23&tree=all

---

## Comment 4 by michal.novotny@gmail.com
*2020-02-24T10:20:04Z*

Created attachment 9128450
Bug 1616507 - Intermittent PID 13265 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/build/src/netwerk/cache2/CacheFile.cpp:2362:48 in EntryWouldExceedLimit


Added a lock to CacheFile::EntryWouldExceedLimit() and CacheFile::SetMemoryOnly() to avoid data race on mMemoryOnly.

---

## Comment 5 by pulsebot@bmo.tld
*2020-02-26T11:58:24Z*

Pushed by mnovotny@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2e525fff28ff
Intermittent PID 13265 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/build/src/netwerk/cache2/CacheFile.cpp:2362:48 in EntryWouldExceedLimit r=mayhemer

---

## Comment 6 by opoprus@mozilla.com
*2020-02-26T16:28:42Z*

https://hg.mozilla.org/mozilla-central/rev/2e525fff28ff

---
