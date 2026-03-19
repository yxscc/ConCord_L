# Comments for MOZILLA-1941449

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-01-13T23:58:01Z*

**Filed by:** sstanca [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=489960534&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/BYci1jsxQdKsLPX_dvhLbQ/runs/0/artifacts/public/logs/live_backing.log
**Reftest URL:** https://hg.mozilla.org/mozilla-central/raw-file/tip/layout/tools/reftest/reftest-analyzer.xhtml#logurl=https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/BYci1jsxQdKsLPX_dvhLbQ/runs/0/artifacts/public/logs/live_backing.log&only_show_unexpected=1

---
```
[task 2025-01-13T22:31:33.979Z] 22:31:33     INFO - TEST-PASS | /css/css-values/ic-unit-003.html | took 177ms
[task 2025-01-13T22:31:33.979Z] 22:31:33     INFO - TEST-START | /css/css-values/ic-unit-004.html
[task 2025-01-13T22:31:33.985Z] 22:31:33     INFO - PID 8357 | 1736807493984	Marionette	INFO	Testing http://web-platform.test:8000/css/css-values/ic-unit-004.html == http://web-platform.test:8000/css/css-values/reference/ic-unit-001-ref.html
[task 2025-01-13T22:31:34.727Z] 22:31:34     INFO - PID 8357 | ==================
[task 2025-01-13T22:31:34.728Z] 22:31:34     INFO - PID 8357 | WARNING: ThreadSanitizer: lock-order-inversion (potential deadlock) (pid=8854)
[task 2025-01-13T22:31:34.728Z] 22:31:34     INFO - PID 8357 |   Cycle in lock order graph: M0 (0x72440017a890) => M1 (0x727400008238) => M0
[task 2025-01-13T22:31:34.728Z] 22:31:34     INFO - PID 8357 |   Mutex M1 acquired here while holding mutex M0 in main thread:
[task 2025-01-13T22:31:34.729Z] 22:31:34     INFO - PID 8357 |     #0 pthread_mutex_lock /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1353:3 (firefox-bin+0xca46e) (BuildId: 109e1659ac654bcb8fc3171cd89941e7f80bda05)
[task 2025-01-13T22:31:34.730Z] 22:31:34     INFO - PID 8357 |     #1 mozilla::RecursiveMutex::LockInternal() /builds/worker/checkouts/gecko/xpcom/threads/RecursiveMutex.cpp:71:3 (libxul.so+0x35e1cb5) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.730Z] 22:31:34     INFO - PID 8357 |     #2 Lock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:31:42 (libxul.so+0x4d445cb) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.731Z] 22:31:34     INFO - PID 8357 |     #3 RecursiveMutexAutoLock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:80:22 (libxul.so+0x4d445cb)
[task 2025-01-13T22:31:34.732Z] 22:31:34     INFO - PID 8357 |     #4 gfxPlatformFontList::FindCharMap(gfxCharacterMap*) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:2021:12 (libxul.so+0x4d445cb)
[task 2025-01-13T22:31:34.735Z] 22:31:34     INFO - PID 8357 |     #5 mozilla::dom::FontFaceImpl::GetUnicodeRangeAsCharacterMap() /builds/worker/checkouts/gecko/layout/style/FontFaceImpl.cpp:747:50 (libxul.so+0x8efa736) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.736Z] 22:31:34     INFO - PID 8357 |     #6 mozilla::dom::FontFaceImpl::GetAttributes(gfxUserFontAttributes&) /builds/worker/checkouts/gecko/layout/style/FontFaceImpl.cpp:643:26 (libxul.so+0x8ef8c82) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.737Z] 22:31:34     INFO - PID 8357 |     #7 mozilla::dom::FontFaceSetDocumentImpl::InsertRuleFontFace(mozilla::dom::FontFaceImpl*, mozilla::dom::FontFace*, mozilla::StyleOrigin, nsTArray<mozilla::dom::FontFaceSetImpl::FontFaceRecord>&, bool&) /builds/worker/checkouts/gecko/layout/style/FontFaceSetDocumentImpl.cpp:525:19 (libxul.so+0x8f040be) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.737Z] 22:31:34     INFO - PID 8357 |     #8 mozilla::dom::FontFaceSetDocumentImpl::UpdateRules(nsTArray<nsFontFaceRuleContainer> const&) /builds/worker/checkouts/gecko/layout/style/FontFaceSetDocumentImpl.cpp:451:5 (libxul.so+0x8f037ea) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.738Z] 22:31:34     INFO - PID 8357 |     #9 mozilla::dom::FontFaceSet::UpdateRules(nsTArray<nsFontFaceRuleContainer> const&) /builds/worker/checkouts/gecko/layout/style/FontFaceSet.cpp:363:17 (libxul.so+0x8efec4f) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.738Z] 22:31:34     INFO - PID 8357 |     #10 mozilla::dom::Document::FlushUserFontSet() /builds/worker/checkouts/gecko/dom/base/Document.cpp:17300:31 (libxul.so+0x5464e66) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.739Z] 22:31:34     INFO - PID 8357 |     #11 mozilla::ServoStyleSet::PreTraverseSync() /builds/worker/checkouts/gecko/layout/style/ServoStyleSet.cpp:335:14 (libxul.so+0x8f42757) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.743Z] 22:31:34     INFO - PID 8357 |     #12 mozilla::ServoStyleSet::StyleNewSubtree(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/style/ServoStyleSet.cpp:889:3 (libxul.so+0x8f44272) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.744Z] 22:31:34     INFO - PID 8357 |     #13 nsCSSFrameConstructor::ConstructDocElementFrame(mozilla::dom::Element*) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:2382:29 (libxul.so+0x90356a5) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.744Z] 22:31:34     INFO - PID 8357 |     #14 nsCSSFrameConstructor::ContentRangeInserted(nsIContent*, nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6736:9 (libxul.so+0x9046003) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.745Z] 22:31:34     INFO - PID 8357 |     #15 nsCSSFrameConstructor::ContentInserted(nsIContent*, nsCSSFrameConstructor::InsertionKind) /builds/worker/checkouts/gecko/layout/base/nsCSSFrameConstructor.cpp:6650:3 (libxul.so+0x9045a80) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.745Z] 22:31:34     INFO - PID 8357 |     #16 mozilla::PresShell::Initialize() /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:1804:26 (libxul.so+0x8fdaf63) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.746Z] 22:31:34     INFO - PID 8357 |     #17 nsContentSink::StartLayout(bool) /builds/worker/checkouts/gecko/dom/base/nsContentSink.cpp:608:30 (libxul.so+0x5581b5f) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.746Z] 22:31:34     INFO - PID 8357 |     #18 nsHtml5TreeOpExecutor::StartLayout(bool*) /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOpExecutor.cpp:833:18 (libxul.so+0x450fe07) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.747Z] 22:31:34     INFO - PID 8357 |     #19 operator() /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOperation.cpp:1226:17 (libxul.so+0x450ecf9) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.748Z] 22:31:34     INFO - PID 8357 |     #20 match<TreeOperationMatcher, mozilla::Variant<uninitialized, opAppend, opDetach, opAppendChildrenToNewParent, opFosterParent, opAppendToDocument, opAddAttributes, nsHtml5DocumentMode, opCreateHTMLElement, opCreateSVGElement, opCreateMathMLElement, opSetFormElement, opAppendText, opFosterParentText, opAppendComment, opAppendCommentToDocument, opAppendDoctypeToDocument, opGetDocumentFragmentForTemplate, opSetDocumentFragmentForTemplate, opGetShadowRootFromHost, opGetFosterParent, opMarkAsBroken, opRunScriptThatMayDocumentWriteOrBlock, opRunScriptThatCannotDocumentWriteOrBlock, opPreventScriptExecution, opDoneAddingChildren, opDoneCreatingElement, opUpdateCharsetSource, opCharsetSwitchTo, opUpdateStyleSheet, opProcessOfflineManifest, opMarkMalformedIfScript, opStreamEnded, opSetStyleLineNumber, opSetScriptLineAndColumnNumberAndFreeze, opSvgLoad, opMaybeComplainAboutCharset, opMaybeComplainAboutDeepTree, opAddClass, opAddViewSourceHref, opAddViewSourceBase, opAddErrorType, opAddLineNumberId, opStartLayout, opEnableEncodingMenu, opShallowCloneInto> &> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:266:16 (libxul.so+0x450ecf9)
<...>
[task 2025-01-13T22:31:34.819Z] 22:31:34     INFO - PID 8357 |     #64 match<TreeOperationMatcher> /builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h:852:12 (libxul.so+0x450ecf9)
[task 2025-01-13T22:31:34.819Z] 22:31:34     INFO - PID 8357 |     #65 nsHtml5TreeOperation::Perform(nsHtml5TreeOpExecutor*, nsIContent**, bool*, bool*) /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOperation.cpp:1243:21 (libxul.so+0x450ecf9)
[task 2025-01-13T22:31:34.820Z] 22:31:34     INFO - PID 8357 |     #66 nsHtml5TreeOpExecutor::RunFlushLoop() /builds/worker/checkouts/gecko/parser/html/nsHtml5TreeOpExecutor.cpp:638:19 (libxul.so+0x450d0c8) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.820Z] 22:31:34     INFO - PID 8357 |     #67 nsHtml5ExecutorFlusher::Run() /builds/worker/checkouts/gecko/parser/html/nsHtml5StreamParser.cpp:161:18 (libxul.so+0x4512750) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.821Z] 22:31:34     INFO - PID 8357 |     #68 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:688:16 (libxul.so+0x35f1672) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.822Z] 22:31:34     INFO - PID 8357 |     #69 mozilla::TaskController::RunTask(mozilla::Task*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:215:19 (libxul.so+0x35e3811) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.822Z] 22:31:34     INFO - PID 8357 |     #70 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1015:20 (libxul.so+0x35e7940) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.822Z] 22:31:34     INFO - PID 8357 |     #71 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:838:15 (libxul.so+0x35e64a6) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.822Z] 22:31:34     INFO - PID 8357 |     #72 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:624:36 (libxul.so+0x35e67df) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.823Z] 22:31:34     INFO - PID 8357 |     #73 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:336:37 (libxul.so+0x35f9934) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.824Z] 22:31:34     INFO - PID 8357 |     #74 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x35f9934)
[task 2025-01-13T22:31:34.824Z] 22:31:34     INFO - PID 8357 |     #75 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0x360cd0a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.825Z] 22:31:34     INFO - PID 8357 |     #76 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x36131d4) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.826Z] 22:31:34     INFO - PID 8357 |     #77 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x41128ac) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.827Z] 22:31:34     INFO - PID 8357 |     #78 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:267:30 (libxul.so+0x41130cb) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.827Z] 22:31:34     INFO - PID 8357 |     #79 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4090728) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.828Z] 22:31:34     INFO - PID 8357 |     #80 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.829Z] 22:31:34     INFO - PID 8357 |     #81 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.830Z] 22:31:34     INFO - PID 8357 |     #82 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8bafa23) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.831Z] 22:31:34     INFO - PID 8357 |     #83 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:470:33 (libxul.so+0x8cb406a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.831Z] 22:31:34     INFO - PID 8357 |     #84 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:646:20 (libxul.so+0x9be78ff) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.832Z] 22:31:34     INFO - PID 8357 |     #85 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x411307a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.833Z] 22:31:34     INFO - PID 8357 |     #86 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4090728) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.834Z] 22:31:34     INFO - PID 8357 |     #87 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.835Z] 22:31:34     INFO - PID 8357 |     #88 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.836Z] 22:31:34     INFO - PID 8357 |     #89 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:584:34 (libxul.so+0x9be6968) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.837Z] 22:31:34     INFO - PID 8357 |     #90 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:64:12 (libxul.so+0x9bf0ca2) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.837Z] 22:31:34     INFO - PID 8357 |     #91 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:397:22 (firefox-bin+0x14bd7d) (BuildId: 109e1659ac654bcb8fc3171cd89941e7f80bda05)
[task 2025-01-13T22:31:34.838Z] 22:31:34     INFO - PID 8357 |     Hint: use TSAN_OPTIONS=second_deadlock_stack=1 to get more informative warning message
[task 2025-01-13T22:31:34.840Z] 22:31:34     INFO - PID 8357 |   Mutex M0 acquired here while holding mutex M1 in main thread:
[task 2025-01-13T22:31:34.841Z] 22:31:34     INFO - PID 8357 |     #0 pthread_mutex_lock /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1353:3 (firefox-bin+0xca46e) (BuildId: 109e1659ac654bcb8fc3171cd89941e7f80bda05)
[task 2025-01-13T22:31:34.842Z] 22:31:34     INFO - PID 8357 |     #1 mozilla::RecursiveMutex::LockInternal() /builds/worker/checkouts/gecko/xpcom/threads/RecursiveMutex.cpp:71:3 (libxul.so+0x35e1cb5) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.842Z] 22:31:34     INFO - PID 8357 |     #2 Lock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:31:42 (libxul.so+0x8f0803f) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.843Z] 22:31:34     INFO - PID 8357 |     #3 RecursiveMutexAutoLock /builds/worker/workspace/obj-build/dist/include/mozilla/RecursiveMutex.h:80:22 (libxul.so+0x8f0803f)
[task 2025-01-13T22:31:34.844Z] 22:31:34     INFO - PID 8357 |     #4 mozilla::dom::FontFaceSetImpl::ForgetLocalFaces() /builds/worker/checkouts/gecko/layout/style/FontFaceSetImpl.cpp:931:28 (libxul.so+0x8f0803f)
[task 2025-01-13T22:31:34.847Z] 22:31:34     INFO - PID 8357 |     #5 non-virtual thunk to mozilla::dom::FontFaceSetImpl::ForgetLocalFaces() /builds/worker/checkouts/gecko/layout/style/FontFaceSetImpl.cpp (libxul.so+0x8f08399) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.848Z] 22:31:34     INFO - PID 8357 |     #6 gfxPlatformFontList::RebuildLocalFonts(bool) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:2884:16 (libxul.so+0x4d3ea26) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.848Z] 22:31:34     INFO - PID 8357 |     #7 gfxPlatformFontList::ForceGlobalReflowLocked(gfxPlatform::GlobalReflowFlags) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:2854:7 (libxul.so+0x4d3c702) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.849Z] 22:31:34     INFO - PID 8357 |     #8 gfxPlatformFontList::UpdateFontList(bool) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformFontList.cpp:1006:7 (libxul.so+0x4d3b494) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.850Z] 22:31:34     INFO - PID 8357 |     #9 gfxPlatform::UpdateFontList(bool) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1778:44 (libxul.so+0x4caeb90) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.851Z] 22:31:34     INFO - PID 8357 |     #10 mozilla::dom::ContentChild::RecvRebuildFontList(bool const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:2439:33 (libxul.so+0x84159a4) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.852Z] 22:31:34     INFO - PID 8357 |     #11 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:10745:80 (libxul.so+0x85846de) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.853Z] 22:31:34     INFO - PID 8357 |     #12 mozilla::dom::ContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:3640:25 (libxul.so+0x841acf0) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.854Z] 22:31:34     INFO - PID 8357 |     #13 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1790:25 (libxul.so+0x410e58d) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.855Z] 22:31:34     INFO - PID 8357 |     #14 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1717:9 (libxul.so+0x410cf78) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.856Z] 22:31:34     INFO - PID 8357 |     #15 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1508:3 (libxul.so+0x410d583) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.856Z] 22:31:34     INFO - PID 8357 |     #16 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1608:14 (libxul.so+0x410dd37) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.857Z] 22:31:34     INFO - PID 8357 |     #17 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:688:16 (libxul.so+0x35f1672) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.858Z] 22:31:34     INFO - PID 8357 |     #18 mozilla::TaskController::RunTask(mozilla::Task*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:215:19 (libxul.so+0x35e3811) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.859Z] 22:31:34     INFO - PID 8357 |     #19 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1015:20 (libxul.so+0x35e7940) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.860Z] 22:31:34     INFO - PID 8357 |     #20 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:838:15 (libxul.so+0x35e64a6) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.861Z] 22:31:34     INFO - PID 8357 |     #21 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:624:36 (libxul.so+0x35e67df) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.862Z] 22:31:34     INFO - PID 8357 |     #22 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:339:37 (libxul.so+0x35f9967) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #23 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x35f9967)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0x360cd0a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x36131d4) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #26 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x4112953) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #27 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:267:30 (libxul.so+0x41130cb) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #28 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4090728) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #29 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #30 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.867Z] 22:31:34     INFO - PID 8357 |     #31 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8bafa23) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #32 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:470:33 (libxul.so+0x8cb406a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #33 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:646:20 (libxul.so+0x9be78ff) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #34 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x411307a) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #35 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4090728) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #36 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.871Z] 22:31:34     INFO - PID 8357 |     #37 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4090728)
[task 2025-01-13T22:31:34.872Z] 22:31:34     INFO - PID 8357 |     #38 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:584:34 (libxul.so+0x9be6968) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.872Z] 22:31:34     INFO - PID 8357 |     #39 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:64:12 (libxul.so+0x9bf0ca2) (BuildId: d2fa31ce06c9e6fcc272e254c352df6f1c5ea0d8)
[task 2025-01-13T22:31:34.873Z] 22:31:34     INFO - PID 8357 |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:397:22 (firefox-bin+0x14bd7d) (BuildId: 109e1659ac654bcb8fc3171cd89941e7f80bda05)
[task 2025-01-13T22:31:34.874Z] 22:31:34     INFO - PID 8357 | SUMMARY: ThreadSanitizer: lock-order-inversion (potential deadlock) /builds/worker/checkouts/gecko/xpcom/threads/RecursiveMutex.cpp:71:3 in mozilla::RecursiveMutex::LockInternal()
[task 2025-01-13T22:31:34.875Z] 22:31:34     INFO - PID 8357 | ==================
[task 2025-01-13T22:31:34.876Z] 22:31:34     INFO - PID 8357 | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2025-01-13T22:31:34.982Z] 22:31:34     INFO - TEST-UNEXPECTED-ERROR | /css/css-values/ic-unit-004.html | Testing http://web-platform.test:8000/css/css-values/ic-unit-004.html == http://web-platform.test:8000/css/css-values/reference/ic-unit-001-ref.html
[task 2025-01-13T22:31:34.982Z] 22:31:34     INFO - TypeError: can't access property "getActor", webProgress.browsingContext.currentWindowGlobal is null
[task 2025-01-13T22:31:34.983Z] 22:31:34     INFO - loadTestUrl@chrome://remote/content/marionette/reftest.sys.mjs:685:9
[task 2025-01-13T22:31:34.983Z] 22:31:34     INFO - REFTEST   IMAGE 1 (TEST): data:image/png;base64,
[task 2025-01-13T22:31:34.983Z] 22:31:34     INFO - REFTEST   IMAGE 2 (REFERENCE): data:image/png;base64,
[task 2025-01-13T22:31:34.983Z] 22:31:34     INFO - TEST-INFO took 1002ms
[task 2025-01-13T22:31:37.954Z] 22:31:37     INFO - PID 8357 | 1736807497953	Marionette	INFO	Stopped listening on port 54510
[task 2025-01-13T22:31:38.095Z] 22:31:38     INFO - PID 8357 | [Parent 8357, IPC I/O Parent] WARNING: process 8854 exited on signal 6: file /builds/worker/checkouts/gecko/ipc/chromium/src/chrome/common/process_watcher_posix_sigchld.cc:126
[task 2025-01-13T22:31:38.111Z] 22:31:38     INFO - PID 8357 | JavaScript error: chrome://remote/content/shared/TabManager.sys.mjs, line 144: TypeError: can't access property "gBrowser", win is null
[task 2025-01-13T22:31:38.160Z] 22:31:38     INFO - PID 8357 | JavaScript error: chrome://remote/content/marionette/cert.sys.mjs, line 47: NS_ERROR_NOT_AVAILABLE: Component returned failure code: 0x80040111 (NS_ERROR_NOT_AVAILABLE) [nsICertOverrideService.setDisableAllSecurityChecksAndLetAttackersInterceptMyData]
[task 2025-01-13T22:31:38.350Z] 22:31:38     INFO - Browser exited with return code -15
[task 2025-01-13T22:31:38.352Z] 22:31:38  WARNING - Exception during reftest teardown:
[task 2025-01-13T22:31:38.352Z] 22:31:38  WARNING - Traceback (most recent call last):
[task 2025-01-13T22:31:38.352Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/tests/web-platform/tests/tools/wptrunner/wptrunner/executors/executormarionette.py", line 1060, in teardown
[task 2025-01-13T22:31:38.352Z] 22:31:38  WARNING -     handles = self.protocol.marionette.window_handles
[task 2025-01-13T22:31:38.352Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 1518, in window_handles
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     with self.using_context("content"):
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/usr/lib/python3.8/contextlib.py", line 113, in __enter__
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     return next(self.gen)
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 1599, in using_context
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     scope = self._send_message("Marionette:GetContext", key="value")
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/decorators.py", line 34, in _
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     m._handle_socket_failure()
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 820, in _handle_socket_failure
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     reraise(exc_cls, exc, tb)
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/tests/web-platform/tests/tools/third_party/six/six.py", line 719, in reraise
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     raise value
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/decorators.py", line 24, in _
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     return func(*args, **kwargs)
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 769, in _send_message
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     msg = self.client.request(name, params)
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/transport.py", line 382, in request
[task 2025-01-13T22:31:38.353Z] 22:31:38  WARNING -     return self.receive()
[task 2025-01-13T22:31:38.354Z] 22:31:38  WARNING -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/transport.py", line 229, in receive
[task 2025-01-13T22:31:38.354Z] 22:31:38  WARNING -     raise socket.error("No data received over socket")
[task 2025-01-13T22:31:38.354Z] 22:31:38  WARNING - OSError: No data received over socket
[task 2025-01-13T22:31:38.354Z] 22:31:38  WARNING - 
[task 2025-01-13T22:31:38.355Z] 22:31:38     INFO - Closing logging queue
[task 2025-01-13T22:31:38.356Z] 22:31:38     INFO - queue closed
[task 2025-01-13T22:31:38.366Z] 22:31:38     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2025-01-13T22:31:38.367Z] 22:31:38     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox --marionette about:blank -profile /tmp/tmpmpjozcqv
[task 2025-01-13T22:31:38.375Z] 22:31:38     INFO - PID 8662 | ATTENTION: default value of option mesa_glthread overridden by environment.
[task 2025-01-13T22:31:38.375Z] 22:31:38     INFO - PID 8662 | 1736807458052	Marionette	INFO	Marionette enabled
[task 2025-01-13T22:31:38.376Z] 22:31:38     INFO - PID 8662 | ATTENTION: default value of option mesa_glthread overridden by environment.
[task 2025-01-13T22:31:38.377Z] 22:31:38     INFO - PID 8662 | 1736807458914	Marionette	INFO	Listening on port 40024
[task 2025-01-13T22:31:38.380Z] 22:31:38     INFO - PID 8662 | Crash Annotation GraphicsCriticalError: |[0][GFX1-]: Calling WaitFlushedEvent::Run: is delayed: 3221 (t=13.4942) [GFX1-]: Calling WaitFlushedEvent::Run: is delayed: 3221
[task 2025-01-13T22:31:38.381Z] 22:31:38     INFO - PID 8662 | console.error: ({})
[task 2025-01-13T22:31:38.381Z] 22:31:38     INFO - Starting runner
[task 2025-01-13T22:31:39.142Z] 22:31:39     INFO - TEST-START | /css/css-values/ic-unit-008.html
[task 2025-01-13T22:31:39.266Z] 22:31:39     INFO - Setting pref dom.customHighlightAPI.enabled to true
[task 2025-01-13T22:31:39.334Z] 22:31:39     INFO - Setting pref layout.css.transition-behavior.enabled to true
[task 2025-01-13T22:31:39.371Z] 22:31:39     INFO - Setting pref layout.css.basic-shape-shape.enabled to true
[task 2025-01-13T22:31:39.840Z] 22:31:39     INFO - PID 8662 | 1736807499839	Marionette	INFO	Testing http://web-platform.test:8000/css/css-values/ic-unit-008.html == http://web-platform.test:8000/css/css-values/reference/ic-unit-008-ref.html
[task 2025-01-13T22:31:40.913Z] 22:31:40     INFO - PID 8662 | 1736807500912	Marionette	INFO	No differences allowed
[task 2025-01-13T22:31:40.940Z] 22:31:40     INFO - TEST-PASS | /css/css-values/ic-unit-008.html | took 1797ms
```

---

## Comment 1 by sstanca@mozilla.com
*2025-01-14T00:07:35Z*

Hi! Could you help us regarding [this](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=success%2Ctestfailed%2Cbusted%2Cexception&fromchange=2cf4e1b384d5e868f1e8dcdfd14c81285076ed1d&searchStr=linux%2C18.04%2Cx64%2Cwebrender%2Ctsan%2Copt%2Cweb%2Cplatform%2Ctests%2Ctest-linux1804-64-tsan-qr%2Fopt-web-platform-tests-reftest%2Cwr2&tochange=f8204d7688dfbf9ecfca24de3e7fbbcdadd95c36&selectedTaskRun=V0R7TyKSQMiT5n4K_UY71w.0) failure? At first we guessed that it's coming from the push were it initially appered only to find out later that it's also replicating on mozilla-central and somehow it looks related with https://hg.mozilla.org/mozilla-central/rev/4de847c4b4f9799abdf6302e7c0a915e9e11a7e8 or https://hg.mozilla.org/mozilla-central/rev/b38ed63594990aa39d743d50377a43b0c31601d8

---

## Comment 2 by continuation@gmail.com
*2025-01-14T00:22:57Z*

Looking at the stacks, I see `gfxPlatformFontList::ForceGlobalReflowLocked` in them, and I see that bug 1935149 touched code involved with that, so I think that looks related.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2025-01-14T00:43:01Z*

Set release status flags based on info from the regressing bug 1935149

---

## Comment 4 by jfkthame@gmail.com
*2025-01-18T22:12:51Z*

Created attachment 9460399
Bug 1941449 - Release the platform font-list lock during RebuildLocalFonts, to avoid risk of a potential deadlock. r=#gfx-reviewers



No reliable testcase, but TSan builds have been intermittently reporting a
"possible deadlock" warning. To avoid this, we can take a local copy of the
list of user font sets to be processed, and then release our hold on the
gfxPlatformFontList mutex before calling into each set.

---

## Comment 5 by pulsebot@bmo.tld
*2025-01-19T14:12:05Z*

Pushed by jkew@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e2991b744b93
Release the platform font-list lock during RebuildLocalFonts, to avoid risk of a potential deadlock. r=gfx-reviewers,lsalzman

---

## Comment 6 by orangefactor@bots.tld
*2025-01-20T06:55:34Z*

## Summary
43 failures in 4508 pushes (0.01 failures/push) were associated with this bug in the last 7 days.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* autoland: 21
* mozilla-central: 15
* try: 7

## Platform and build breakdown:
* linux1804-64-tsan-qr: 43
  * opt: 43

## Table
| |**no_variant**|
|---|:-:|
|**linux1804-64-tsan-qr/-/opt**|43|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1941449&startday=2025-01-13&endday=2025-01-19&tree=all

---

## Comment 7 by amarc@mozilla.com
*2025-01-20T10:42:52Z*

https://hg.mozilla.org/mozilla-central/rev/e2991b744b93

---

## Comment 8 by orangefactor@bots.tld
*2025-01-27T06:51:03Z*

## Summary
1 failures in 4035 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

## Repository breakdown:
* try: 1

## Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux1804-64-tsan-qr--/opt**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1941449&startday=2025-01-20&endday=2025-01-26&tree=all

---
