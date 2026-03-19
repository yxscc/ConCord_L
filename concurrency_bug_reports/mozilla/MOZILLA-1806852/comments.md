# Comments for MOZILLA-1806852

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-21T15:30:59Z*

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=400333109&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/GpHuPZ72Qa-j9woc6Ujh5g/runs/0/artifacts/public/logs/live_backing.log

---
```
Starting this in cubeb given the stack, but feel free to move as needed.
```

---

## Comment 1 by dveditz@mozilla.com
*2022-12-21T22:22:06Z*

Here's the log. There was another new audio race in bug 1806857. A possibly related cause?
```
[task 2022-12-21T05:45:19.922Z] 05:45:19     INFO - GECKO(5400) | ==================
[task 2022-12-21T05:45:19.923Z] 05:45:19     INFO - GECKO(5400) | WARNING: ThreadSanitizer: data race (pid=5400)
[task 2022-12-21T05:45:19.925Z] 05:45:19     INFO - GECKO(5400) |   Read of size 8 at 0x7b4400664820 by main thread (mutexes: write M0):
[task 2022-12-21T05:45:19.926Z] 05:45:19     INFO - GECKO(5400) |     #0 PR_GetThreadName /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:1744:20 (libnspr4.so+0x4bd7b) (BuildId: 59c597fb5e2a6441b89c5683c3f3a0da1a96bcec)
[task 2022-12-21T05:45:19.927Z] 05:45:19     INFO - GECKO(5400) |     #1 ThreadsReporter::CollectReports(nsIHandleReportCallback*, nsISupports*, bool) /builds/worker/checkouts/gecko/xpcom/base/nsMemoryReporterManager.cpp:1465:21 (libxul.so+0x40f8f1a) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.929Z] 05:45:19     INFO - GECKO(5400) |     #2 operator() /builds/worker/checkouts/gecko/xpcom/base/nsMemoryReporterManager.cpp:1917:19 (libxul.so+0x40fea51) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.934Z] 05:45:19     INFO - GECKO(5400) |     #3 mozilla::detail::RunnableFunction<nsMemoryReporterManager::DispatchReporter(nsIMemoryReporter*, bool, nsIHandleReportCallback*, nsISupports*, bool)::$_1>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x40fea51)
[task 2022-12-21T05:45:19.934Z] 05:45:19     INFO - GECKO(5400) |     #4 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:539:16 (libxul.so+0x41ba57f) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.935Z] 05:45:19     INFO - GECKO(5400) |     #5 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:852:26 (libxul.so+0x41b395d) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.935Z] 05:45:19     INFO - GECKO(5400) |     #6 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:684:15 (libxul.so+0x41b1ed6) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.935Z] 05:45:19     INFO - GECKO(5400) |     #7 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:462:36 (libxul.so+0x41b22b0) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.936Z] 05:45:19     INFO - GECKO(5400) |     #8 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:188:37 (libxul.so+0x41bcf37) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.936Z] 05:45:19     INFO - GECKO(5400) |     #9 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_2>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x41bcf37)
[task 2022-12-21T05:45:19.936Z] 05:45:19     INFO - GECKO(5400) |     #10 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1209:16 (libxul.so+0x41d3853) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.937Z] 05:45:19     INFO - GECKO(5400) |     #11 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:476:10 (libxul.so+0x41da566) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.937Z] 05:45:19     INFO - GECKO(5400) |     #12 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x4eb190b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.938Z] 05:45:19     INFO - GECKO(5400) |     #13 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4dcb677) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.938Z] 05:45:19     INFO - GECKO(5400) |     #14 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4dcb677)
[task 2022-12-21T05:45:19.938Z] 05:45:19     INFO - GECKO(5400) |     #15 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4dcb677)
[task 2022-12-21T05:45:19.939Z] 05:45:19     INFO - GECKO(5400) |     #16 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:150:27 (libxul.so+0x9006096) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.940Z] 05:45:19     INFO - GECKO(5400) |     #17 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0xb9b8833) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.941Z] 05:45:19     INFO - GECKO(5400) |     #18 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5784:22 (libxul.so+0xbb1ec51) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.942Z] 05:45:19     INFO - GECKO(5400) |     #19 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5977:8 (libxul.so+0xbb1f7d1) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.943Z] 05:45:19     INFO - GECKO(5400) |     #20 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6033:21 (libxul.so+0xbb1febc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.943Z] 05:45:19     INFO - GECKO(5400) |     #21 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbb2cd32) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.945Z] 05:45:19     INFO - GECKO(5400) |     #22 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134a49) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:19.945Z] 05:45:19     INFO - GECKO(5400) |     #23 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:430:16 (firefox-bin+0x134a49)
[task 2022-12-21T05:45:19.946Z] 05:45:19     INFO - GECKO(5400) |   Previous write of size 8 at 0x7b4400664820 by thread T109:
[task 2022-12-21T05:45:19.946Z] 05:45:19     INFO - GECKO(5400) |     #0 PR_SetCurrentThreadName /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:1668:18 (libnspr4.so+0x4bc80) (BuildId: 59c597fb5e2a6441b89c5683c3f3a0da1a96bcec)
[task 2022-12-21T05:45:19.947Z] 05:45:19     INFO - GECKO(5400) |     #1 NS_SetCurrentThreadName(char const*) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:485:3 (libxul.so+0x41cc04b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.948Z] 05:45:19     INFO - GECKO(5400) |     #2 mozilla::profiler::ThreadRegistry::Register(mozilla::profiler::ThreadRegistration::OnThreadRef) /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:6314:5 (libxul.so+0xb49edc8) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.949Z] 05:45:19     INFO - GECKO(5400) |     #3 mozilla::profiler::ThreadRegistration::ThreadRegistration(char const*, void const*) /builds/worker/checkouts/gecko/tools/profiler/core/ProfilerThreadRegistration.cpp:49:3 (libxul.so+0xb49ec8b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.949Z] 05:45:19     INFO - GECKO(5400) |     #4 mozilla::profiler::ThreadRegistration::RegisterThread(char const*, void const*) /builds/worker/checkouts/gecko/tools/profiler/core/ProfilerThreadRegistration.cpp:139:32 (libxul.so+0xb4a02be) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.953Z] 05:45:19     INFO - GECKO(5400) |     #5 profiler_register_thread(char const*, void*) /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:6303:10 (libxul.so+0xb4837d7) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.953Z] 05:45:19     INFO - GECKO(5400) |     #6 operator() /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:169:7 (libxul.so+0x7947ccc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.953Z] 05:45:19     INFO - GECKO(5400) |     #7 mozilla::(anonymous namespace)::StartAudioIPCServer()::$_6::__invoke(char const*) /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:168:40 (libxul.so+0x7947ccc)
[task 2022-12-21T05:45:19.953Z] 05:45:19     INFO - GECKO(5400) |     #8 audioipc2_server::register_thread::h6fd33c23481f39e2 /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:62:9 (libxul.so+0xce3a390) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.953Z] 05:45:19     INFO - GECKO(5400) |     #9 audioipc2_server::init_threads::_$u7b$$u7b$closure$u7d$$u7d$::h778b13df21ccc089 /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:82:13 (libxul.so+0xce3b35e) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.954Z] 05:45:19     INFO - GECKO(5400) |     #10 audioipc2::ipccore::EventLoopThread::new::_$u7b$$u7b$closure$u7d$$u7d$::hfbb6aa0108061323 /builds/worker/checkouts/gecko/third_party/rust/audioipc2/src/ipccore.rs:700:13 (libxul.so+0xce3b35e)
[task 2022-12-21T05:45:19.956Z] 05:45:19     INFO - GECKO(5400) |     #11 std::sys_common::backtrace::__rust_begin_short_backtrace::h9d61c2e493bc84ec /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:121:18 (libxul.so+0xce3b35e)
[task 2022-12-21T05:45:19.957Z] 05:45:19     INFO - GECKO(5400) |     #12 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h1da2e78d0f265993 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:551:17 (libxul.so+0xce3b266) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.959Z] 05:45:19     INFO - GECKO(5400) |     #13 _$LT$core..panic..unwind_safe..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h7ce2b7c8bcde117d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/panic/unwind_safe.rs:271:9 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.960Z] 05:45:19     INFO - GECKO(5400) |     #14 std::panicking::try::do_call::hb8a363defc3eb830 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:483:40 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.964Z] 05:45:19     INFO - GECKO(5400) |     #15 std::panicking::try::hbf04fe87fcd81404 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:447:19 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.964Z] 05:45:19     INFO - GECKO(5400) |     #16 std::panic::catch_unwind::h992dd70985f3bfc2 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:137:14 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.964Z] 05:45:19     INFO - GECKO(5400) |     #17 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::hc4701de907e99e70 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:550:30 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.965Z] 05:45:19     INFO - GECKO(5400) |     #18 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h057df602ab91ee6c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:251:5 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.965Z] 05:45:19     INFO - GECKO(5400) |     #19 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hc2d5f3823deec00d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1987:9 (libxul.so+0xd84f5b1) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.966Z] 05:45:19     INFO - GECKO(5400) |     #20 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h426aafeea450abdc /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1987:9 (libxul.so+0xd84f5b1)
[task 2022-12-21T05:45:19.967Z] 05:45:19     INFO - GECKO(5400) |     #21 std::sys::unix::thread::Thread::new::thread_start::hdf2325b58a577791 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:108:17 (libxul.so+0xd84f5b1)
[task 2022-12-21T05:45:19.967Z] 05:45:19     INFO - GECKO(5400) |   Location is heap block of size 280 at 0x7b44006647c0 allocated by thread T109:
[task 2022-12-21T05:45:19.968Z] 05:45:19     INFO - GECKO(5400) |     #0 calloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:687:5 (firefox-bin+0xb2677) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:19.969Z] 05:45:19     INFO - GECKO(5400) |     #1 PR_Calloc /builds/worker/checkouts/gecko/nsprpub/pr/src/malloc/prmem.c:458:43 (libnspr4.so+0x1c62b) (BuildId: 59c597fb5e2a6441b89c5683c3f3a0da1a96bcec)
[task 2022-12-21T05:45:19.969Z] 05:45:19     INFO - GECKO(5400) |     #2 pt_AttachThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:274:13 (libnspr4.so+0x47a57) (BuildId: 59c597fb5e2a6441b89c5683c3f3a0da1a96bcec)
[task 2022-12-21T05:45:19.971Z] 05:45:19     INFO - GECKO(5400) |     #3 PR_GetCurrentThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:642:17 (libnspr4.so+0x47a57)
[task 2022-12-21T05:45:19.971Z] 05:45:19     INFO - GECKO(5400) |     #4 PR_GetThreadPrivate /builds/worker/checkouts/gecko/nsprpub/pr/src/threads/prtpd.c:205:22 (libnspr4.so+0x4db85) (BuildId: 59c597fb5e2a6441b89c5683c3f3a0da1a96bcec)
[task 2022-12-21T05:45:19.972Z] 05:45:19     INFO - GECKO(5400) |     #5 nsThreadManager::GetCurrentThread() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:491:16 (libxul.so+0x41d1aeb) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.972Z] 05:45:19     INFO - GECKO(5400) |     #6 NS_GetCurrentThread() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:494:33 (libxul.so+0x41da2a8) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.973Z] 05:45:19     INFO - GECKO(5400) |     #7 mozilla::profiler::ThreadRegistry::Register(mozilla::profiler::ThreadRegistration::OnThreadRef) /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:6313:11 (libxul.so+0xb49edb8) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.974Z] 05:45:19     INFO - GECKO(5400) |     #8 mozilla::profiler::ThreadRegistration::ThreadRegistration(char const*, void const*) /builds/worker/checkouts/gecko/tools/profiler/core/ProfilerThreadRegistration.cpp:49:3 (libxul.so+0xb49ec8b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.974Z] 05:45:19     INFO - GECKO(5400) |     #9 mozilla::profiler::ThreadRegistration::RegisterThread(char const*, void const*) /builds/worker/checkouts/gecko/tools/profiler/core/ProfilerThreadRegistration.cpp:139:32 (libxul.so+0xb4a02be) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.975Z] 05:45:19     INFO - GECKO(5400) |     #10 profiler_register_thread(char const*, void*) /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:6303:10 (libxul.so+0xb4837d7) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.976Z] 05:45:19     INFO - GECKO(5400) |     #11 operator() /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:169:7 (libxul.so+0x7947ccc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.977Z] 05:45:19     INFO - GECKO(5400) |     #12 mozilla::(anonymous namespace)::StartAudioIPCServer()::$_6::__invoke(char const*) /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:168:40 (libxul.so+0x7947ccc)
[task 2022-12-21T05:45:19.978Z] 05:45:19     INFO - GECKO(5400) |     #13 audioipc2_server::register_thread::h6fd33c23481f39e2 /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:62:9 (libxul.so+0xce3a390) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.978Z] 05:45:19     INFO - GECKO(5400) |     #14 audioipc2_server::init_threads::_$u7b$$u7b$closure$u7d$$u7d$::h778b13df21ccc089 /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:82:13 (libxul.so+0xce3b35e) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.979Z] 05:45:19     INFO - GECKO(5400) |     #15 audioipc2::ipccore::EventLoopThread::new::_$u7b$$u7b$closure$u7d$$u7d$::hfbb6aa0108061323 /builds/worker/checkouts/gecko/third_party/rust/audioipc2/src/ipccore.rs:700:13 (libxul.so+0xce3b35e)
[task 2022-12-21T05:45:19.980Z] 05:45:19     INFO - GECKO(5400) |     #16 std::sys_common::backtrace::__rust_begin_short_backtrace::h9d61c2e493bc84ec /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:121:18 (libxul.so+0xce3b35e)
[task 2022-12-21T05:45:19.981Z] 05:45:19     INFO - GECKO(5400) |     #17 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::h1da2e78d0f265993 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:551:17 (libxul.so+0xce3b266) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.982Z] 05:45:19     INFO - GECKO(5400) |     #18 _$LT$core..panic..unwind_safe..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h7ce2b7c8bcde117d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/panic/unwind_safe.rs:271:9 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.983Z] 05:45:19     INFO - GECKO(5400) |     #19 std::panicking::try::do_call::hb8a363defc3eb830 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:483:40 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.985Z] 05:45:19     INFO - GECKO(5400) |     #20 std::panicking::try::hbf04fe87fcd81404 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:447:19 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.986Z] 05:45:19     INFO - GECKO(5400) |     #21 std::panic::catch_unwind::h992dd70985f3bfc2 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:137:14 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.987Z] 05:45:19     INFO - GECKO(5400) |     #22 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::hc4701de907e99e70 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:550:30 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.988Z] 05:45:19     INFO - GECKO(5400) |     #23 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h057df602ab91ee6c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:251:5 (libxul.so+0xce3b266)
[task 2022-12-21T05:45:19.989Z] 05:45:19     INFO - GECKO(5400) |     #24 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hc2d5f3823deec00d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1987:9 (libxul.so+0xd84f5b1) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.990Z] 05:45:19     INFO - GECKO(5400) |     #25 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h426aafeea450abdc /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1987:9 (libxul.so+0xd84f5b1)
[task 2022-12-21T05:45:19.991Z] 05:45:19     INFO - GECKO(5400) |     #26 std::sys::unix::thread::Thread::new::thread_start::hdf2325b58a577791 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:108:17 (libxul.so+0xd84f5b1)
[task 2022-12-21T05:45:19.992Z] 05:45:19     INFO - GECKO(5400) |   Mutex M0 (0x7b0c0000b430) created at:
[task 2022-12-21T05:45:19.993Z] 05:45:19     INFO - GECKO(5400) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1316:3 (firefox-bin+0xb53af) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:19.994Z] 05:45:19     INFO - GECKO(5400) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox-bin+0x1a0292) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:19.995Z] 05:45:19     INFO - GECKO(5400) |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:46:12 (libxul.so+0x41ce82b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:19.996Z] 05:45:19     INFO - GECKO(5400) |     #3 ThreadListMutex /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:316:11 (libxul.so+0x41ce82b)
[task 2022-12-21T05:45:19.998Z] 05:45:19     INFO - GECKO(5400) |     #4 nsThread::AddToThreadList() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:330:32 (libxul.so+0x41ce82b)
[task 2022-12-21T05:45:19.999Z] 05:45:19     INFO - GECKO(5400) |     #5 nsThread::InitCommon() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:537:3 (libxul.so+0x41cf4ea) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.000Z] 05:45:20     INFO - GECKO(5400) |     #6 nsThread::InitCurrentThread() /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:641:3 (libxul.so+0x41d09ca) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.002Z] 05:45:20     INFO - GECKO(5400) |     #7 nsThreadManager::Init() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:304:30 (libxul.so+0x41d7798) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.003Z] 05:45:20     INFO - GECKO(5400) |     #8 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:304:31 (libxul.so+0x4213533) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.004Z] 05:45:20     INFO - GECKO(5400) |     #9 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:2077:8 (libxul.so+0xbb13813) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.006Z] 05:45:20     INFO - GECKO(5400) |     #10 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5973:22 (libxul.so+0xbb1f7bb) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.007Z] 05:45:20     INFO - GECKO(5400) |     #11 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6033:21 (libxul.so+0xbb1febc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.008Z] 05:45:20     INFO - GECKO(5400) |     #12 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbb2cd32) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.009Z] 05:45:20     INFO - GECKO(5400) |     #13 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134a49) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:20.010Z] 05:45:20     INFO - GECKO(5400) |     #14 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:430:16 (firefox-bin+0x134a49)
[task 2022-12-21T05:45:20.011Z] 05:45:20     INFO - GECKO(5400) |   Thread T109 'AudioIP~ion RPC' (tid=5577, running) created by main thread at:
[task 2022-12-21T05:45:20.011Z] 05:45:20     INFO - GECKO(5400) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox-bin+0xb3bdd) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:20.012Z] 05:45:20     INFO - GECKO(5400) |     #1 std::sys::unix::thread::Thread::new::h78b7a37d42dc5169 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:87:19 (libxul.so+0xd84f26a) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.013Z] 05:45:20     INFO - GECKO(5400) |     #2 std::thread::Builder::spawn_unchecked_::h6cdfdf9be8838bec /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:585:17 (libxul.so+0xce398e1) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.014Z] 05:45:20     INFO - GECKO(5400) |     #3 std::thread::Builder::spawn_unchecked::h4cbb38f90cd2ba53 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:479:32 (libxul.so+0xce398e1)
[task 2022-12-21T05:45:20.015Z] 05:45:20     INFO - GECKO(5400) |     #4 std::thread::Builder::spawn::h3f30ee688947f258 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:411:18 (libxul.so+0xce398e1)
[task 2022-12-21T05:45:20.016Z] 05:45:20     INFO - GECKO(5400) |     #5 audioipc2::ipccore::EventLoopThread::new::hbb3c3cccab8ef5c5 /builds/worker/checkouts/gecko/third_party/rust/audioipc2/src/ipccore.rs:698:22 (libxul.so+0xce398e1)
[task 2022-12-21T05:45:20.017Z] 05:45:20     INFO - GECKO(5400) |     #6 audioipc2_server::init_threads::h216195972d062a3a /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:120:36 (libxul.so+0xce398e1)
[task 2022-12-21T05:45:20.019Z] 05:45:20     INFO - GECKO(5400) |     #7 audioipc2_server_start /builds/worker/checkouts/gecko/third_party/rust/audioipc2-server/src/lib.rs:168:11 (libxul.so+0xce398e1)
[task 2022-12-21T05:45:20.020Z] 05:45:20     INFO - GECKO(5400) |     #8 StartAudioIPCServer /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:173:21 (libxul.so+0x7945a68) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.021Z] 05:45:20     INFO - GECKO(5400) |     #9 mozilla::CubebUtils::CreateAudioIPCConnectionUnlocked() /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:467:10 (libxul.so+0x7945a68)
[task 2022-12-21T05:45:20.022Z] 05:45:20     INFO - GECKO(5400) |     #10 mozilla::CubebUtils::CreateAudioIPCConnection() /builds/worker/checkouts/gecko/dom/media/CubebUtils.cpp:502:10 (libxul.so+0x7945e51) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.023Z] 05:45:20     INFO - GECKO(5400) |     #11 mozilla::dom::ContentParent::RecvCreateAudioIPCConnection(std::function<void (mozilla::dom::FileDescOrError const&)>&&) /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:5284:23 (libxul.so+0x883268e) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.027Z] 05:45:20     INFO - GECKO(5400) |     #12 mozilla::dom::PContentParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentParent.cpp:8500:81 (libxul.so+0x89a6c47) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.027Z] 05:45:20     INFO - GECKO(5400) |     #13 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1756:25 (libxul.so+0x4ead5bc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.027Z] 05:45:20     INFO - GECKO(5400) |     #14 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1681:9 (libxul.so+0x4eab947) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.035Z] 05:45:20     INFO - GECKO(5400) |     #15 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1481:3 (libxul.so+0x4eac02b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.037Z] 05:45:20     INFO - GECKO(5400) |     #16 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1579:14 (libxul.so+0x4eacbce) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.039Z] 05:45:20     INFO - GECKO(5400) |     #17 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:539:16 (libxul.so+0x41ba57f) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.041Z] 05:45:20     INFO - GECKO(5400) |     #18 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:852:26 (libxul.so+0x41b395d) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.042Z] 05:45:20     INFO - GECKO(5400) |     #19 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:684:15 (libxul.so+0x41b1ed6) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.044Z] 05:45:20     INFO - GECKO(5400) |     #20 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:462:36 (libxul.so+0x41b22b0) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.045Z] 05:45:20     INFO - GECKO(5400) |     #21 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:188:37 (libxul.so+0x41bcf37) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.047Z] 05:45:20     INFO - GECKO(5400) |     #22 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_2>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x41bcf37)
[task 2022-12-21T05:45:20.049Z] 05:45:20     INFO - GECKO(5400) |     #23 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1209:16 (libxul.so+0x41d3853) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.050Z] 05:45:20     INFO - GECKO(5400) |     #24 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:476:10 (libxul.so+0x41da566) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.052Z] 05:45:20     INFO - GECKO(5400) |     #25 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x4eb190b) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.053Z] 05:45:20     INFO - GECKO(5400) |     #26 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4dcb677) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.055Z] 05:45:20     INFO - GECKO(5400) |     #27 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4dcb677)
[task 2022-12-21T05:45:20.057Z] 05:45:20     INFO - GECKO(5400) |     #28 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4dcb677)
[task 2022-12-21T05:45:20.058Z] 05:45:20     INFO - GECKO(5400) |     #29 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:150:27 (libxul.so+0x9006096) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.060Z] 05:45:20     INFO - GECKO(5400) |     #30 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0xb9b8833) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.062Z] 05:45:20     INFO - GECKO(5400) |     #31 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5784:22 (libxul.so+0xbb1ec51) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.063Z] 05:45:20     INFO - GECKO(5400) |     #32 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5977:8 (libxul.so+0xbb1f7d1) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.064Z] 05:45:20     INFO - GECKO(5400) |     #33 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6033:21 (libxul.so+0xbb1febc) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.065Z] 05:45:20     INFO - GECKO(5400) |     #34 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbb2cd32) (BuildId: 3beb7f51fb6d7fd973a0c667af5a8df9ad11bd4a)
[task 2022-12-21T05:45:20.066Z] 05:45:20     INFO - GECKO(5400) |     #35 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134a49) (BuildId: 09370078020f4bb9c47235466dabe4584396c9ed)
[task 2022-12-21T05:45:20.067Z] 05:45:20     INFO - GECKO(5400) |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:430:16 (firefox-bin+0x134a49)
[task 2022-12-21T05:45:20.068Z] 05:45:20     INFO - GECKO(5400) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:1744:20 in PR_GetThreadName
[task 2022-12-21T05:45:20.069Z] 05:45:20     INFO - GECKO(5400) | ==================
```

