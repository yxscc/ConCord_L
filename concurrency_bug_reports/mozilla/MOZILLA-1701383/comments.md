# Comments for MOZILLA-1701383

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-03-27T04:11:39Z*

**Filed by:** nerli [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=334620678&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Wk0CQpWxR_6Elf6r0qm23Q/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-03-27T01:52:40.246Z] 01:52:40     INFO - TEST-START | /mediacapture-streams/MediaStream-default-feature-policy.https.html
[task 2021-03-27T01:52:40.254Z] 01:52:40     INFO - Closing window 85
[task 2021-03-27T01:52:40.935Z] 01:52:40     INFO - PID 14973 | ==================
[task 2021-03-27T01:52:40.937Z] 01:52:40     INFO - PID 14973 | WARNING: ThreadSanitizer: data race (pid=15578)
[task 2021-03-27T01:52:40.937Z] 01:52:40     INFO - PID 14973 |   Write of size 8 at 0x7b48000a6b78 by thread T31:
[task 2021-03-27T01:52:40.938Z] 01:52:40     INFO - PID 14973 |     #0 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 (libxul.so+0x3c1fc95)
[task 2021-03-27T01:52:40.943Z] 01:52:40     INFO - PID 14973 |     #1 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:168:51 (libxul.so+0x3c1fc95)
[task 2021-03-27T01:52:40.943Z] 01:52:40     INFO - PID 14973 |     #2 mozilla::AudioCallbackDriver::Init() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:675:18 (libxul.so+0x3c1fc95)
[task 2021-03-27T01:52:40.944Z] 01:52:40     INFO - PID 14973 |     #3 mozilla::AsyncCubebTask::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:309:16 (libxul.so+0x3c1f3bb)
[task 2021-03-27T01:52:40.944Z] 01:52:40     INFO - PID 14973 |     #4 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:303:14 (libxul.so+0xbefdb0)
[task 2021-03-27T01:52:40.944Z] 01:52:40     INFO - PID 14973 |     #5 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0xbe751b)
[task 2021-03-27T01:52:40.947Z] 01:52:40     INFO - PID 14973 |     #6 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbed832)
[task 2021-03-27T01:52:40.947Z] 01:52:40     INFO - PID 14973 |     #7 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:302:20 (libxul.so+0x14f419e)
[task 2021-03-27T01:52:40.948Z] 01:52:40     INFO - PID 14973 |     #8 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:40.948Z] 01:52:40     INFO - PID 14973 |     #9 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:40.948Z] 01:52:40     INFO - PID 14973 |     #10 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:40.948Z] 01:52:40     INFO - PID 14973 |     #11 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0xbe3a08)
[task 2021-03-27T01:52:40.949Z] 01:52:40     INFO - PID 14973 |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4524b)
[task 2021-03-27T01:52:40.950Z] 01:52:40     INFO - PID 14973 |   Previous read of size 8 at 0x7b48000a6b78 by main thread:
[task 2021-03-27T01:52:40.953Z] 01:52:40     INFO - PID 14973 |     #0 get /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:391:31 (libxul.so+0x3c21250)
[task 2021-03-27T01:52:40.953Z] 01:52:40     INFO - PID 14973 |     #1 operator cubeb_stream * /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:153:62 (libxul.so+0x3c21250)
[task 2021-03-27T01:52:40.956Z] 01:52:40     INFO - PID 14973 |     #2 mozilla::AudioCallbackDriver::Shutdown() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:795:49 (libxul.so+0x3c21250)
[task 2021-03-27T01:52:40.957Z] 01:52:40     INFO - PID 14973 |     #3 mozilla::(anonymous namespace)::MediaTrackGraphShutDownRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1571:43 (libxul.so+0x3dd0a28)
[task 2021-03-27T01:52:40.957Z] 01:52:40     INFO - PID 14973 |     #4 mozilla::AutoTaskDispatcher::TaskGroupRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:227:35 (libxul.so+0xbd461b)
[task 2021-03-27T01:52:40.959Z] 01:52:40     INFO - PID 14973 |     #5 mozilla::XPCOMThreadWrapper::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:194:25 (libxul.so+0xbd3666)
[task 2021-03-27T01:52:40.960Z] 01:52:40     INFO - PID 14973 |     #6 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:470:16 (libxul.so+0xbd3552)
[task 2021-03-27T01:52:40.963Z] 01:52:40     INFO - PID 14973 |     #7 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:754:26 (libxul.so+0xbd146c)
[task 2021-03-27T01:52:40.964Z] 01:52:40     INFO - PID 14973 |     #8 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:609:15 (libxul.so+0xbcfde6)
[task 2021-03-27T01:52:40.965Z] 01:52:40     INFO - PID 14973 |     #9 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:393:36 (libxul.so+0xbd0084)
[task 2021-03-27T01:52:40.967Z] 01:52:40     INFO - PID 14973 |     #10 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:136:37 (libxul.so+0xbd640a)
[task 2021-03-27T01:52:40.970Z] 01:52:40     INFO - PID 14973 |     #11 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_4>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbd640a)
[task 2021-03-27T01:52:40.971Z] 01:52:40     INFO - PID 14973 |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1155:16 (libxul.so+0xbe7246)
[task 2021-03-27T01:52:40.971Z] 01:52:40     INFO - PID 14973 |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbed832)
[task 2021-03-27T01:52:40.972Z] 01:52:40     INFO - PID 14973 |     #14 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:847:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbe60e9)
[task 2021-03-27T01:52:40.973Z] 01:52:40     INFO - PID 14973 |     #15 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:847:3 (libxul.so+0xbe60e9)
[task 2021-03-27T01:52:40.974Z] 01:52:40     INFO - PID 14973 |     #16 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x3c271ba)
[task 2021-03-27T01:52:40.975Z] 01:52:40     INFO - PID 14973 |     #17 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:143:20 (libxul.so+0xbccd1a)
[task 2021-03-27T01:52:40.976Z] 01:52:40     INFO - PID 14973 |     #18 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:470:16 (libxul.so+0xbd3552)
[task 2021-03-27T01:52:40.977Z] 01:52:40     INFO - PID 14973 |     #19 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:754:26 (libxul.so+0xbd146c)
[task 2021-03-27T01:52:40.979Z] 01:52:40     INFO - PID 14973 |     #20 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:609:15 (libxul.so+0xbcfde6)
[task 2021-03-27T01:52:40.982Z] 01:52:40     INFO - PID 14973 |     #21 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:393:36 (libxul.so+0xbd0084)
[task 2021-03-27T01:52:40.986Z] 01:52:40     INFO - PID 14973 |     #22 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbd63a7)
[task 2021-03-27T01:52:40.987Z] 01:52:40     INFO - PID 14973 |     #23 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbd63a7)
[task 2021-03-27T01:52:40.990Z] 01:52:40     INFO - PID 14973 |     #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1155:16 (libxul.so+0xbe7246)
[task 2021-03-27T01:52:40.992Z] 01:52:40     INFO - PID 14973 |     #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbed832)
[task 2021-03-27T01:52:40.993Z] 01:52:40     INFO - PID 14973 |     #26 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14f360d)
[task 2021-03-27T01:52:40.994Z] 01:52:40     INFO - PID 14973 |     #27 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x14f40ab)
[task 2021-03-27T01:52:40.999Z] 01:52:40     INFO - PID 14973 |     #28 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:40.999Z] 01:52:40     INFO - PID 14973 |     #29 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.001Z] 01:52:40     INFO - PID 14973 |     #30 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.002Z] 01:52:40     INFO - PID 14973 |     #31 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4bbd426)
[task 2021-03-27T01:52:41.002Z] 01:52:40     INFO - PID 14973 |     #32 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:902:20 (libxul.so+0x688c5e9)
[task 2021-03-27T01:52:41.003Z] 01:52:40     INFO - PID 14973 |     #33 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x14f405d)
[task 2021-03-27T01:52:41.004Z] 01:52:40     INFO - PID 14973 |     #34 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.004Z] 01:52:40     INFO - PID 14973 |     #35 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.004Z] 01:52:41     INFO - PID 14973 |     #36 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.005Z] 01:52:41     INFO - PID 14973 |     #37 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:734:34 (libxul.so+0x688c362)
[task 2021-03-27T01:52:41.005Z] 01:52:41     INFO - PID 14973 |     #38 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68942b2)
[task 2021-03-27T01:52:41.005Z] 01:52:41     INFO - PID 14973 |     #39 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.005Z] 01:52:41     INFO - PID 14973 |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.005Z] 01:52:41     INFO - PID 14973 |   Location is heap block of size 336 at 0x7b48000a6b00 allocated by main thread:
[task 2021-03-27T01:52:41.006Z] 01:52:41     INFO - PID 14973 |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:652:5 (firefox+0x54e4c)
[task 2021-03-27T01:52:41.007Z] 01:52:41     INFO - PID 14973 |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xc9d5b)
[task 2021-03-27T01:52:41.008Z] 01:52:41     INFO - PID 14973 |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x3dc1be4)
[task 2021-03-27T01:52:41.009Z] 01:52:41     INFO - PID 14973 |     #3 mozilla::MediaTrackGraphImpl::MediaTrackGraphImpl(mozilla::MediaTrackGraph::GraphDriverType, mozilla::MediaTrackGraph::GraphRunType, int, unsigned int, void const*, mozilla::AbstractThread*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3063:17 (libxul.so+0x3dc1be4)
[task 2021-03-27T01:52:41.010Z] 01:52:41     INFO - PID 14973 |     #4 mozilla::MediaTrackGraph::GetInstance(mozilla::MediaTrackGraph::GraphDriverType, nsPIDOMWindowInner*, int, void const*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3161:17 (libxul.so+0x3dc1ecf)
[task 2021-03-27T01:52:41.011Z] 01:52:41     INFO - PID 14973 |     #5 mozilla::GetUserMediaTask::PrepareDOMStream() /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:1535:26 (libxul.so+0x3cae859)
[task 2021-03-27T01:52:41.012Z] 01:52:41     INFO - PID 14973 |     #6 applyImpl<mozilla::GetUserMediaTask, void (mozilla::GetUserMediaTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1148:12 (libxul.so+0x3ce3886)
[task 2021-03-27T01:52:41.013Z] 01:52:41     INFO - PID 14973 |     #7 apply<mozilla::GetUserMediaTask, void (mozilla::GetUserMediaTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1154:12 (libxul.so+0x3ce3886)
[task 2021-03-27T01:52:41.014Z] 01:52:41     INFO - PID 14973 |     #8 mozilla::detail::RunnableMethodImpl<mozilla::GetUserMediaTask*, void (mozilla::GetUserMediaTask::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1201:13 (libxul.so+0x3ce3886)
[task 2021-03-27T01:52:41.015Z] 01:52:41     INFO - PID 14973 |     #9 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:470:16 (libxul.so+0xbd3552)
[task 2021-03-27T01:52:41.016Z] 01:52:41     INFO - PID 14973 |     #10 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:754:26 (libxul.so+0xbd146c)
[task 2021-03-27T01:52:41.017Z] 01:52:41     INFO - PID 14973 |     #11 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:609:15 (libxul.so+0xbcfde6)
[task 2021-03-27T01:52:41.018Z] 01:52:41     INFO - PID 14973 |     #12 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:393:36 (libxul.so+0xbd0084)
[task 2021-03-27T01:52:41.019Z] 01:52:41     INFO - PID 14973 |     #13 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:133:37 (libxul.so+0xbd63a7)
[task 2021-03-27T01:52:41.020Z] 01:52:41     INFO - PID 14973 |     #14 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_3>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbd63a7)
[task 2021-03-27T01:52:41.021Z] 01:52:41     INFO - PID 14973 |     #15 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1155:16 (libxul.so+0xbe7246)
[task 2021-03-27T01:52:41.022Z] 01:52:41     INFO - PID 14973 |     #16 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbed832)
[task 2021-03-27T01:52:41.023Z] 01:52:41     INFO - PID 14973 |     #17 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14f360d)
[task 2021-03-27T01:52:41.024Z] 01:52:41     INFO - PID 14973 |     #18 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x14f40ab)
[task 2021-03-27T01:52:41.025Z] 01:52:41     INFO - PID 14973 |     #19 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.026Z] 01:52:41     INFO - PID 14973 |     #20 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.027Z] 01:52:41     INFO - PID 14973 |     #21 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.028Z] 01:52:41     INFO - PID 14973 |     #22 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4bbd426)
[task 2021-03-27T01:52:41.028Z] 01:52:41     INFO - PID 14973 |     #23 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:902:20 (libxul.so+0x688c5e9)
[task 2021-03-27T01:52:41.029Z] 01:52:41     INFO - PID 14973 |     #24 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x14f405d)
[task 2021-03-27T01:52:41.030Z] 01:52:41     INFO - PID 14973 |     #25 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.031Z] 01:52:41     INFO - PID 14973 |     #26 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.033Z] 01:52:41     INFO - PID 14973 |     #27 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.034Z] 01:52:41     INFO - PID 14973 |     #28 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:734:34 (libxul.so+0x688c362)
[task 2021-03-27T01:52:41.035Z] 01:52:41     INFO - PID 14973 |     #29 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68942b2)
[task 2021-03-27T01:52:41.036Z] 01:52:41     INFO - PID 14973 |     #30 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.038Z] 01:52:41     INFO - PID 14973 |     #31 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.039Z] 01:52:41     INFO - PID 14973 |   Thread T31 'CubebOp~tion #1' (tid=15723, running) created by main thread at:
[task 2021-03-27T01:52:41.040Z] 01:52:41     INFO - PID 14973 |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5667b)
[task 2021-03-27T01:52:41.041Z] 01:52:41     INFO - PID 14973 |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2021-03-27T01:52:41.042Z] 01:52:41     INFO - PID 14973 |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2021-03-27T01:52:41.043Z] 01:52:41     INFO - PID 14973 |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:609:18 (libxul.so+0xbe4ef8)
[task 2021-03-27T01:52:41.045Z] 01:52:41     INFO - PID 14973 |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:555:12 (libxul.so+0xbec6aa)
[task 2021-03-27T01:52:41.046Z] 01:52:41     INFO - PID 14973 |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbf4217)
[task 2021-03-27T01:52:41.047Z] 01:52:41     INFO - PID 14973 |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:160:10 (libxul.so+0xbef166)
[task 2021-03-27T01:52:41.048Z] 01:52:41     INFO - PID 14973 |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:118:17 (libxul.so+0xbef166)
[task 2021-03-27T01:52:41.049Z] 01:52:41     INFO - PID 14973 |     #8 nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:354:5 (libxul.so+0xbf06ef)
[task 2021-03-27T01:52:41.050Z] 01:52:41     INFO - PID 14973 |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0xbf0c08)
[task 2021-03-27T01:52:41.050Z] 01:52:41     INFO - PID 14973 |     #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:74:42 (libxul.so+0xbd2950)
[task 2021-03-27T01:52:41.051Z] 01:52:41     INFO - PID 14973 |     #11 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:41:14 (libxul.so+0x3c2105f)
[task 2021-03-27T01:52:41.052Z] 01:52:41     INFO - PID 14973 |     #12 Dispatch /builds/worker/checkouts/gecko/dom/media/GraphDriver.h:803:42 (libxul.so+0x3c2105f)
[task 2021-03-27T01:52:41.053Z] 01:52:41     INFO - PID 14973 |     #13 mozilla::AudioCallbackDriver::Start() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:750:14 (libxul.so+0x3c2105f)
[task 2021-03-27T01:52:41.054Z] 01:52:41     INFO - PID 14973 |     #14 mozilla::MediaTrackGraphImpl::RunInStableState(bool) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1753:15 (libxul.so+0x3dbacfa)
[task 2021-03-27T01:52:41.054Z] 01:52:41     INFO - PID 14973 |     #15 mozilla::(anonymous namespace)::MediaTrackGraphStableStateRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1641:15 (libxul.so+0x3dd10b5)
[task 2021-03-27T01:52:41.055Z] 01:52:41     INFO - PID 14973 |     #16 mozilla::CycleCollectedJSContext::ProcessStableStateQueue() /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:403:12 (libxul.so+0xad991f)
[task 2021-03-27T01:52:41.056Z] 01:52:41     INFO - PID 14973 |     #17 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:465:3 (libxul.so+0xadbaef)
[task 2021-03-27T01:52:41.056Z] 01:52:41     INFO - PID 14973 |     #18 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1462:28 (libxul.so+0x1aa469f)
[task 2021-03-27T01:52:41.057Z] 01:52:41     INFO - PID 14973 |     #19 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1192:24 (libxul.so+0xbe7878)
[task 2021-03-27T01:52:41.058Z] 01:52:41     INFO - PID 14973 |     #20 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbed832)
[task 2021-03-27T01:52:41.059Z] 01:52:41     INFO - PID 14973 |     #21 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x14f360d)
[task 2021-03-27T01:52:41.059Z] 01:52:41     INFO - PID 14973 |     #22 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x14f40ab)
[task 2021-03-27T01:52:41.060Z] 01:52:41     INFO - PID 14973 |     #23 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.061Z] 01:52:41     INFO - PID 14973 |     #24 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.061Z] 01:52:41     INFO - PID 14973 |     #25 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.062Z] 01:52:41     INFO - PID 14973 |     #26 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4bbd426)
[task 2021-03-27T01:52:41.063Z] 01:52:41     INFO - PID 14973 |     #27 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:902:20 (libxul.so+0x688c5e9)
[task 2021-03-27T01:52:41.063Z] 01:52:41     INFO - PID 14973 |     #28 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x14f405d)
[task 2021-03-27T01:52:41.064Z] 01:52:41     INFO - PID 14973 |     #29 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.065Z] 01:52:41     INFO - PID 14973 |     #30 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.065Z] 01:52:41     INFO - PID 14973 |     #31 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x147deac)
[task 2021-03-27T01:52:41.066Z] 01:52:41     INFO - PID 14973 |     #32 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:734:34 (libxul.so+0x688c362)
[task 2021-03-27T01:52:41.067Z] 01:52:41     INFO - PID 14973 |     #33 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68942b2)
[task 2021-03-27T01:52:41.068Z] 01:52:41     INFO - PID 14973 |     #34 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.068Z] 01:52:41     INFO - PID 14973 |     #35 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-03-27T01:52:41.069Z] 01:52:41     INFO - PID 14973 | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 in own
[task 2021-03-27T01:52:41.069Z] 01:52:41     INFO - PID 14973 | ==================
[task 2021-03-27T01:52:41.070Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.071Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.071Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.072Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.073Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.073Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.074Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][MessageChannel] Error: (msgtype=0x3A0165,name=PContent::Msg_FlushFOGData) Channel error: cannot send/recv
[task 2021-03-27T01:52:41.074Z] 01:52:41     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel error: cannot send/recv
[task 2021-03-27T01:52:41.220Z] 01:52:41     INFO - PID 14973 | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2021-03-27T01:52:41.990Z] 01:52:41     INFO - NoSuchWindowException on command, setting status to CRASH
[task 2021-03-27T01:52:41.993Z] 01:52:41     INFO - TEST-UNEXPECTED-CRASH | /mediacapture-streams/MediaStream-default-feature-policy.https.html | expected OK
[task 2021-03-27T01:52:41.993Z] 01:52:41     INFO - TEST-INFO took 1746ms
[task 2021-03-27T01:52:42.011Z] 01:52:42     INFO - PID 14973 | 1616809962009	Marionette	INFO	Stopped listening on port 36054
[task 2021-03-27T01:52:42.617Z] 01:52:42     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-03-27T01:52:42.619Z] 01:52:42     INFO - PID 14973 | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-03-27T01:52:52.335Z] 01:52:52     INFO - Browser exited with return code 0
[task 2021-03-27T01:52:52.336Z] 01:52:52     INFO - PROCESS LEAKS None
[task 2021-03-27T01:52:52.339Z] 01:52:52     INFO - Closing logging queue
[task 2021-03-27T01:52:52.339Z] 01:52:52     INFO - queue closed
[task 2021-03-27T01:52:52.360Z] 01:52:52     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2021-03-27T01:52:52.362Z] 01:52:52     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox --marionette about:blank -profile /tmp/tmpvfwnvaru
[task 2021-03-27T01:52:52.372Z] 01:52:52     INFO - PID 15090 | 1616809899290	Marionette	INFO	Marionette enabled
[task 2021-03-27T01:52:52.373Z] 01:52:52     INFO - PID 15090 | console.warn: SearchSettings: "get: No settings file exists, new profile?" (new NotFoundError("Could not open the file at /tmp/tmp6cx20zjd/search.json.mozlz4", (void 0)))
[task 2021-03-27T01:52:52.374Z] 01:52:52     INFO - PID 15090 | 1616809921990	Marionette	INFO	Listening on port 38036
[task 2021-03-27T01:52:52.374Z] 01:52:52     INFO - Starting runner```

---

## Comment 1 by orangefactor@bots.tld
*2021-03-29T06:39:31Z*

4 failures in 3967 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4

Platform and build breakdown:
* linux1804-64-tsan: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-03-22&endday=2021-03-28&tree=all

---

## Comment 2 by aryx.bugmail@gmx-topmail.de
*2021-03-29T10:00:41Z*

*** Bug 1701113 has been marked as a duplicate of this bug. ***

---

## Comment 3 by apehrson@mozilla.com
*2021-03-30T08:11:09Z*

This is the inverse variant of bug 1701242.

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2021-03-30T12:42:21Z*

Set release status flags based on info from the regressing bug 1683822

---

## Comment 5 by csabou@mozilla.com
*2021-04-02T04:20:56Z*

*** Bug 1702648 has been marked as a duplicate of this bug. ***

---

## Comment 6 by orangefactor@bots.tld
*2021-04-05T06:21:19Z*

17 failures in 3125 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 10
* mozilla-central: 5
* try: 1
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan: 17
  * opt: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-03-29&endday=2021-04-04&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2021-04-12T06:15:19Z*

17 failures in 3854 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 12
* mozilla-central: 3
* mozilla-beta: 2

Platform and build breakdown:
* linux1804-64-tsan: 16
  * opt: 16
* linux1804-64-shippable-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-04-05&endday=2021-04-11&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2021-04-19T06:05:00Z*

16 failures in 4255 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 4
* autoland: 11
* try: 1

Platform and build breakdown:
* linux1804-64-tsan: 16
  * opt: 16

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-04-12&endday=2021-04-18&tree=all

---

## Comment 9 by apavel@mozilla.com
*2021-04-25T13:18:33Z*

There are 26 total failures in the last 7 days on linux1804-64-tsan opt
Recent failur elog: https://treeherder.mozilla.org/logviewer?job_id=337622377&repo=autoland&lineNumber=17474
> [task 2021-04-24T16:33:46.306Z] 16:33:46     INFO - TEST-START | dom/media/webrtc/tests/mochitests/test_defaultAudioConstraints.html
[task 2021-04-24T16:33:46.730Z] 16:33:46     INFO - GECKO(2155) | TEST DEVICES: Got loopback audio: Monitor of Null Output
[task 2021-04-24T16:33:46.730Z] 16:33:46     INFO - GECKO(2155) | TEST DEVICES: Got loopback video: Dummy video device (0x0000)
[task 2021-04-24T16:33:46.886Z] 16:33:46     INFO - GECKO(2155) | Timecard created 1619282021.838231
[task 2021-04-24T16:33:46.887Z] 16:33:46     INFO - GECKO(2155) |  Timestamp   | Delta       | Event                          | File                         | Function
[task 2021-04-24T16:33:46.887Z] 16:33:46     INFO - GECKO(2155) | ======================================================================================================================
[task 2021-04-24T16:33:46.887Z] 16:33:46     INFO - GECKO(2155) |     0.000148 |    0.000148 | Constructor Completed          | PeerConnectionImpl.cpp:332   | PeerConnectionImpl
[task 2021-04-24T16:33:46.887Z] 16:33:46     INFO - GECKO(2155) |     0.001821 |    0.001673 | Initializing PC Ctx            | PeerConnectionImpl.cpp:450   | Initialize
[task 2021-04-24T16:33:46.887Z] 16:33:46     INFO - GECKO(2155) |     0.336333 |    0.334512 | Set Remote Description         | PeerConnectionImpl.cpp:1381  | SetRemoteDescription
[task 2021-04-24T16:33:46.888Z] 16:33:46     INFO - GECKO(2155) |     0.462594 |    0.126261 | Create Answer                  | PeerConnectionImpl.cpp:1243  | CreateAnswer
[task 2021-04-24T16:33:46.888Z] 16:33:46     INFO - GECKO(2155) |     0.536826 |    0.074232 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.888Z] 16:33:46     INFO - GECKO(2155) |     0.562553 |    0.025727 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.888Z] 16:33:46     INFO - GECKO(2155) |     0.571585 |    0.009032 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.889Z] 16:33:46     INFO - GECKO(2155) |     0.573189 |    0.001604 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.889Z] 16:33:46     INFO - GECKO(2155) |     0.574542 |    0.001353 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.889Z] 16:33:46     INFO - GECKO(2155) |     0.575861 |    0.001319 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.890Z] 16:33:46     INFO - GECKO(2155) |     0.577167 |    0.001306 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.890Z] 16:33:46     INFO - GECKO(2155) |     0.578501 |    0.001334 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.890Z] 16:33:46     INFO - GECKO(2155) |     0.579790 |    0.001289 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.891Z] 16:33:46     INFO - GECKO(2155) |     0.581145 |    0.001355 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.891Z] 16:33:46     INFO - GECKO(2155) |     0.582486 |    0.001341 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.891Z] 16:33:46     INFO - GECKO(2155) |     0.583787 |    0.001301 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.891Z] 16:33:46     INFO - GECKO(2155) |     0.585084 |    0.001297 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.892Z] 16:33:46     INFO - GECKO(2155) |     0.586416 |    0.001332 | Add Ice Candidate              | PeerConnectionImpl.cpp:1529  | AddIceCandidate
[task 2021-04-24T16:33:46.892Z] 16:33:46     INFO - GECKO(2155) |     0.588625 |    0.002209 | Set Local Description          | PeerConnectionImpl.cpp:1281  | SetLocalDescription
[task 2021-04-24T16:33:46.892Z] 16:33:46     INFO - GECKO(2155) |     0.616765 |    0.028140 | Ice gathering state: gathering | PeerConnectionImpl.cpp:2530  | IceGatheringStateChange
[task 2021-04-24T16:33:46.892Z] 16:33:46     INFO - GECKO(2155) |     0.645528 |    0.028763 | Ice state: checking            | PeerConnectionImpl.cpp:2474  | IceConnectionStateChange
[task 2021-04-24T16:33:46.893Z] 16:33:46     INFO - GECKO(2155) |     0.657784 |    0.012256 | Ice gathering state: complete  | PeerConnectionImpl.cpp:2533  | IceGatheringStateChange
[task 2021-04-24T16:33:46.893Z] 16:33:46     INFO - GECKO(2155) |     0.825407 |    0.167623 | Ice state: connected           | PeerConnectionImpl.cpp:2477  | IceConnectionStateChange
[task 2021-04-24T16:33:46.893Z] 16:33:46     INFO - GECKO(2155) |     5.036118 |    4.210711 | Destructor Invoked             | PeerConnectionImpl.cpp:341   | ~PeerConnectionImpl
[task 2021-04-24T16:33:46.893Z] 16:33:46     INFO - GECKO(2155) | [Child 2215: Main Thread]: I/signaling [main|PeerConnectionImpl] PeerConnectionImpl.cpp:366: ~PeerConnectionImpl: PeerConnectionImpl destructor invoked for {01fef69d-0dd0-4d07-b775-b4f452988291}
[task 2021-04-24T16:33:46.893Z] 16:33:46     INFO - GECKO(2155) | Timecard created 1619282023.863099

> [task 2021-04-24T16:33:47.493Z] 16:33:47     INFO - GECKO(2155) | ==================
[task 2021-04-24T16:33:47.493Z] 16:33:47     INFO - GECKO(2155) | WARNING: ThreadSanitizer: data race (pid=2215)
[task 2021-04-24T16:33:47.493Z] 16:33:47     INFO - GECKO(2155) |   Write of size 8 at 0x7b48001b43f8 by thread T42:
[task 2021-04-24T16:33:47.494Z] 16:33:47     INFO - GECKO(2155) |     #0 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 (libxul.so+0x3bedbe5)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #1 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:168:51 (libxul.so+0x3bedbe5)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #2 mozilla::AudioCallbackDriver::Init() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:675:18 (libxul.so+0x3bedbe5)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #3 mozilla::AsyncCubebTask::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:309:16 (libxul.so+0x3bed30b)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #4 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:303:14 (libxul.so+0xbe4570)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #5 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0xbdb431)
[task 2021-04-24T16:33:47.495Z] 16:33:47     INFO - GECKO(2155) |     #6 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.496Z] 16:33:47     INFO - GECKO(2155) |     #7 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x14ef87e)
[task 2021-04-24T16:33:47.496Z] 16:33:47     INFO - GECKO(2155) |     #8 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.497Z] 16:33:47     INFO - GECKO(2155) |     #9 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.497Z] 16:33:47     INFO - GECKO(2155) |     #10 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.497Z] 16:33:47     INFO - GECKO(2155) |     #11 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:395:10 (libxul.so+0xbd7948)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4524b)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |   Previous read of size 8 at 0x7b48001b43f8 by main thread:
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #0 get /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:391:31 (libxul.so+0x3bef1a0)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #1 operator cubeb_stream * /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:153:62 (libxul.so+0x3bef1a0)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #2 mozilla::AudioCallbackDriver::Shutdown() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:795:49 (libxul.so+0x3bef1a0)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #3 mozilla::(anonymous namespace)::MediaTrackGraphShutDownRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1571:43 (libxul.so+0x3daf6b8)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #4 mozilla::AutoTaskDispatcher::TaskGroupRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:227:35 (libxul.so+0xbc5ccb)
[task 2021-04-24T16:33:47.498Z] 16:33:47     INFO - GECKO(2155) |     #5 mozilla::XPCOMThreadWrapper::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:211:25 (libxul.so+0xbc4d16)
[task 2021-04-24T16:33:47.499Z] 16:33:47     INFO - GECKO(2155) |     #6 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:473:16 (libxul.so+0xbecf87)
[task 2021-04-24T16:33:47.499Z] 16:33:47     INFO - GECKO(2155) |     #7 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:757:26 (libxul.so+0xbca1c8)
[task 2021-04-24T16:33:47.499Z] 16:33:47     INFO - GECKO(2155) |     #8 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:612:15 (libxul.so+0xbc8932)
[task 2021-04-24T16:33:47.499Z] 16:33:47     INFO - GECKO(2155) |     #9 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:396:36 (libxul.so+0xbc8ad4)
[task 2021-04-24T16:33:47.499Z] 16:33:47     INFO - GECKO(2155) |     #10 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:138:37 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #11 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdb151)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #14 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbda079)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #15 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:3 (libxul.so+0xbda079)
[task 2021-04-24T16:33:47.501Z] 16:33:47     INFO - GECKO(2155) |     #16 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x3bf513a)
[task 2021-04-24T16:33:47.503Z] 16:33:47     INFO - GECKO(2155) |     #17 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:143:20 (libxul.so+0xbc1e9a)
[task 2021-04-24T16:33:47.503Z] 16:33:47     INFO - GECKO(2155) |     #18 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:473:16 (libxul.so+0xbecf87)
[task 2021-04-24T16:33:47.503Z] 16:33:47     INFO - GECKO(2155) |     #19 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:757:26 (libxul.so+0xbca1c8)
[task 2021-04-24T16:33:47.503Z] 16:33:47     INFO - GECKO(2155) |     #20 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:612:15 (libxul.so+0xbc8932)
[task 2021-04-24T16:33:47.504Z] 16:33:47     INFO - GECKO(2155) |     #21 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:396:36 (libxul.so+0xbc8ad4)
[task 2021-04-24T16:33:47.507Z] 16:33:47     INFO - GECKO(2155) |     #22 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:138:37 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.507Z] 16:33:47     INFO - GECKO(2155) |     #23 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.507Z] 16:33:47     INFO - GECKO(2155) |     #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdb151)
[task 2021-04-24T16:33:47.507Z] 16:33:47     INFO - GECKO(2155) |     #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.508Z] 16:33:47     INFO - GECKO(2155) |     #26 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbda079)
[task 2021-04-24T16:33:47.508Z] 16:33:47     INFO - GECKO(2155) |     #27 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:3 (libxul.so+0xbda079)
[task 2021-04-24T16:33:47.508Z] 16:33:47     INFO - GECKO(2155) |     #28 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x3bf513a)
[task 2021-04-24T16:33:47.508Z] 16:33:47     INFO - GECKO(2155) |     #29 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:143:20 (libxul.so+0xbc1e9a)
[task 2021-04-24T16:33:47.509Z] 16:33:47     INFO - GECKO(2155) |     #30 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:473:16 (libxul.so+0xbecf87)
[task 2021-04-24T16:33:47.509Z] 16:33:47     INFO - GECKO(2155) |     #31 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:757:26 (libxul.so+0xbca1c8)
[task 2021-04-24T16:33:47.509Z] 16:33:47     INFO - GECKO(2155) |     #32 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:612:15 (libxul.so+0xbc8932)
[task 2021-04-24T16:33:47.509Z] 16:33:47     INFO - GECKO(2155) |     #33 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:396:36 (libxul.so+0xbc8ad4)
[task 2021-04-24T16:33:47.510Z] 16:33:47     INFO - GECKO(2155) |     #34 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:138:37 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.510Z] 16:33:47     INFO - GECKO(2155) |     #35 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf07ea)
[task 2021-04-24T16:33:47.510Z] 16:33:47     INFO - GECKO(2155) |     #36 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdb151)
[task 2021-04-24T16:33:47.511Z] 16:33:47     INFO - GECKO(2155) |     #37 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #38 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x14eed60)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #39 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14ef78b)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #40 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #41 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #42 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #43 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b4c316)
[task 2021-04-24T16:33:47.519Z] 16:33:47     INFO - GECKO(2155) |     #44 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:906:20 (libxul.so+0x682d339)
[task 2021-04-24T16:33:47.520Z] 16:33:47     INFO - GECKO(2155) |     #45 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14ef73d)
[task 2021-04-24T16:33:47.520Z] 16:33:47     INFO - GECKO(2155) |     #46 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.520Z] 16:33:47     INFO - GECKO(2155) |     #47 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.520Z] 16:33:47     INFO - GECKO(2155) |     #48 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.520Z] 16:33:47     INFO - GECKO(2155) |     #49 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:738:34 (libxul.so+0x682d0bb)
[task 2021-04-24T16:33:47.521Z] 16:33:47     INFO - GECKO(2155) |     #50 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68350d2)
[task 2021-04-24T16:33:47.521Z] 16:33:47     INFO - GECKO(2155) |     #51 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.521Z] 16:33:47     INFO - GECKO(2155) |     #52 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.521Z] 16:33:47     INFO - GECKO(2155) |   Location is heap block of size 336 at 0x7b48001b4380 allocated by thread T65:
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:652:5 (firefox+0x54e4c)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xc9d7b)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x3d94532)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #3 mozilla::MediaTrackGraphImpl::ReevaluateInputDevice() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:971:38 (libxul.so+0x3d94532)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #4 SetRequestedInputChannelCount /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:664:11 (libxul.so+0x4179f12)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #5 mozilla::MediaEngineWebRTCMicrophoneSource::ApplySettings(mozilla::MediaEnginePrefs const&)::$_15::operator()() const::Message::Run() /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:390:31 (libxul.so+0x4179f12)
[task 2021-04-24T16:33:47.522Z] 16:33:47     INFO - GECKO(2155) |     #6 mozilla::MediaTrackGraphImpl::RunMessagesInQueue() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1145:20 (libxul.so+0x3d9599e)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #7 mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1388:3 (libxul.so+0x3d97da2)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #8 mozilla::GraphRunner::Run() /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:116:32 (libxul.so+0x3bf1a21)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0xbdb431)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #11 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x14ef87e)
[task 2021-04-24T16:33:47.523Z] 16:33:47     INFO - GECKO(2155) |     #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.524Z] 16:33:47     INFO - GECKO(2155) |     #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.524Z] 16:33:47     INFO - GECKO(2155) |     #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.524Z] 16:33:47     INFO - GECKO(2155) |     #15 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:395:10 (libxul.so+0xbd7948)
[task 2021-04-24T16:33:47.524Z] 16:33:47     INFO - GECKO(2155) |     #16 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4524b)
[task 2021-04-24T16:33:47.524Z] 16:33:47     INFO - GECKO(2155) |   Thread T42 'CubebOp~tion #1' (tid=2706, running) created by main thread at:
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5667b)
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:613:18 (libxul.so+0xbd8e6e)
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xbe0f7a)
[task 2021-04-24T16:33:47.525Z] 16:33:47     INFO - GECKO(2155) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbe89d7)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:160:10 (libxul.so+0xbe3926)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:118:17 (libxul.so+0xbe3926)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #8 nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:354:5 (libxul.so+0xbe4eaf)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0xbe53c8)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:74:42 (libxul.so+0xbc44f0)
[task 2021-04-24T16:33:47.526Z] 16:33:47     INFO - GECKO(2155) |     #11 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:41:14 (libxul.so+0x3beefaf)
[task 2021-04-24T16:33:47.527Z] 16:33:47     INFO - GECKO(2155) |     #12 Dispatch /builds/worker/checkouts/gecko/dom/media/GraphDriver.h:803:42 (libxul.so+0x3beefaf)
[task 2021-04-24T16:33:47.528Z] 16:33:47     INFO - GECKO(2155) |     #13 mozilla::AudioCallbackDriver::Start() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:750:14 (libxul.so+0x3beefaf)
[task 2021-04-24T16:33:47.528Z] 16:33:47     INFO - GECKO(2155) |     #14 mozilla::MediaTrackGraphImpl::RunInStableState(bool) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1753:15 (libxul.so+0x3d9998a)
[task 2021-04-24T16:33:47.528Z] 16:33:47     INFO - GECKO(2155) |     #15 mozilla::(anonymous namespace)::MediaTrackGraphStableStateRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1641:15 (libxul.so+0x3dafd45)
[task 2021-04-24T16:33:47.528Z] 16:33:47     INFO - GECKO(2155) |     #16 mozilla::CycleCollectedJSContext::ProcessStableStateQueue() /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:403:12 (libxul.so+0xace15f)
[task 2021-04-24T16:33:47.530Z] 16:33:47     INFO - GECKO(2155) |     #17 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:465:3 (libxul.so+0xad033f)
[task 2021-04-24T16:33:47.530Z] 16:33:47     INFO - GECKO(2155) |     #18 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1445:28 (libxul.so+0x1a630df)
[task 2021-04-24T16:33:47.530Z] 16:33:47     INFO - GECKO(2155) |     #19 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1196:24 (libxul.so+0xbdb788)
[task 2021-04-24T16:33:47.530Z] 16:33:47     INFO - GECKO(2155) |     #20 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.530Z] 16:33:47     INFO - GECKO(2155) |     #21 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x14eeced)
[task 2021-04-24T16:33:47.531Z] 16:33:47     INFO - GECKO(2155) |     #22 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14ef78b)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #23 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #24 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #25 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #26 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b4c316)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #27 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:906:20 (libxul.so+0x682d339)
[task 2021-04-24T16:33:47.532Z] 16:33:47     INFO - GECKO(2155) |     #28 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14ef73d)
[task 2021-04-24T16:33:47.534Z] 16:33:47     INFO - GECKO(2155) |     #29 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.534Z] 16:33:47     INFO - GECKO(2155) |     #30 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.534Z] 16:33:47     INFO - GECKO(2155) |     #31 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.534Z] 16:33:47     INFO - GECKO(2155) |     #32 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:738:34 (libxul.so+0x682d0bb)
[task 2021-04-24T16:33:47.535Z] 16:33:47     INFO - GECKO(2155) |     #33 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68350d2)
[task 2021-04-24T16:33:47.535Z] 16:33:47     INFO - GECKO(2155) |     #34 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.536Z] 16:33:47     INFO - GECKO(2155) |     #35 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.536Z] 16:33:47     INFO - GECKO(2155) |   Thread T65 'GraphRunner' (tid=2709, finished) created by main thread at:
[task 2021-04-24T16:33:47.536Z] 16:33:47     INFO - GECKO(2155) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5667b)
[task 2021-04-24T16:33:47.537Z] 16:33:47     INFO - GECKO(2155) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c3f3)
[task 2021-04-24T16:33:47.537Z] 16:33:47     INFO - GECKO(2155) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30d15)
[task 2021-04-24T16:33:47.539Z] 16:33:47     INFO - GECKO(2155) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:613:18 (libxul.so+0xbd8e6e)
[task 2021-04-24T16:33:47.539Z] 16:33:47     INFO - GECKO(2155) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xbe0f7a)
[task 2021-04-24T16:33:47.539Z] 16:33:47     INFO - GECKO(2155) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbe89d7)
[task 2021-04-24T16:33:47.539Z] 16:33:47     INFO - GECKO(2155) |     #6 NS_NewNamedThread<12> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0x3bf11b1)
[task 2021-04-24T16:33:47.539Z] 16:33:47     INFO - GECKO(2155) |     #7 mozilla::GraphRunner::Create(mozilla::MediaTrackGraphImpl*) /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:37:7 (libxul.so+0x3bf11b1)
[task 2021-04-24T16:33:47.541Z] 16:33:47     INFO - GECKO(2155) |     #8 mozilla::MediaTrackGraphImpl::MediaTrackGraphImpl(mozilla::MediaTrackGraph::GraphDriverType, mozilla::MediaTrackGraph::GraphRunType, int, unsigned int, void const*, nsISerialEventTarget*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3025:26 (libxul.so+0x3da038e)
[task 2021-04-24T16:33:47.541Z] 16:33:47     INFO - GECKO(2155) |     #9 mozilla::MediaTrackGraph::GetInstance(mozilla::MediaTrackGraph::GraphDriverType, nsPIDOMWindowInner*, int, void const*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3157:17 (libxul.so+0x3da0b5f)
[task 2021-04-24T16:33:47.541Z] 16:33:47     INFO - GECKO(2155) |     #10 mozilla::GetUserMediaStreamTask::PrepareDOMStream() /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:1532:26 (libxul.so+0x3c7d810)
[task 2021-04-24T16:33:47.541Z] 16:33:47     INFO - GECKO(2155) |     #11 applyImpl<mozilla::GetUserMediaStreamTask, void (mozilla::GetUserMediaStreamTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1148:12 (libxul.so+0x3cb2676)
[task 2021-04-24T16:33:47.542Z] 16:33:47     INFO - GECKO(2155) |     #12 apply<mozilla::GetUserMediaStreamTask, void (mozilla::GetUserMediaStreamTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1154:12 (libxul.so+0x3cb2676)
[task 2021-04-24T16:33:47.543Z] 16:33:47     INFO - GECKO(2155) |     #13 mozilla::detail::RunnableMethodImpl<mozilla::GetUserMediaStreamTask*, void (mozilla::GetUserMediaStreamTask::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1201:13 (libxul.so+0x3cb2676)
[task 2021-04-24T16:33:47.543Z] 16:33:47     INFO - GECKO(2155) |     #14 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:473:16 (libxul.so+0xbecf87)
[task 2021-04-24T16:33:47.543Z] 16:33:47     INFO - GECKO(2155) |     #15 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:757:26 (libxul.so+0xbca1c8)
[task 2021-04-24T16:33:47.543Z] 16:33:47     INFO - GECKO(2155) |     #16 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:612:15 (libxul.so+0xbc8932)
[task 2021-04-24T16:33:47.543Z] 16:33:47     INFO - GECKO(2155) |     #17 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:396:36 (libxul.so+0xbc8ad4)
[task 2021-04-24T16:33:47.545Z] 16:33:47     INFO - GECKO(2155) |     #18 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:135:37 (libxul.so+0xbf0787)
[task 2021-04-24T16:33:47.545Z] 16:33:47     INFO - GECKO(2155) |     #19 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf0787)
[task 2021-04-24T16:33:47.545Z] 16:33:47     INFO - GECKO(2155) |     #20 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdb151)
[task 2021-04-24T16:33:47.545Z] 16:33:47     INFO - GECKO(2155) |     #21 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe2102)
[task 2021-04-24T16:33:47.546Z] 16:33:47     INFO - GECKO(2155) |     #22 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x14eeced)
[task 2021-04-24T16:33:47.546Z] 16:33:47     INFO - GECKO(2155) |     #23 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14ef78b)
[task 2021-04-24T16:33:47.546Z] 16:33:47     INFO - GECKO(2155) |     #24 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.547Z] 16:33:47     INFO - GECKO(2155) |     #25 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.547Z] 16:33:47     INFO - GECKO(2155) |     #26 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.547Z] 16:33:47     INFO - GECKO(2155) |     #27 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b4c316)
[task 2021-04-24T16:33:47.548Z] 16:33:47     INFO - GECKO(2155) |     #28 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:906:20 (libxul.so+0x682d339)
[task 2021-04-24T16:33:47.548Z] 16:33:47     INFO - GECKO(2155) |     #29 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14ef73d)
[task 2021-04-24T16:33:47.549Z] 16:33:47     INFO - GECKO(2155) |     #30 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.549Z] 16:33:47     INFO - GECKO(2155) |     #31 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.549Z] 16:33:47     INFO - GECKO(2155) |     #32 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x1479abc)
[task 2021-04-24T16:33:47.550Z] 16:33:47     INFO - GECKO(2155) |     #33 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:738:34 (libxul.so+0x682d0bb)
[task 2021-04-24T16:33:47.550Z] 16:33:47     INFO - GECKO(2155) |     #34 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x68350d2)
[task 2021-04-24T16:33:47.550Z] 16:33:47     INFO - GECKO(2155) |     #35 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.551Z] 16:33:47     INFO - GECKO(2155) |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:309:18 (firefox+0xc78f1)
[task 2021-04-24T16:33:47.552Z] 16:33:47     INFO - GECKO(2155) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 in own
[task 2021-04-24T16:33:47.552Z] 16:33:47     INFO - GECKO(2155) | ==================
[task 2021-04-24T16:33:47.741Z] 16:33:47    ERROR - GECKO(2155) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2021-04-24T16:33:48.341Z] 16:33:48     INFO - GECKO(2155) | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-04-24T16:33:48.341Z] 16:33:48     INFO - GECKO(2155) | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-04-24T16:33:48.720Z] 16:33:48     INFO - GECKO(2155) | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-04-24T16:33:48.720Z] 16:33:48     INFO - GECKO(2155) | ###!!! [Parent][RunMessage] Error: Channel closing: too late to send/recv, messages will be lost
[task 2021-04-24T16:33:49.844Z] 16:33:49     INFO - GECKO(2155) | 1619282029839	Marionette	TRACE	Received observer notification xpcom-will-shutdown
[task 2021-04-24T16:33:49.845Z] 16:33:49     INFO - GECKO(2155) | 1619282029840	Marionette	INFO	Stopped listening on port 2828
[task 2021-04-24T16:33:49.845Z] 16:33:49     INFO - GECKO(2155) | 1619282029841	Marionette	DEBUG	Marionette stopped listening
[task 2021-04-24T16:33:53.219Z] 16:33:53     INFO - TEST-INFO | Main app process: exit 0

Paul, please take a look.

---

## Comment 10 by orangefactor@bots.tld
*2021-04-26T06:03:56Z*

26 failures in 3224 pushes (0.008 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 14
* mozilla-central: 12

Platform and build breakdown:
* linux1804-64-tsan: 26
  * opt: 26

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-04-19&endday=2021-04-25&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2021-05-03T06:01:37Z*

20 failures in 3706 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 13
* mozilla-central: 4
* try: 3

Platform and build breakdown:
* linux1804-64-tsan: 20
  * opt: 20

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-04-26&endday=2021-05-02&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2021-05-10T06:02:03Z*

31 failures in 3279 pushes (0.009 failures/push) were associated with this bug in the last 7 days.

This is the #45 most frequent failure this week.

** This failure happened more than 30 times this week! Resolving this bug is a high priority. **

** Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled. ** 

Repository breakdown:
* autoland: 21
* try: 1
* mozilla-central: 9

Platform and build breakdown:
* linux1804-64-tsan: 31
  * opt: 31

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-05-03&endday=2021-05-09&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2021-05-24T06:00:45Z*

22 failures in 3061 pushes (0.007 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 19
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan: 22
  * opt: 22

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-05-17&endday=2021-05-23&tree=all

---

## Comment 14 by ncsoregi@mozilla.com
*2021-05-31T02:37:56Z*

**Update:**

There have been *38 failures* within the last *7 days*, all of them on Linux 18.04 x64 tsan opt.

*Recent failure log:* https://treeherder.mozilla.org/logviewer?job_id=341220705&repo=autoland&lineNumber=22274

```
[task 2021-05-30T16:30:46.297Z] 16:30:46     INFO - GECKO(2662) | ==================
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) | WARNING: ThreadSanitizer: data race (pid=2773)
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) |   Write of size 8 at 0x7b48001a1978 by thread T35:
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) |     #0 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 (libxul.so+0x3c2a3bc)
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) |     #1 own /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:168:51 (libxul.so+0x3c2a3bc)
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) |     #2 mozilla::AudioCallbackDriver::Init() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:675:18 (libxul.so+0x3c2a3bc)
[task 2021-05-30T16:30:46.307Z] 16:30:46     INFO - GECKO(2662) |     #3 mozilla::AsyncCubebTask::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:309:16 (libxul.so+0x3c29abb)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #4 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:303:14 (libxul.so+0xbe94f0)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #5 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0xbe005f)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #6 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #7 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x14b264e)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #8 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #9 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #10 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #11 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:395:10 (libxul.so+0xbdc708)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44c06)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |   Previous read of size 8 at 0x7b48001a1978 by main thread:
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #0 get /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:391:31 (libxul.so+0x3c2ba64)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #1 operator cubeb_stream * /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:153:62 (libxul.so+0x3c2ba64)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #2 mozilla::AudioCallbackDriver::Shutdown() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:795:49 (libxul.so+0x3c2ba64)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #3 mozilla::(anonymous namespace)::MediaTrackGraphShutDownRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1561:43 (libxul.so+0x3dee7b4)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #4 mozilla::AutoTaskDispatcher::TaskGroupRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:227:35 (libxul.so+0xbcacfb)
[task 2021-05-30T16:30:46.313Z] 16:30:46     INFO - GECKO(2662) |     #5 mozilla::XPCOMThreadWrapper::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:211:25 (libxul.so+0xbc9d2c)
[task 2021-05-30T16:30:46.314Z] 16:30:46     INFO - GECKO(2662) |     #6 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:482:16 (libxul.so+0xbf20d7)
[task 2021-05-30T16:30:46.314Z] 16:30:46     INFO - GECKO(2662) |     #7 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:766:26 (libxul.so+0xbcf19a)
[task 2021-05-30T16:30:46.315Z] 16:30:46     INFO - GECKO(2662) |     #8 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xbcd922)
[task 2021-05-30T16:30:46.316Z] 16:30:46     INFO - GECKO(2662) |     #9 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:405:36 (libxul.so+0xbcdac4)
[task 2021-05-30T16:30:46.316Z] 16:30:46     INFO - GECKO(2662) |     #10 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:141:37 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.317Z] 16:30:46     INFO - GECKO(2662) |     #11 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.317Z] 16:30:46     INFO - GECKO(2662) |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdfd80)
[task 2021-05-30T16:30:46.318Z] 16:30:46     INFO - GECKO(2662) |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.319Z] 16:30:46     INFO - GECKO(2662) |     #14 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.319Z] 16:30:46     INFO - GECKO(2662) |     #15 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:3 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.319Z] 16:30:46     INFO - GECKO(2662) |     #16 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x3c31a1a)
[task 2021-05-30T16:30:46.320Z] 16:30:46     INFO - GECKO(2662) |     #17 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:143:20 (libxul.so+0xbc6e7f)
[task 2021-05-30T16:30:46.320Z] 16:30:46     INFO - GECKO(2662) |     #18 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:482:16 (libxul.so+0xbf20d7)
[task 2021-05-30T16:30:46.321Z] 16:30:46     INFO - GECKO(2662) |     #19 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:766:26 (libxul.so+0xbcf19a)
[task 2021-05-30T16:30:46.322Z] 16:30:46     INFO - GECKO(2662) |     #20 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xbcd922)
[task 2021-05-30T16:30:46.322Z] 16:30:46     INFO - GECKO(2662) |     #21 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:405:36 (libxul.so+0xbcdac4)
[task 2021-05-30T16:30:46.323Z] 16:30:46     INFO - GECKO(2662) |     #22 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:141:37 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.323Z] 16:30:46     INFO - GECKO(2662) |     #23 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.324Z] 16:30:46     INFO - GECKO(2662) |     #24 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdfd80)
[task 2021-05-30T16:30:46.324Z] 16:30:46     INFO - GECKO(2662) |     #25 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.325Z] 16:30:46     INFO - GECKO(2662) |     #26 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.325Z] 16:30:46     INFO - GECKO(2662) |     #27 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:3 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.326Z] 16:30:46     INFO - GECKO(2662) |     #28 mozilla::MediaTrackGraphShutdownThreadRunnable::Run() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:85:14 (libxul.so+0x3c31a1a)
[task 2021-05-30T16:30:46.326Z] 16:30:46     INFO - GECKO(2662) |     #29 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:143:20 (libxul.so+0xbc6e7f)
[task 2021-05-30T16:30:46.327Z] 16:30:46     INFO - GECKO(2662) |     #30 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:482:16 (libxul.so+0xbf20d7)
[task 2021-05-30T16:30:46.327Z] 16:30:46     INFO - GECKO(2662) |     #31 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:766:26 (libxul.so+0xbcf19a)
[task 2021-05-30T16:30:46.328Z] 16:30:46     INFO - GECKO(2662) |     #32 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xbcd922)
[task 2021-05-30T16:30:46.328Z] 16:30:46     INFO - GECKO(2662) |     #33 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:405:36 (libxul.so+0xbcdac4)
[task 2021-05-30T16:30:46.329Z] 16:30:46     INFO - GECKO(2662) |     #34 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:141:37 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.329Z] 16:30:46     INFO - GECKO(2662) |     #35 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf602a)
[task 2021-05-30T16:30:46.330Z] 16:30:46     INFO - GECKO(2662) |     #36 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdfd80)
[task 2021-05-30T16:30:46.330Z] 16:30:46     INFO - GECKO(2662) |     #37 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.331Z] 16:30:46     INFO - GECKO(2662) |     #38 SpinEventLoopUntil<mozilla::ProcessFailureBehavior::ReportToCaller, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:22)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:93:25 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.331Z] 16:30:46     INFO - GECKO(2662) |     #39 nsThread::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:851:3 (libxul.so+0xbdece9)
[task 2021-05-30T16:30:46.332Z] 16:30:46     INFO - GECKO(2662) |     #40 nsThreadPool::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:402:17 (libxul.so+0xbea654)
[task 2021-05-30T16:30:46.332Z] 16:30:46     INFO - GECKO(2662) |     #41 non-virtual thunk to nsThreadPool::Shutdown() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0xbea6e9)
[task 2021-05-30T16:30:46.333Z] 16:30:46     INFO - GECKO(2662) |     #42 applyImpl<nsIThreadPool, nsresult (nsIThreadPool::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1150:12 (libxul.so+0xbcb9f6)
[task 2021-05-30T16:30:46.333Z] 16:30:46     INFO - GECKO(2662) |     #43 apply<nsIThreadPool, nsresult (nsIThreadPool::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1156:12 (libxul.so+0xbcb9f6)
[task 2021-05-30T16:30:46.334Z] 16:30:46     INFO - GECKO(2662) |     #44 mozilla::detail::RunnableMethodImpl<nsCOMPtr<nsIThreadPool>, nsresult (nsIThreadPool::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1203:13 (libxul.so+0xbcb9f6)
[task 2021-05-30T16:30:46.334Z] 16:30:46     INFO - GECKO(2662) |     #45 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:482:16 (libxul.so+0xbf20d7)
[task 2021-05-30T16:30:46.335Z] 16:30:46     INFO - GECKO(2662) |     #46 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:766:26 (libxul.so+0xbcf19a)
[task 2021-05-30T16:30:46.335Z] 16:30:46     INFO - GECKO(2662) |     #47 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xbcd922)
[task 2021-05-30T16:30:46.336Z] 16:30:46     INFO - GECKO(2662) |     #48 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:405:36 (libxul.so+0xbcdac4)
[task 2021-05-30T16:30:46.336Z] 16:30:46     INFO - GECKO(2662) |     #49 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:138:37 (libxul.so+0xbf5fc7)
[task 2021-05-30T16:30:46.337Z] 16:30:46     INFO - GECKO(2662) |     #50 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf5fc7)
[task 2021-05-30T16:30:46.337Z] 16:30:46     INFO - GECKO(2662) |     #51 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdfd80)
[task 2021-05-30T16:30:46.341Z] 16:30:46     INFO - GECKO(2662) |     #52 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.342Z] 16:30:46     INFO - GECKO(2662) |     #53 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x14b1abd)
[task 2021-05-30T16:30:46.342Z] 16:30:46     INFO - GECKO(2662) |     #54 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14b255b)
[task 2021-05-30T16:30:46.343Z] 16:30:46     INFO - GECKO(2662) |     #55 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.343Z] 16:30:46     INFO - GECKO(2662) |     #56 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.344Z] 16:30:46     INFO - GECKO(2662) |     #57 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.345Z] 16:30:46     INFO - GECKO(2662) |     #58 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b8a326)
[task 2021-05-30T16:30:46.345Z] 16:30:46     INFO - GECKO(2662) |     #59 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:911:20 (libxul.so+0x6a312d9)
[task 2021-05-30T16:30:46.346Z] 16:30:46     INFO - GECKO(2662) |     #60 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14b250d)
[task 2021-05-30T16:30:46.346Z] 16:30:46     INFO - GECKO(2662) |     #61 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.347Z] 16:30:46     INFO - GECKO(2662) |     #62 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.347Z] 16:30:46     INFO - GECKO(2662) |     #63 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.347Z] 16:30:46     INFO - GECKO(2662) |     #64 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:743:34 (libxul.so+0x6a31059)
[task 2021-05-30T16:30:46.348Z] 16:30:46     INFO - GECKO(2662) |     #65 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6a390a2)
[task 2021-05-30T16:30:46.348Z] 16:30:46     INFO - GECKO(2662) |     #66 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xca371)
[task 2021-05-30T16:30:46.349Z] 16:30:46     INFO - GECKO(2662) |     #67 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:313:18 (firefox+0xca371)
[task 2021-05-30T16:30:46.349Z] 16:30:46     INFO - GECKO(2662) |   Location is heap block of size 336 at 0x7b48001a1900 allocated by thread T51:
[task 2021-05-30T16:30:46.350Z] 16:30:46     INFO - GECKO(2662) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:651:5 (firefox+0x55fbb)
[task 2021-05-30T16:30:46.350Z] 16:30:46     INFO - GECKO(2662) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xcc7eb)
[task 2021-05-30T16:30:46.351Z] 16:30:46     INFO - GECKO(2662) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x3dd31b2)
[task 2021-05-30T16:30:46.351Z] 16:30:46     INFO - GECKO(2662) |     #3 mozilla::MediaTrackGraphImpl::ReevaluateInputDevice() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:961:38 (libxul.so+0x3dd31b2)
[task 2021-05-30T16:30:46.352Z] 16:30:46     INFO - GECKO(2662) |     #4 SetRequestedInputChannelCount /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:663:11 (libxul.so+0x41c1702)
[task 2021-05-30T16:30:46.352Z] 16:30:46     INFO - GECKO(2662) |     #5 mozilla::MediaEngineWebRTCMicrophoneSource::ApplySettings(mozilla::MediaEnginePrefs const&)::$_15::operator()() const::Message::Run() /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineWebRTCAudio.cpp:390:31 (libxul.so+0x41c1702)
[task 2021-05-30T16:30:46.353Z] 16:30:46     INFO - GECKO(2662) |     #6 mozilla::MediaTrackGraphImpl::RunMessagesInQueue() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1135:20 (libxul.so+0x3dd45ce)
[task 2021-05-30T16:30:46.353Z] 16:30:46     INFO - GECKO(2662) |     #7 mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1378:3 (libxul.so+0x3dd6a32)
[task 2021-05-30T16:30:46.354Z] 16:30:46     INFO - GECKO(2662) |     #8 mozilla::GraphRunner::Run() /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:116:32 (libxul.so+0x3c2e472)
[task 2021-05-30T16:30:46.355Z] 16:30:46     INFO - GECKO(2662) |     #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1153:16 (libxul.so+0xbe005f)
[task 2021-05-30T16:30:46.355Z] 16:30:46     INFO - GECKO(2662) |     #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.356Z] 16:30:46     INFO - GECKO(2662) |     #11 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x14b264e)
[task 2021-05-30T16:30:46.356Z] 16:30:46     INFO - GECKO(2662) |     #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.357Z] 16:30:46     INFO - GECKO(2662) |     #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.357Z] 16:30:46     INFO - GECKO(2662) |     #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.358Z] 16:30:46     INFO - GECKO(2662) |     #15 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:395:10 (libxul.so+0xbdc708)
[task 2021-05-30T16:30:46.358Z] 16:30:46     INFO - GECKO(2662) |     #16 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44c06)
[task 2021-05-30T16:30:46.359Z] 16:30:46     INFO - GECKO(2662) |   Thread T35 'CubebOp~tion #1' (tid=3301, running) created by main thread at:
[task 2021-05-30T16:30:46.359Z] 16:30:46     INFO - GECKO(2662) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:965:3 (firefox+0x577eb)
[task 2021-05-30T16:30:46.360Z] 16:30:46     INFO - GECKO(2662) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3be33)
[task 2021-05-30T16:30:46.360Z] 16:30:46     INFO - GECKO(2662) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30915)
[task 2021-05-30T16:30:46.362Z] 16:30:46     INFO - GECKO(2662) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:613:18 (libxul.so+0xbdda72)
[task 2021-05-30T16:30:46.363Z] 16:30:46     INFO - GECKO(2662) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xbe5b2a)
[task 2021-05-30T16:30:46.363Z] 16:30:46     INFO - GECKO(2662) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbed954)
[task 2021-05-30T16:30:46.364Z] 16:30:46     INFO - GECKO(2662) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:160:10 (libxul.so+0xbe88cc)
[task 2021-05-30T16:30:46.364Z] 16:30:46     INFO - GECKO(2662) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:118:17 (libxul.so+0xbe88cc)
[task 2021-05-30T16:30:46.365Z] 16:30:46     INFO - GECKO(2662) |     #8 nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:354:5 (libxul.so+0xbe9e2f)
[task 2021-05-30T16:30:46.365Z] 16:30:46     INFO - GECKO(2662) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0xbea358)
[task 2021-05-30T16:30:46.366Z] 16:30:46     INFO - GECKO(2662) |     #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:74:42 (libxul.so+0xbc94d0)
[task 2021-05-30T16:30:46.366Z] 16:30:46     INFO - GECKO(2662) |     #11 Dispatch /builds/worker/workspace/obj-build/dist/include/nsIEventTarget.h:41:14 (libxul.so+0x3c2b7b7)
[task 2021-05-30T16:30:46.367Z] 16:30:46     INFO - GECKO(2662) |     #12 Dispatch /builds/worker/checkouts/gecko/dom/media/GraphDriver.h:803:42 (libxul.so+0x3c2b7b7)
[task 2021-05-30T16:30:46.367Z] 16:30:46     INFO - GECKO(2662) |     #13 mozilla::AudioCallbackDriver::Start() /builds/worker/checkouts/gecko/dom/media/GraphDriver.cpp:750:14 (libxul.so+0x3c2b7b7)
[task 2021-05-30T16:30:46.367Z] 16:30:46     INFO - GECKO(2662) |     #14 mozilla::MediaTrackGraphImpl::RunInStableState(bool) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1743:15 (libxul.so+0x3dd8614)
[task 2021-05-30T16:30:46.368Z] 16:30:46     INFO - GECKO(2662) |     #15 mozilla::(anonymous namespace)::MediaTrackGraphStableStateRunnable::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1631:15 (libxul.so+0x3deee15)
[task 2021-05-30T16:30:46.368Z] 16:30:46     INFO - GECKO(2662) |     #16 mozilla::CycleCollectedJSContext::ProcessStableStateQueue() /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:403:12 (libxul.so+0xad41ce)
[task 2021-05-30T16:30:46.369Z] 16:30:46     INFO - GECKO(2662) |     #17 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:465:3 (libxul.so+0xad648f)
[task 2021-05-30T16:30:46.370Z] 16:30:46     INFO - GECKO(2662) |     #18 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1472:28 (libxul.so+0x1a7fd0f)
[task 2021-05-30T16:30:46.373Z] 16:30:46     INFO - GECKO(2662) |     #19 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1196:24 (libxul.so+0xbe036d)
[task 2021-05-30T16:30:46.374Z] 16:30:46     INFO - GECKO(2662) |     #20 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.374Z] 16:30:46     INFO - GECKO(2662) |     #21 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x14b1abd)
[task 2021-05-30T16:30:46.375Z] 16:30:46     INFO - GECKO(2662) |     #22 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14b255b)
[task 2021-05-30T16:30:46.375Z] 16:30:46     INFO - GECKO(2662) |     #23 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.376Z] 16:30:46     INFO - GECKO(2662) |     #24 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.376Z] 16:30:46     INFO - GECKO(2662) |     #25 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.376Z] 16:30:46     INFO - GECKO(2662) |     #26 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b8a326)
[task 2021-05-30T16:30:46.377Z] 16:30:46     INFO - GECKO(2662) |     #27 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:911:20 (libxul.so+0x6a312d9)
[task 2021-05-30T16:30:46.377Z] 16:30:46     INFO - GECKO(2662) |     #28 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14b250d)
[task 2021-05-30T16:30:46.378Z] 16:30:46     INFO - GECKO(2662) |     #29 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.380Z] 16:30:46     INFO - GECKO(2662) |     #30 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.380Z] 16:30:46     INFO - GECKO(2662) |     #31 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.381Z] 16:30:46     INFO - GECKO(2662) |     #32 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:743:34 (libxul.so+0x6a31059)
[task 2021-05-30T16:30:46.382Z] 16:30:46     INFO - GECKO(2662) |     #33 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6a390a2)
[task 2021-05-30T16:30:46.383Z] 16:30:46     INFO - GECKO(2662) |     #34 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xca371)
[task 2021-05-30T16:30:46.383Z] 16:30:46     INFO - GECKO(2662) |     #35 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:313:18 (firefox+0xca371)
[task 2021-05-30T16:30:46.383Z] 16:30:46     INFO - GECKO(2662) |   Thread T51 'GraphRunner' (tid=3304, finished) created by main thread at:
[task 2021-05-30T16:30:46.384Z] 16:30:46     INFO - GECKO(2662) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:965:3 (firefox+0x577eb)
[task 2021-05-30T16:30:46.384Z] 16:30:46     INFO - GECKO(2662) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3be33)
[task 2021-05-30T16:30:46.385Z] 16:30:46     INFO - GECKO(2662) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30915)
[task 2021-05-30T16:30:46.385Z] 16:30:46     INFO - GECKO(2662) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:613:18 (libxul.so+0xbdda72)
[task 2021-05-30T16:30:46.386Z] 16:30:46     INFO - GECKO(2662) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xbe5b2a)
[task 2021-05-30T16:30:46.386Z] 16:30:46     INFO - GECKO(2662) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:169:57 (libxul.so+0xbed954)
[task 2021-05-30T16:30:46.387Z] 16:30:46     INFO - GECKO(2662) |     #6 NS_NewNamedThread<12> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:85:10 (libxul.so+0x3c2dbe1)
[task 2021-05-30T16:30:46.387Z] 16:30:46     INFO - GECKO(2662) |     #7 mozilla::GraphRunner::Create(mozilla::MediaTrackGraphImpl*) /builds/worker/checkouts/gecko/dom/media/GraphRunner.cpp:37:7 (libxul.so+0x3c2dbe1)
[task 2021-05-30T16:30:46.388Z] 16:30:46     INFO - GECKO(2662) |     #8 mozilla::MediaTrackGraphImpl::MediaTrackGraphImpl(mozilla::MediaTrackGraph::GraphDriverType, mozilla::MediaTrackGraph::GraphRunType, int, unsigned int, void const*, nsISerialEventTarget*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3015:26 (libxul.so+0x3ddf3da)
[task 2021-05-30T16:30:46.388Z] 16:30:46     INFO - GECKO(2662) |     #9 mozilla::MediaTrackGraph::GetInstance(mozilla::MediaTrackGraph::GraphDriverType, nsPIDOMWindowInner*, int, void const*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3147:17 (libxul.so+0x3ddfbce)
[task 2021-05-30T16:30:46.389Z] 16:30:46     INFO - GECKO(2662) |     #10 mozilla::GetUserMediaStreamTask::PrepareDOMStream() /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:1523:26 (libxul.so+0x3cba69e)
[task 2021-05-30T16:30:46.389Z] 16:30:46     INFO - GECKO(2662) |     #11 applyImpl<mozilla::GetUserMediaStreamTask, void (mozilla::GetUserMediaStreamTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1150:12 (libxul.so+0x3ceeec6)
[task 2021-05-30T16:30:46.390Z] 16:30:46     INFO - GECKO(2662) |     #12 apply<mozilla::GetUserMediaStreamTask, void (mozilla::GetUserMediaStreamTask::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1156:12 (libxul.so+0x3ceeec6)
[task 2021-05-30T16:30:46.390Z] 16:30:46     INFO - GECKO(2662) |     #13 mozilla::detail::RunnableMethodImpl<mozilla::GetUserMediaStreamTask*, void (mozilla::GetUserMediaStreamTask::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1203:13 (libxul.so+0x3ceeec6)
[task 2021-05-30T16:30:46.391Z] 16:30:46     INFO - GECKO(2662) |     #14 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:482:16 (libxul.so+0xbf20d7)
[task 2021-05-30T16:30:46.392Z] 16:30:46     INFO - GECKO(2662) |     #15 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:766:26 (libxul.so+0xbcf19a)
[task 2021-05-30T16:30:46.392Z] 16:30:46     INFO - GECKO(2662) |     #16 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:621:15 (libxul.so+0xbcd922)
[task 2021-05-30T16:30:46.393Z] 16:30:46     INFO - GECKO(2662) |     #17 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:405:36 (libxul.so+0xbcdac4)
[task 2021-05-30T16:30:46.394Z] 16:30:46     INFO - GECKO(2662) |     #18 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:138:37 (libxul.so+0xbf5fc7)
[task 2021-05-30T16:30:46.394Z] 16:30:46     INFO - GECKO(2662) |     #19 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:534:5 (libxul.so+0xbf5fc7)
[task 2021-05-30T16:30:46.395Z] 16:30:46     INFO - GECKO(2662) |     #20 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0xbdfd80)
[task 2021-05-30T16:30:46.395Z] 16:30:46     INFO - GECKO(2662) |     #21 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:548:10 (libxul.so+0xbe6ca2)
[task 2021-05-30T16:30:46.396Z] 16:30:46     INFO - GECKO(2662) |     #22 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x14b1abd)
[task 2021-05-30T16:30:46.397Z] 16:30:46     INFO - GECKO(2662) |     #23 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x14b255b)
[task 2021-05-30T16:30:46.398Z] 16:30:46     INFO - GECKO(2662) |     #24 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.398Z] 16:30:46     INFO - GECKO(2662) |     #25 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.399Z] 16:30:46     INFO - GECKO(2662) |     #26 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.399Z] 16:30:46     INFO - GECKO(2662) |     #27 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x4b8a326)
[task 2021-05-30T16:30:46.400Z] 16:30:46     INFO - GECKO(2662) |     #28 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:911:20 (libxul.so+0x6a312d9)
[task 2021-05-30T16:30:46.400Z] 16:30:46     INFO - GECKO(2662) |     #29 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x14b250d)
[task 2021-05-30T16:30:46.401Z] 16:30:46     INFO - GECKO(2662) |     #30 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:335:10 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.401Z] 16:30:46     INFO - GECKO(2662) |     #31 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:328:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.402Z] 16:30:46     INFO - GECKO(2662) |     #32 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:310:3 (libxul.so+0x143bbbc)
[task 2021-05-30T16:30:46.402Z] 16:30:46     INFO - GECKO(2662) |     #33 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:743:34 (libxul.so+0x6a31059)
[task 2021-05-30T16:30:46.403Z] 16:30:46     INFO - GECKO(2662) |     #34 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6a390a2)
[task 2021-05-30T16:30:46.403Z] 16:30:46     INFO - GECKO(2662) |     #35 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox+0xca371)
[task 2021-05-30T16:30:46.404Z] 16:30:46     INFO - GECKO(2662) |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:313:18 (firefox+0xca371)
[task 2021-05-30T16:30:46.404Z] 16:30:46     INFO - GECKO(2662) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/nsAutoRef.h:478:16 in own
[task 2021-05-30T16:30:46.405Z] 16:30:46     INFO - GECKO(2662) | ==================

