# Comments for MOZILLA-1790188

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-09-10T10:46:34Z*

**Filed by:** ccozmuta [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=390090641&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/EYr0GJ2QS8qypk7vvG5AMg/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-09-10T10:13:37.296Z] 10:13:37     INFO - GECKO(6821) |     #32 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x888995e) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.297Z] 10:13:37     INFO - GECKO(6821) |     #33 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:981:17 (libxul.so+0x1fe01db) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.298Z] 10:13:37     INFO - GECKO(6821) |     #34 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x12195f7) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.299Z] 10:13:37     INFO - GECKO(6821) |     #35 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x1218942) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.299Z] 10:13:37     INFO - GECKO(6821) |     #36 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:958:11 (libxul.so+0x85f635d) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.300Z] 10:13:37     INFO - GECKO(6821) |     #37 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5463:18 (libxul.so+0x85e3bdc) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.301Z] 10:13:37     INFO - GECKO(6821) |     #38 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5913:8 (libxul.so+0x85e4d32) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.302Z] 10:13:37     INFO - GECKO(6821) |     #39 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5969:21 (libxul.so+0x85e53a4) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.303Z] 10:13:37     INFO - GECKO(6821) |     #40 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x85f1722) (BuildId: 4fbb9785d8d6c8eb2ca4deae3c022ceb846eb0fd)
[task 2022-09-10T10:13:37.304Z] 10:13:37     INFO - GECKO(6821) |     #41 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox+0xe012f) (BuildId: 7bd3a882d74bad9a1292ba69a9ba4abf0edce066)
[task 2022-09-10T10:13:37.305Z] 10:13:37     INFO - GECKO(6821) |     #42 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:430:16 (firefox+0xe012f)
[task 2022-09-10T10:13:37.306Z] 10:13:37     INFO - GECKO(6821) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/layers/TextureHost.h:578:5 in ReleaseCompositableRef
[task 2022-09-10T10:13:37.306Z] 10:13:37     INFO - GECKO(6821) | ==================
[task 2022-09-10T10:13:37.307Z] 10:13:37     INFO - GECKO(6821) | Exiting due to channel error.
[task 2022-09-10T10:13:37.307Z] 10:13:37     INFO - GECKO(6821) | Exiting due to channel error.
[task 2022-09-10T10:13:37.308Z] 10:13:37     INFO - GECKO(6821) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=51.5076) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=28.4225) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2022-09-10T10:13:37.309Z] 10:13:37     INFO - GECKO(6821) | Exiting due to channel error.
[task 2022-09-10T10:13:37.310Z] 10:13:37     INFO - GECKO(6821) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=55.3227) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=61.6939) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2022-09-10T10:13:37.311Z] 10:13:37     INFO - GECKO(6821) | Exiting due to channel error.
[task 2022-09-10T10:13:37.311Z] 10:13:37     INFO - GECKO(6821) | Exiting due to channel error.
[task 2022-09-10T10:13:37.312Z] 10:13:37     INFO - GECKO(6821) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=62.5177) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=7.34663) Exiting due to channel error.
[task 2022-09-10T10:13:37.313Z] 10:13:37     INFO - GECKO(6821) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=10.4208) Exiting due to channel error.
[task 2022-09-10T10:13:37.314Z] 10:13:37     INFO - GECKO(6821) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=55.2738) Exiting due to channel error.
[task 2022-09-10T10:13:38.181Z] 10:13:38     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2022-09-10T10:13:38.182Z] 10:13:38     INFO - Buffered messages logged at 10:13:25
[task 2022-09-10T10:13:38.182Z] 10:13:38     INFO - Entering test bound test_find_octet_stream_pdf
[task 2022-09-10T10:13:38.182Z] 10:13:38     INFO - Buffered messages logged at 10:13:26
[task 2022-09-10T10:13:38.184Z] 10:13:38     INFO - Console message: [JavaScript Warning: "Partitioned cookie or storage access was provided to “http://mochi.test:8888/browser/toolkit/components/pdfjs/test/file_pdfjs_object_stream.pdf” because it is loaded in the third-party context and dynamic state partitioning is enabled."]
[task 2022-09-10T10:13:38.184Z] 10:13:38     INFO - Buffered messages logged at 10:13:28
[task 2022-09-10T10:13:38.185Z] 10:13:38     INFO - TEST-PASS | toolkit/components/pdfjs/test/browser_pdfjs_find.js | cmd_find should be enabled - 
[task 2022-09-10T10:13:38.186Z] 10:13:38     INFO - TEST-PASS | toolkit/components/pdfjs/test/browser_pdfjs_find.js | cmd_findAgain should be enabled - 
[task 2022-09-10T10:13:38.186Z] 10:13:38     INFO - TEST-PASS | toolkit/components/pdfjs/test/browser_pdfjs_find.js | cmd_findPrevious should be enabled - 
[task 2022-09-10T10:13:38.186Z] 10:13:38     INFO - Leaving test bound test_find_octet_stream_pdf
[task 2022-09-10T10:13:38.187Z] 10:13:38     INFO - Entering test bound test_findbar_in_pdf
[task 2022-09-10T10:13:38.187Z] 10:13:38     INFO - Buffered messages logged at 10:13:29
[task 2022-09-10T10:13:38.188Z] 10:13:38     INFO - Console message: [JavaScript Warning: "Script terminated by timeout at:
[task 2022-09-10T10:13:38.188Z] 10:13:38     INFO - _updateInternalState@resource://pdf.js/web/viewer.js:6782:3
[task 2022-09-10T10:13:38.189Z] 10:13:38     INFO - _pushOrReplaceState@resource://pdf.js/web/viewer.js:6668:10
[task 2022-09-10T10:13:38.189Z] 10:13:38     INFO - _tryPushCurrentPosition@resource://pdf.js/web/viewer.js:6700:12
[task 2022-09-10T10:13:38.189Z] 10:13:38     INFO - _pageHide@resource://pdf.js/web/viewer.js:6900:12
[task 2022-09-10T10:13:38.189Z] 10:13:38     INFO - " {file: "resource://pdf.js/web/viewer.js" line: 6782}]
[task 2022-09-10T10:13:38.189Z] 10:13:38     INFO - Console message: [JavaScript Warning: "Partitioned cookie or storage access was provided to “http://mochi.test:8888/browser/toolkit/components/pdfjs/test/file_pdfjs_test.pdf” because it is loaded in the third-party context and dynamic state partitioning is enabled."]
[task 2022-09-10T10:13:38.190Z] 10:13:38     INFO - Buffered messages logged at 10:13:35
[task 2022-09-10T10:13:38.190Z] 10:13:38     INFO - performing a find for Mozilla
[task 2022-09-10T10:13:38.191Z] 10:13:38     INFO - Buffered messages logged at 10:13:36
[task 2022-09-10T10:13:38.191Z] 10:13:38     INFO - TEST-PASS | toolkit/components/pdfjs/test/browser_pdfjs_find.js | The Mozilla string was found in the PDF document - 
[task 2022-09-10T10:13:38.192Z] 10:13:38     INFO - Leaving test bound test_findbar_in_pdf
[task 2022-09-10T10:13:38.192Z] 10:13:38     INFO - Entering test bound test_findbar_in_pdf_after_adopt
[task 2022-09-10T10:13:38.193Z] 10:13:38     INFO - Console message: [JavaScript Error: "TypeError: can't access property "getTabBrowser", browser is null" {file: "resource://pdf.js/PdfjsParent.jsm" line: 150}]
[task 2022-09-10T10:13:38.193Z] 10:13:38     INFO - _updateMatchesCount@resource://pdf.js/PdfjsParent.jsm:150:22
[task 2022-09-10T10:13:38.194Z] 10:13:38     INFO - receiveMessage@resource://pdf.js/PdfjsParent.jsm:81:21
[task 2022-09-10T10:13:38.194Z] 10:13:38     INFO - 
[task 2022-09-10T10:13:38.194Z] 10:13:38     INFO - Console message: [JavaScript Warning: "Script terminated by timeout at:
[task 2022-09-10T10:13:38.194Z] 10:13:38     INFO - _layoutText@resource://pdf.js/build/pdf.js:15390:14
[task 2022-09-10T10:13:38.195Z] 10:13:38     INFO - appendText@resource://pdf.js/build/pdf.js:15273:10
[task 2022-09-10T10:13:38.195Z] 10:13:38     INFO - _processItems@resource://pdf.js/build/pdf.js:15386:17
[task 2022-09-10T10:13:38.195Z] 10:13:38     INFO - __webpack_modules__</_render/pump/<@resource://pdf.js/build/pdf.js:15469:16
[task 2022-09-10T10:13:38.195Z] 10:13:38     INFO - " {file: "resource://pdf.js/build/pdf.js" line: 15390}]
[task 2022-09-10T10:13:38.195Z] 10:13:38     INFO - Buffered messages finished
[task 2022-09-10T10:13:38.196Z] 10:13:38    ERROR - TEST-UNEXPECTED-FAIL | toolkit/components/pdfjs/test/browser_pdfjs_find.js | application terminated with exit code -6
[task 2022-09-10T10:13:38.196Z] 10:13:38     INFO - runtests.py | Application ran for: 0:01:09.017981
[task 2022-09-10T10:13:38.197Z] 10:13:38     INFO - zombiecheck | Reading PID log: /tmp/tmpi1wpk167pidlog
[task 2022-09-10T10:13:38.197Z] 10:13:38     INFO - ==> process 6821 launched child process 6837
[task 2022-09-10T10:13:38.198Z] 10:13:38     INFO - ==> process 6821 launched child process 6890
[task 2022-09-10T10:13:38.198Z] 10:13:38     INFO - ==> process 6821 launched child process 6914
[task 2022-09-10T10:13:38.199Z] 10:13:38     INFO - ==> process 6821 launched child process 6968
[task 2022-09-10T10:13:38.199Z] 10:13:38     INFO - ==> process 6821 launched child process 6971
[task 2022-09-10T10:13:38.199Z] 10:13:38     INFO - ==> process 6821 launched child process 7005
[task 2022-09-10T10:13:38.200Z] 10:13:38     INFO - ==> process 6821 launched child process 7032
[task 2022-09-10T10:13:38.201Z] 10:13:38     INFO - ==> process 6821 launched child process 7060
[task 2022-09-10T10:13:38.201Z] 10:13:38     INFO - ==> process 6821 launched child process 7092
[task 2022-09-10T10:13:38.202Z] 10:13:38     INFO - ==> process 6821 launched child process 7144
[task 2022-09-10T10:13:38.202Z] 10:13:38     INFO - ==> process 6821 launched child process 7147
[task 2022-09-10T10:13:38.202Z] 10:13:38     INFO - ==> process 6821 launched child process 7210
[task 2022-09-10T10:13:38.203Z] 10:13:38     INFO - ==> process 6821 launched child process 7251
[task 2022-09-10T10:13:38.204Z] 10:13:38     INFO - ==> process 6821 launched child process 7276
[task 2022-09-10T10:13:38.204Z] 10:13:38     INFO - ==> process 6821 launched child process 7304
[task 2022-09-10T10:13:38.205Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 6914
[task 2022-09-10T10:13:38.205Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7144
[task 2022-09-10T10:13:38.206Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7304
[task 2022-09-10T10:13:38.206Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 6890
[task 2022-09-10T10:13:38.207Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7147
[task 2022-09-10T10:13:38.207Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7210
[task 2022-09-10T10:13:38.208Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7276
[task 2022-09-10T10:13:38.209Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7251
[task 2022-09-10T10:13:38.209Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7032
[task 2022-09-10T10:13:38.210Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 6837
[task 2022-09-10T10:13:38.210Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7060
[task 2022-09-10T10:13:38.211Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7092
[task 2022-09-10T10:13:38.212Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 6968
[task 2022-09-10T10:13:38.212Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 6971
[task 2022-09-10T10:13:38.213Z] 10:13:38     INFO - zombiecheck | Checking for orphan process with PID: 7005
[task 2022-09-10T10:13:38.213Z] 10:13:38     INFO - Stopping web server
[task 2022-09-10T10:13:38.213Z] 10:13:38     INFO - Server shut down.
[task 2022-09-10T10:13:38.229Z] 10:13:38     INFO - Web server killed.
[task 2022-09-10T10:13:38.230Z] 10:13:38     INFO - Stopping web socket server
[task 2022-09-10T10:13:38.250Z] 10:13:38     INFO - Stopping ssltunnel
```

---

## Comment 1 by continuation@gmail.com
*2022-09-10T19:09:15Z*

Created attachment 9294112
TSan report

---

## Comment 2 by continuation@gmail.com
*2022-09-10T19:10:38Z*

Possibly a dupe of an existing issue, like bug 1789658.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2022-09-11T05:32:18Z*

Set release status flags based on info from the regressing bug 1784109

---

## Comment 4 by sotaro.ikeda.g@gmail.com
*2022-09-12T00:51:02Z*

ReleaseCompositableRef of remote texture's TextureHost needs to be updated with RemoteTextureMap::mMutex. But RemoteTextureMap::UnregisterTextureOwner() does not care about it.

---

## Comment 5 by sotaro.ikeda.g@gmail.com
*2022-09-12T01:50:30Z*

Created attachment 9294167
Bug 1790188 - Fix releasing CompositableRef of mLatestTextureHost

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2022-09-12T12:23:27Z*

Fix releasing CompositableRef of mLatestTextureHost r=lsalzman
https://hg.mozilla.org/integration/autoland/rev/dd5a8e0d13b4831a92c807561f138d5df830e670
https://hg.mozilla.org/mozilla-central/rev/dd5a8e0d13b4

---