---

## Comment 2 by continuation@gmail.com
*2022-12-22T16:41:55Z*

*** Bug 1806935 has been marked as a duplicate of this bug. ***

---

## Comment 3 by continuation@gmail.com
*2022-12-22T16:43:43Z*

I'm not sure if this is due to the audio code somehow doing something weird with how it calls PR_SetCurrentThreadName, ThreadsReporter doing something racey, or maybe PR_GetThreadName/PR_SetCurrentThreadName being racey. The ThreadsReporter is rather old so I'm not sure why it would start showing up now.

---

## Comment 4 by ryanvm@gmail.com
*2023-04-21T19:13:08Z*

This is nearly permafail on Beta right now (see bug 1808343 where they're getting classified to). Any chance we can bump the priority here, Matthew?

---

## Comment 5 by continuation@gmail.com
*2023-04-21T20:54:43Z*

The threads reporter is something in XPCOM. I'm not sure why this was in cubeb.

---

## Comment 6 by continuation@gmail.com
*2023-04-21T21:01:34Z*

Ah, it isn't just the ThreadsReporter. ThreadsReporter::CollectReports() is racing with mozilla::profiler::ThreadRegistry::Register()

---

## Comment 7 by continuation@gmail.com
*2023-04-21T21:10:21Z*

The ThreadsReporter is doing `PR_GetThreadName(thread->GetPRThread())`. Maybe it should be doing `thread->GetThreadName()` instead? A comment says that is threadsafe.

---

## Comment 8 by continuation@gmail.com
*2023-04-21T21:41:41Z*

Created attachment 9329760
Bug 1806852 - Use nsThread::GetThreadName in the threads memory reporter.

---

## Comment 9 by continuation@gmail.com
*2023-04-21T21:42:35Z*

It looks like that should do the trick. GetThreadName() does not call into NSPR, so there won't be a race. It gets the name from nsThread, and there's a lock. The profiler calls  NS_SetCurrentThreadName(), which calls into the right setter method on nsThread. I hacked up my build a bit (as the ThreadsReporter does not run the name code by default on MacOS due to not being able to get the size) and threads seemed to still have names.

---

## Comment 10 by continuation@gmail.com
*2023-04-21T21:48:40Z*

It looks like the other callers of PR_GetThreadName() are all calling it on the same thread so that should be fine. Assuming we only call nsThread::ProcessNextEvent() on the same thread...

---

## Comment 11 by continuation@gmail.com
*2023-04-21T22:03:04Z*

Comment on attachment 9329760
Bug 1806852 - Use nsThread::GetThreadName in the threads memory reporter.

### Beta/Release Uplift Approval Request
* **User impact if declined**: Slight chance of memory corruption when running the memory reporter. Probably not exploitable. My main motivation here is that this should fix a high frequency failure on beta (bug 1808343).
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: This makes us use a safer API. Nothing depends on this data actually being correct.
* **String changes made/needed**: none
* **Is Android affected?**: Yes

---

## Comment 12 by continuation@gmail.com
*2023-04-21T22:03:51Z*

I queued this for landing, but it hasn't actually landed yet. You might want to wait until it merges to m-c to beta approve it, but I figured I'd put it up for approval ASAP because the whole reason to do this is to fix a beta failure...

---

## Comment 13 by ryanvm@gmail.com
*2023-04-22T00:08:05Z*

Thanks much for the patch! I threw a *lot* of retriggers at this on autoland and it appears to working!

---

## Comment 14 by ryanvm@gmail.com
*2023-04-22T15:45:32Z*

https://hg.mozilla.org/mozilla-central/rev/ed8a95bb7446

---

## Comment 15 by ryanvm@gmail.com
*2023-04-22T20:33:09Z*

Comment on attachment 9329760
Bug 1806852 - Use nsThread::GetThreadName in the threads memory reporter.

Approved for 113.0b7.

---

## Comment 16 by ryanvm@gmail.com
*2023-04-22T20:35:19Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/628c803d4e80

---