---

## Comment 15 by orangefactor@bots.tld
*2021-05-31T06:09:45Z*

38 failures in 2908 pushes (0.013 failures/push) were associated with this bug in the last 7 days.

This is the #27 most frequent failure this week.

** This failure happened more than 30 times this week! Resolving this bug is a high priority. **

** Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled. ** 

Repository breakdown:
* mozilla-central: 7
* autoland: 31

Platform and build breakdown:
* linux1804-64-tsan: 38
  * opt: 38

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-05-24&endday=2021-05-30&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2021-06-07T06:01:43Z*

26 failures in 3065 pushes (0.008 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 16
* mozilla-central: 10

Platform and build breakdown:
* linux1804-64-tsan: 26
  * opt: 26

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-05-31&endday=2021-06-06&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2021-06-14T06:00:55Z*

18 failures in 3502 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 15
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan: 18
  * opt: 18

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-06-07&endday=2021-06-13&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2021-06-21T06:10:32Z*

13 failures in 2888 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 5

Platform and build breakdown:
* linux1804-64-tsan: 13
  * opt: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-06-14&endday=2021-06-20&tree=all

---

## Comment 19 by docfaraday@gmail.com
*2021-06-25T16:22:18Z*

Bumping priority; this and bug 1701242 are the same thing (just different manifestations), and between the two of them the failure rate is pretty significant.

---

## Comment 20 by docfaraday@gmail.com
*2021-06-25T16:31:29Z*

Seems to me that we might want to move this:

https://searchfox.org/mozilla-central/rev/fc95c6ad297d9d257f05599d01741503f3f57326/dom/media/GraphDriver.cpp#795

To Stop, here:

https://searchfox.org/mozilla-central/rev/fc95c6ad297d9d257f05599d01741503f3f57326/dom/media/GraphDriver.cpp#771-772

---

## Comment 21 by docfaraday@gmail.com
*2021-06-25T18:34:47Z*

Seems to help:

https://treeherder.mozilla.org/jobs?repo=try&revision=a987da7e0988467622bb141b248431d4ebf1c9b3

Retriggering some more to be sure.

---

## Comment 22 by docfaraday@gmail.com
*2021-06-25T18:42:02Z*

Some more complete try pushes:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=66793f2dbab6c6946d490efb661482a1611b43fd
https://treeherder.mozilla.org/#/jobs?repo=try&revision=9536593325cd2348b13712155d9cead93d846d0e

---

## Comment 23 by docfaraday@gmail.com
*2021-06-25T19:08:56Z*

Created attachment 9229028
Bug 1701383: Move the deregistration of the device changed callback to mInitShutdownThread. r?padenot

---

## Comment 24 by docfaraday@gmail.com
*2021-06-25T20:23:14Z*

Seeing some hangs in crashtest in that try push, looking into it.

Base rev: https://treeherder.mozilla.org/jobs?repo=try&revision=bd2224f4908e8cd029c24f85d5399ca7fa0f148a
Modified: https://treeherder.mozilla.org/jobs?repo=try&revision=e879281b658086e7e890f9976ffad17cfbef6d54

Edit: Seems to happen on the base revision too.

---

## Comment 25 by orangefactor@bots.tld
*2021-06-28T06:12:42Z*

28 failures in 3115 pushes (0.009 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 19
* mozilla-central: 9

Platform and build breakdown:
* linux1804-64-tsan: 28
  * opt: 28

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-06-21&endday=2021-06-27&tree=all

---

## Comment 26 by orangefactor@bots.tld
*2021-07-05T06:06:04Z*

10 failures in 723 pushes (0.014 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 10
  * opt: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-06-28&endday=2021-07-04&tree=all

---

## Comment 27 by pulsebot@bmo.tld
*2021-07-06T14:15:17Z*

Pushed by bcampen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1be8159477cb
Move the deregistration of the device changed callback to mInitShutdownThread. r=padenot

---

## Comment 28 by apavel@mozilla.com
*2021-07-06T21:47:30Z*

https://hg.mozilla.org/mozilla-central/rev/1be8159477cb

---

## Comment 29 by release-mgmt-account-bot@mozilla.tld
*2021-07-06T22:16:36Z*

Since the status are different for nightly and release, what's the status for beta?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#missing_beta_status.py).

---

## Comment 30 by orangefactor@bots.tld
*2021-07-12T06:03:23Z*

14 failures in 2387 pushes (0.006 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* try: 5
* mozilla-central: 3

Platform and build breakdown:
* linux1804-64-tsan: 12
  * opt: 12
* linux1804-64: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-07-05&endday=2021-07-11&tree=all

---

## Comment 31 by orangefactor@bots.tld
*2021-07-26T06:23:26Z*

1 failures in 2940 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1701383&startday=2021-07-19&endday=2021-07-25&tree=all

---
