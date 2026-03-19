# Comments for MOZILLA-1829504

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-04-22T21:27:06Z*

**Filed by:** nfay [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=413419948&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ZY8W0_MKTZOcPru9AxGJYw/runs/0/artifacts/public/logs/live_backing.log
**Reftest URL:** https://hg.mozilla.org/mozilla-central/raw-file/tip/layout/tools/reftest/reftest-analyzer.xhtml#logurl=https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ZY8W0_MKTZOcPru9AxGJYw/runs/0/artifacts/public/logs/live_backing.log&only_show_unexpected=1

---
```
[task 2023-04-22T19:17:01.018Z] 19:17:01     INFO - TEST-START | /fenced-frame/embedder-require-corp.https.html
[task 2023-04-22T19:17:01.027Z] 19:17:01     INFO - Run 0/10
[task 2023-04-22T19:17:01.504Z] 19:17:01     INFO - PID 9432 | JavaScript error: , line 0: uncaught exception: Object
[task 2023-04-22T19:17:01.851Z] 19:17:01     INFO - PID 9432 | ### XPCOM_MEM_BLOAT_LOG defined -- logging bloat/leaks to C:\Users\task_168218760304400\AppData\Local\Temp\tmpq0mogebt\runtests_leaks_2008_tab_pid1568.log
[task 2023-04-22T19:17:01.864Z] 19:17:01     INFO - PID 9432 | [1568, Main Thread] WARNING: XPCOM_MEM_BLOAT_LOG is set, disabling native allocations.: file /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:345
[task 2023-04-22T19:17:01.875Z] 19:17:01     INFO - PID 9432 | [Child 1568, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.877Z] 19:17:01     INFO - PID 9432 | ### XPCOM_MEM_BLOAT_LOG defined -- logging bloat/leaks to C:\Users\task_168218760304400\AppData\Local\Temp\tmpq0mogebt\runtests_leaks_2008_tab_pid9912.log
[task 2023-04-22T19:17:01.878Z] 19:17:01     INFO - PID 9432 | [9912, Main Thread] WARNING: XPCOM_MEM_BLOAT_LOG is set, disabling native allocations.: file /builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp:345
[task 2023-04-22T19:17:01.889Z] 19:17:01     INFO - PID 9432 | [Child 9912, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.905Z] 19:17:01     INFO - PID 9432 | [Child 1568, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.905Z] 19:17:01     INFO - PID 9432 | [Child 1568, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.916Z] 19:17:01     INFO - PID 9432 | [Child 1568, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.922Z] 19:17:01     INFO - PID 9432 | [Child 9912, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.924Z] 19:17:01     INFO - PID 9432 | [Child 9912, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:01.936Z] 19:17:01     INFO - PID 9432 | [Child 9912, Main Thread] WARNING: NS_ENSURE_SUCCESS(rv, rv) failed with result 0x80004005 (NS_ERROR_FAILURE): file /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:475
[task 2023-04-22T19:17:06.555Z] 19:17:06     INFO - PID 9432 | [Child 1320, Main Thread] WARNING: IPC message 'PContent::Msg_CleanupPendingLoadState' discarded: actor cannot send: file /builds/worker/checkouts/gecko/ipc/glue/ProtocolUtils.cpp:504
[task 2023-04-22T19:17:06.572Z] 19:17:06     INFO - PID 9432 | [Child 1320, Main Thread] WARNING: Extra shutdown CC: 'i < NORMAL_SHUTDOWN_COLLECTIONS', file /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:3426
[task 2023-04-22T19:17:06.575Z] 19:17:06     INFO - PID 9432 | [Child 1320, Main Thread] WARNING: NS_ENSURE_TRUE(InitStaticMembers()) failed: file /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h:129
[task 2023-04-22T19:17:06.583Z] 19:17:06     INFO - PID 9432 | [Child 1320, Main Thread] WARNING: NS_ENSURE_TRUE(Preferences::InitStaticMembers()) failed: file /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:4688
[task 2023-04-22T19:17:16.301Z] 19:17:16     INFO - PID 9432 | [Child 6040, Main Thread] WARNING: IPC message 'PSessionStore::Msg_SessionStoreUpdate' discarded: actor cannot send: file /builds/worker/checkouts/gecko/ipc/glue/ProtocolUtils.cpp:504
[task 2023-04-22T19:17:27.019Z] 19:17:27     INFO - PID 9432 | [WARN  rkv::backend::impl_safe::environment] `load_ratio()` is irrelevant for this storage backend.
[task 2023-04-22T19:17:27.036Z] 19:17:27     INFO - PID 9432 | console.error: (new Error("Polling for changes failed: Unexpected content-type \"text/plain;charset=US-ASCII\".", "resource://services-settings/remote-settings.sys.mjs", 324))
[task 2023-04-22T19:18:07.517Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.517Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.517Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.517Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.533Z] 19:18:07     INFO - PID 9432 | [GPU 4144, Main Thread] WARNING: Shutting down GPU process early due to a crash!: file /builds/worker/checkouts/gecko/gfx/ipc/GPUParent.cpp:665
[task 2023-04-22T19:18:07.533Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.533Z] 19:18:07     INFO - PID 9432 | [GPU 4144, IPC I/O Child] WARNING: [1FBD8F94946254B.206E5E6995F061C4]: Ignoring message 'EVENT_MESSAGE' to peer 1.1 due to a missing broker: file /builds/worker/checkouts/gecko/ipc/glue/NodeController.cpp:352
[task 2023-04-22T19:18:07.533Z] 19:18:07     INFO - PID 9432 | [Child 6040, IPC I/O Child] WARNING: pipe error: 0: file /builds/worker/checkouts/gecko/ipc/chromium/src/chrome/common/ipc_channel_win.cc:531
[task 2023-04-22T19:20:16.027Z] 19:20:16     INFO - Got timeout in harness
[task 2023-04-22T19:20:16.031Z] 19:20:16     INFO - mozcrash Copy/paste: Z:\task_168218760304400\fetches\minidump-stackwalk\minidump-stackwalk.exe --symbols-url=https://symbols.mozilla.org/ --cyborg=C:\Users\task_168218760304400\AppData\Local\Temp\tmpgndyldlh\d325d39a-42cf-4f7b-bfe6-6cebf58324a5.trace C:\Users\task_168218760304400\AppData\Local\Temp\tmpq0mogebt\minidumps\d325d39a-42cf-4f7b-bfe6-6cebf58324a5.dmp Z:\task_168218760304400\build\symbols
[task 2023-04-22T19:20:26.609Z] 19:20:26     INFO - mozcrash Saved minidump as Z:\task_168218760304400\build\blobber_upload_dir\d325d39a-42cf-4f7b-bfe6-6cebf58324a5.dmp
[task 2023-04-22T19:20:26.617Z] 19:20:26     INFO - mozcrash Saved app info as Z:\task_168218760304400\build\blobber_upload_dir\d325d39a-42cf-4f7b-bfe6-6cebf58324a5.extra
[task 2023-04-22T19:20:28.001Z] 19:20:28     INFO - PROCESS-CRASH | /fenced-frame/embedder-require-corp.https.html | application crashed [@ mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure]
[task 2023-04-22T19:20:28.001Z] 19:20:28     INFO - Crash dump filename: C:\Users\task_168218760304400\AppData\Local\Temp\tmpq0mogebt\minidumps\d325d39a-42cf-4f7b-bfe6-6cebf58324a5.dmp
[task 2023-04-22T19:20:28.001Z] 19:20:28     INFO - Operating system: Windows NT
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO -                   10.0.22621
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - CPU: amd64
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO -      family 6 model 106 stepping 6
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO -      8 CPUs
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - 
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - Crash reason:  EXCEPTION_STACK_OVERFLOW
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - Crash address: 0x7fffca15aac5
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - Crashing instruction: `push rdi`
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - No memory accessed by instruction
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - Process uptime: 71 seconds
[task 2023-04-22T19:20:28.016Z] 19:20:28     INFO - 
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO - Thread 16 Cache2 I/O (crashed)
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -  0  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 266 + 0x5]
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rax = 0x0000000000000001    rdx = 0x000001528baf28e0
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rcx = 0x00000152fdc041f0    rbx = 0x000001528bafe080
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rsi = 0x000001529c1bb4e0    rdi = 0x00000152fdc041f0
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rbp = 0x0000000000000000    rsp = 0x00000032bac44000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -       r8 = 0x000001529c1bb4e0     r9 = 0x0000000000008000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      r10 = 0x00000ffff942b552    r11 = 0x0000000000544000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      r12 = 0xaaaaaaaaaaaaaaaa    r13 = 0x0000000000000000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      r14 = 0x0000000000000001    r15 = 0x0000000000000001
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rip = 0x00007fffca15aac5
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -     Found by: given as instruction pointer in context
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -  1  0x152fdc041ef
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rbx = 0x0000000000000000    rsi = 0x0000000000000000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rdi = 0x0000000000000000    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rsp = 0x00000032bac44050    r12 = 0xaaaaaaaaaaaaaaaa
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      r15 = 0x00000152fdc037a0    rip = 0x00000152fdc041f0
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -  2  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -      rsp = 0x00000032bac44070    rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.017Z] 19:20:28     INFO -     Found by: stack scanning
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -  3  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rbx = 0x000001529c1aa700    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac440c0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -  4  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rbx = 0x000001529c1aa100    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44110
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000003
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -  5  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rbx = 0x000001529c138f40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44160
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -  6  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rbx = 0x000001529c138e00    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac441b0
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.018Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -  7  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rbx = 0x000001529c138b00    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44200
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -  8  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rbx = 0x000001529c138200    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44250
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -  9  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rbx = 0x000001529c138600    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac442a0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO - 10  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rbx = 0x000001529c0fdfc0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac442f0
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.019Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO - 11  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rbx = 0x000001529c0fda40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44340
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO - 12  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rbx = 0x000001529c0fde80    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44390
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO - 13  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rbx = 0x000001529c0fd7c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac443e0
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO - 14  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rbx = 0x000001529c0fd2c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44430
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.020Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO - 15  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rbx = 0x000001529c0d0d40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44480
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO - 16  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rbx = 0x000001529c0d0900    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac444d0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO - 17  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rbx = 0x000001529c0d0ec0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44520
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO - 18  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rbx = 0x000001529c0d0580    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44570
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO - 19  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rbx = 0x000001529c0d0680    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.021Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac445c0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO - 20  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rbx = 0x000001529c080940    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44610
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000003
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO - 21  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rbx = 0x000001529c080c00    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44660
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO - 22  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rbx = 0x000001529c0800c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac446b0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO - 23  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rbx = 0x000001529c0803c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44700
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.022Z] 19:20:28     INFO - 24  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rbx = 0x000001529c0806c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44750
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO - 25  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rbx = 0x000001529c06dd00    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac447a0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO - 26  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rbx = 0x000001529c06dd80    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac447f0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO - 27  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rbx = 0x000001529c06d280    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44840
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO - 28  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rbx = 0x000001529c06d140    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44890
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000003
[task 2023-04-22T19:20:28.023Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO - 29  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rbx = 0x000001529c06d040    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac448e0
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO - 30  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rbx = 0x000001529c01dc80    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44930
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.024Z] 19:20:28     INFO - 31  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rbx = 0x000001529c01dfc0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44980
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO - 32  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rbx = 0x000001529c01d300    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac449d0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO - 33  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rbx = 0x000001529c01d100    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44a20
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO - 34  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rbx = 0x000001529bfb2b00    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44a70
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO - 35  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rbx = 0x000001529bf9cf80    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44ac0
[task 2023-04-22T19:20:28.025Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO - 36  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rbx = 0x000001529bf9ce40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44b10
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO - 37  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rbx = 0x000001529bf9c5c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44b60
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO - 38  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rbx = 0x000001529bf9c040    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44bb0
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO - 39  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rbx = 0x000001529bf9c780    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44c00
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO - 40  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.026Z] 19:20:28     INFO -      rbx = 0x000001529bfb2c40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44c50
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO - 41  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rbx = 0x000001529bfb28c0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44ca0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO - 42  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rbx = 0x000001529bfb2180    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44cf0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO - 43  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rbx = 0x000001529bfb2540    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44d40
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO - 44  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rbx = 0x000001529bf48fc0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44d90
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.027Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO - 45  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rbx = 0x000001529bf48f40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44de0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO - 46  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rbx = 0x000001529bf48500    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44e30
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO - 47  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rbx = 0x000001529bf48440    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44e80
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO - 48  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rbx = 0x000001529bf48200    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44ed0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO - 49  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rbx = 0x000001529bf46bc0    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44f20
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.028Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO - 50  xul.dll!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [DeadlockDetector.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 277 + 0xe]
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -      rbx = 0x000001529bf46a40    rsi = 0x000001529c1bb4e0
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -      rdi = 0x00000152fdc041f0    rsp = 0x00000032bac44f70
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -      r14 = 0x0000000000000004    r15 = 0x0000000000000004
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -      rip = 0x00007fffca15ab4f
[task 2023-04-22T19:20:28.029Z] 19:20:28     INFO -     Found by: call frame info
<...>
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO - 1390  xul.dll!mozilla::net::DoomFileEvent::Run() [CacheFileIOManager.cpp:303ecc865b17ad1a8fbcd989b105639492b07acc : 832 + 0x7]
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -      rbx = 0x0000000000000000    rsi = 0x000001529c1aa3c0
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -      rdi = 0x00000032bac5f500    rbp = 0x00007fffd3b0b297
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -      rsp = 0x00000032bac5f480    r12 = 0x0000000000000003
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000003
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -      r15 = 0x000001528bd5f580    rip = 0x00007fffca78c196
[task 2023-04-22T19:20:28.486Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO - 1391  xul.dll!mozilla::net::CacheIOThread::LoopOneLevel(unsigned int) [CacheIOThread.cpp:303ecc865b17ad1a8fbcd989b105639492b07acc : 481 + 0xc]
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rbx = 0x0000000000000000    rsi = 0x0000000000000000
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rbp = 0x00007fffd3b0b297    rsp = 0x00000032bac5f4b0
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r12 = 0x0000000000000003    r13 = 0x0000000000000000
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r14 = 0x0000000000000003    r15 = 0x000001528bd5f580
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rip = 0x00007fffca77789d
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO - 1392  xul.dll!mozilla::net::CacheIOThread::ThreadFunc() [CacheIOThread.cpp:303ecc865b17ad1a8fbcd989b105639492b07acc : 418 + 0x7]
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rbx = 0x00000032bac5f5d8    rsi = 0x000001528bd5f598
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rdi = 0x000001528bd5f580    rbp = 0x00007fffd3b0b297
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rsp = 0x00000032bac5f560    r12 = 0xaaaaaaaaaaaaaaaa
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r13 = 0x000001528bbe1170    r14 = 0x000001528bd5f5e8
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r15 = 0x00007fffd589cd38    rip = 0x00007fffca77713a
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO - 1393  xul.dll!mozilla::net::CacheIOThread::ThreadFunc(void*) [CacheIOThread.cpp:303ecc865b17ad1a8fbcd989b105639492b07acc : 360 + 0x7]
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rbx = 0x00007fffe35bcfd7    rsi = 0x000001528bd5f580
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rdi = 0x00007fffe361afc0    rbp = 0x00007fffe3618618
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rsp = 0x00000032bac5f630    r12 = 0x000001528bd03e38
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r13 = 0x000001528bd03e48    r14 = 0x00007fffe35bcefc
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      r15 = 0x00007fffe35bcfb8    rip = 0x00007fffca776818
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO - 1394  nss3.dll!_PR_NativeRunThread(void*) [pruthr.c:303ecc865b17ad1a8fbcd989b105639492b07acc : 399 + 0xd]
[task 2023-04-22T19:20:28.487Z] 19:20:28     INFO -      rbx = 0x00007fffe35bcfd7    rsi = 0x000001528bd03d00
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rbp = 0x00007fffe3618618    rsp = 0x00000032bac5f660
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r12 = 0x000001528bd03e38    r13 = 0x000001528bd03e48
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r14 = 0x00007fffe35bcefc    r15 = 0x00007fffe35bcfb8
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rip = 0x00007fffe3463051
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO - 1395  nss3.dll!pr_root(void*) [w95thred.c:303ecc865b17ad1a8fbcd989b105639492b07acc : 139 + 0xc]
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rbx = 0x000001528bb63590    rsi = 0x000001528bb63590
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rdi = 0x0000000000000000    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rsp = 0x00000032bac5f6e0    r12 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fffe3453de1
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO - 1396  ucrtbase.dll!thread_start<unsigned int (__cdecl*)(void *),1> + 0x92
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rbx = 0x000001528bb63590    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rsp = 0x00000032bac5f710    r12 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007ff808789363
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO - 1397  kernel32.dll!BaseThreadInitThunk + 0x1c
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rbx = 0x000001528bb63590    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      rsp = 0x00000032bac5f740    r12 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.488Z] 19:20:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007ff808cf26bd
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO - 1398  mozglue.dll!mozilla::interceptor::FuncHook<mozilla::interceptor::WindowsDllInterceptor<mozilla::interceptor::VMSharingPolicyShared>,void (*)(int, void *, void *)>::operator()(int&, void*&, void*&) const [nsWindowsDllInterceptor.h:303ecc865b17ad1a8fbcd989b105639492b07acc : 150]
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -     Found by: inlining
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO - 1399  mozglue.dll!patched_BaseThreadInitThunk(int, void*, void*) [WindowsDllBlocklist.cpp:303ecc865b17ad1a8fbcd989b105639492b07acc : 595 + 0x14]
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rbx = 0x00007ff8087892d0    rsi = 0x000001528bb63590
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rdi = 0x0000000000000000    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rsp = 0x00000032bac5f770    r12 = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007ffff33744f4
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO - 1400  ntdll.dll!RtlUserThreadStart + 0x27
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rbx = 0x0000000000000000    rsi = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rdi = 0x0000000000000000    rbp = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      rsp = 0x00000032bac5f7e0    r12 = 0x0000000000000000
[task 2023-04-22T19:20:28.489Z] 19:20:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2023-04-22T19:20:28.490Z] 19:20:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007ff80aaedfb8
[task 2023-04-22T19:20:28.490Z] 19:20:28     INFO -     Found by: call frame info
[task 2023-04-22T19:20:28.490Z] 19:20:28     INFO - 
[task 2023-04-22T19:20:28.490Z] 19:20:28     INFO - Thread 0 MainThread
```

---

## Comment 1 by release-mgmt-account-bot@mozilla.tld
*2023-04-23T09:31:37Z*

Set release status flags based on info from the regressing bug 1829397

---

## Comment 2 by orangefactor@bots.tld
*2023-04-24T07:01:09Z*

1 failures in 4004 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* windows11-64-2009-qr: 1
  * debug: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1829504&startday=2023-04-17&endday=2023-04-23&tree=all

---

## Comment 3 by ctuns@mozilla.com
*2023-04-25T17:10:10Z*

*** Bug 1829717 has been marked as a duplicate of this bug. ***

---

## Comment 4 by orangefactor@bots.tld
*2023-04-27T06:00:19Z*

22 failures in 690 pushes (0.032 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 21
* mozilla-central: 1

Platform and build breakdown:
* windows11-64-2009-qr: 7
  * debug: 7
* windows11-32-2009-qr: 8
  * debug: 8
* linux1804-64-qr: 7
  * debug: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1829504&startday=2023-04-26&endday=2023-04-26&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2023-04-28T06:00:20Z*

31 failures in 673 pushes (0.046 failures/push) were associated with this bug yesterday.

Repository breakdown:
* mozilla-central: 4
* autoland: 27

Platform and build breakdown:
* linux1804-64-qr: 8
  * debug: 8
* windows11-32-2009-qr: 8
  * debug: 8
* windows11-64-2009-qr: 15
  * debug: 15

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1829504&startday=2023-04-27&endday=2023-04-27&tree=all

---

## Comment 6 by nerli@mozilla.com
*2023-04-28T06:52:48Z*

This is now permafailing, [backfills](https://treeherder.mozilla.org/jobs?repo=autoland&searchStr=Windows%2C11%2Cx86%2C22H2%2CWebRender%2Cdebug%2CWeb%2Cplatform%2Ctests%2Ctest-windows11-32-2009-qr%2Fdebug-web-platform-tests%2Cwpt4&tochange=a5e419aac42803b83971143f8bc56c624ae2bccb&fromchange=c1dc21363c175dd23b521beaaad6daca72f69130&selectedTaskRun=WgKKme4QTe6zmwgoSyFRpA.0) show that the jobs are failing on pushes where they were initially passing.
James, could you please take a look at this?
Thanks

---

## Comment 7 by csabou@mozilla.com
*2023-04-28T17:26:22Z*

Created attachment 9330834
Bug 1829504 - Mark fenced-frame tests as intermittent on win and linux debug. r=aryx

---

## Comment 8 by pulsebot@bmo.tld
*2023-04-28T20:30:24Z*

Pushed by csabou@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8339bdf8fcc8
Mark fenced-frame tests as intermittent on win and linux debug. r=aryx

---

## Comment 9 by orangefactor@bots.tld
*2023-04-29T06:00:06Z*

22 failures in 297 pushes (0.074 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 19
* try: 1
* mozilla-central: 2

Platform and build breakdown:
* linux1804-64-qr: 10
  * debug: 10
* windows11-32-2009-qr: 7
  * debug: 7
* windows11-64-2009-qr: 5
  * debug: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1829504&startday=2023-04-28&endday=2023-04-28&tree=all

---

## Comment 10 by smolnar@mozilla.com
*2023-04-29T09:21:42Z*

https://hg.mozilla.org/mozilla-central/rev/8339bdf8fcc8

---

## Comment 11 by orangefactor@bots.tld
*2023-05-01T06:19:26Z*

85 failures in 3177 pushes (0.027 failures/push) were associated with this bug in the last 7 days.

This is the #6 most frequent failure this week.

** This failure happened more than 75 times this week! Resolving this bug is a very high priority. ** 

** Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled. ** 

Repository breakdown:
* autoland: 74
* mozilla-central: 10
* try: 1

Platform and build breakdown:
* linux1804-64-qr: 28
  * debug: 28
* windows11-64-2009-qr: 32
  * debug: 32
* windows11-32-2009-qr: 25
  * debug: 25

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1829504&startday=2023-04-24&endday=2023-04-30&tree=all

---

## Comment 12 by continuation@gmail.com
*2023-05-01T17:55:04Z*

FWIW, here's the stack before it starts into more than 3500 frames of the deadlock detector:

mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::CheckAcquisition(mozilla::BlockingResourceBase const*, mozilla::BlockingResourceBase const*) [DeadlockDetector.h:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 236 + 0xb]
mozilla::BlockingResourceBase::CheckAcquire() [BlockingResourceBase.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 220 + 0x11]
mozilla::OffTheBooksMutex::Lock() [BlockingResourceBase.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 310 + 0x9]
mozilla::net::CacheFile::Lock() [CacheFile.h:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 144]
mozilla::net::CacheFileAutoLock::CacheFileAutoLock(mozilla::net::CacheFile*) [CacheFile.h:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 262 + 0x11]
mozilla::net::CacheFile::IsDoomed() [CacheFile.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 2327 + 0x16]
mozilla::net::CacheStorageService::CacheFileDoomed(nsILoadContextInfo*, nsTSubstring<char> const&, nsTSubstring<char> const&) [CacheStorageService.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 2028 + 0x6]
mozilla::net::CacheFileIOManager::DoomFileInternal(mozilla::net::CacheFileHandle*, mozilla::net::CacheFileIOManager::PinningDoomRestriction) [CacheFileIOManager.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 2253 + 0x12]
mozilla::net::DoomFileEvent::Run() [CacheFileIOManager.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 832 + 0x9]
mozilla::net::CacheIOThread::LoopOneLevel(unsigned int) [CacheIOThread.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 481 + 0xd]
mozilla::net::CacheIOThread::ThreadFunc() [CacheIOThread.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 418 + 0x7]
mozilla::net::CacheIOThread::ThreadFunc(void*) [CacheIOThread.cpp:6e8fbf07f4b934dd3b727d0f531944ed63c01d07 : 360 + 0x6]

If this is something we're shipping maybe this is something we want to fix or understand. This test looks like it relates to CORP and COEP.

---
