# Comments for MOZILLA-1607309

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-01-06T20:04:32Z*

**Filed by:** aiakab [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=283671925&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/QmScvxY_R4Wsbdbvz85HAw/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-01-06T19:34:17.003Z] 19:34:17     INFO - TEST-INFO | Main app process: exit 0
[task 2020-01-06T19:34:17.003Z] 19:34:17     INFO - runtests.py | Application ran for: 0:00:46.202082
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - zombiecheck | Reading PID log: /var/folders/94/dftjt8117zl2zwd4b6m9g22m000017/T/tmpoatxKLpidlog
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - ==> process 1990 launched child process 1991
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - ==> process 1990 launched child process 1992
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - ==> process 1990 launched child process 1993
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - ==> process 1990 launched child process 1994
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - ==> process 1990 launched child process 1995
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - zombiecheck | Checking for orphan process with PID: 1992
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - zombiecheck | Checking for orphan process with PID: 1993
[task 2020-01-06T19:34:17.004Z] 19:34:17     INFO - zombiecheck | Checking for orphan process with PID: 1994
[task 2020-01-06T19:34:17.005Z] 19:34:17     INFO - zombiecheck | Checking for orphan process with PID: 1995
[task 2020-01-06T19:34:17.005Z] 19:34:17     INFO - zombiecheck | Checking for orphan process with PID: 1991
[task 2020-01-06T19:34:17.005Z] 19:34:17     INFO - mozcrash Copy/paste: /Users/cltbld/tasks/task_1578338081/build/macosx64-minidump_stackwalk /var/folders/94/dftjt8117zl2zwd4b6m9g22m000017/T/tmpf6VNwR.mozrunner/minidumps/1F39FFF2-83B5-4497-A603-FFE9E6C01C5F.dmp /Users/cltbld/tasks/task_1578338081/build/symbols
[task 2020-01-06T19:34:23.445Z] 19:34:23     INFO - mozcrash Saved minidump as /Users/cltbld/tasks/task_1578338081/build/blobber_upload_dir/1F39FFF2-83B5-4497-A603-FFE9E6C01C5F.dmp
[task 2020-01-06T19:34:23.445Z] 19:34:23     INFO - mozcrash Saved app info as /Users/cltbld/tasks/task_1578338081/build/blobber_upload_dir/1F39FFF2-83B5-4497-A603-FFE9E6C01C5F.extra
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - PROCESS-CRASH | Main app process exited normally | application crashed [@ mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const]
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Crash dump filename: /var/folders/94/dftjt8117zl2zwd4b6m9g22m000017/T/tmpf6VNwR.mozrunner/minidumps/1F39FFF2-83B5-4497-A603-FFE9E6C01C5F.dmp
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Operating system: Mac OS X
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO -                   10.14.5 18F132
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - CPU: amd64
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO -      family 6 model 69 stepping 1
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO -      4 CPUs
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - 
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - GPU: UNKNOWN
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - 
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Crash reason:  EXC_BAD_ACCESS / KERN_INVALID_ADDRESS
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Crash address: 0x0
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Process uptime: 24 seconds
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - 
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO - Thread 0 (crashed)
[task 2020-01-06T19:34:23.586Z] 19:34:23     INFO -  0  XUL!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*) const [nsTArray.h:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 494 + 0x0]
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rax = 0x0000000000000000   rdx = 0x00000001258a9f60
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rcx = 0x0000000000000000   rbx = 0x00000001292c9538
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rsi = 0x0000000000000000   rdi = 0x000000010c50c220
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c600   rsp = 0x00007ffee3c7c5d0
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -      r8 = 0x00007fff75dca3dd    r9 = 0x0000000000000800
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     r10 = 0x0000000000000010   r11 = 0x000000011277ba90
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     r12 = 0x000000010c50c220   r13 = 0x0000000000000000
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     r14 = 0x00000001258a9f60   r15 = 0x0000000125844848
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rip = 0x000000011277bb4e
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     Found by: given as instruction pointer in context
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -  1  XUL!mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::CheckAcquisition(mozilla::BlockingResourceBase const*, mozilla::BlockingResourceBase const*) [DeadlockDetector.h:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 241 + 0xe]
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c660   rsp = 0x00007ffee3c7c610
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rip = 0x000000011276a5e8
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -  2  XUL!mozilla::BlockingResourceBase::CheckAcquire() [BlockingResourceBase.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 225 + 0xc]
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c710   rsp = 0x00007ffee3c7c670
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rip = 0x000000011276a114
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -  3  XUL!mozilla::OffTheBooksMutex::Lock() [BlockingResourceBase.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 318 + 0xc]
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c730   rsp = 0x00007ffee3c7c720
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rip = 0x000000011276a986
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -  4  XUL!mozilla::ThreadedDriver::EnsureNextIteration() [GraphDriver.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 241 + 0xc]
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c750   rsp = 0x00007ffee3c7c740
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     rip = 0x0000000115b01006
[task 2020-01-06T19:34:23.587Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -  5  XUL!mozilla::MediaTrackGraphImpl::RunInStableState(bool) [MediaTrackGraphImpl.h:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 599 + 0x6]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c820   rsp = 0x00007ffee3c7c760
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000115c58cab
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -  6  XUL!mozilla::(anonymous namespace)::MediaTrackGraphStableStateRunnable::Run() [MediaTrackGraph.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 1600 + 0xa]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c990   rsp = 0x00007ffee3c7c830
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000115c6588c
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -  7  XUL!mozilla::CycleCollectedJSContext::ProcessStableStateQueue() [CycleCollectedJSContext.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 396 + 0x6]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7c9f0   rsp = 0x00007ffee3c7c9a0
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x000000011267ff75
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -  8  XUL!mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) [CycleCollectedJSContext.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 455 + 0x8]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7ca10   rsp = 0x00007ffee3c7ca00
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000112682312
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -  9  XUL!XPCJSContext::AfterProcessTask(unsigned int) [XPCJSContext.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 1323 + 0xb]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7ca30   rsp = 0x00007ffee3c7ca20
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000113577e28
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO - 10  XUL!nsThread::ProcessNextEvent(bool, bool*) [nsThread.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 1304 + 0xa]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7cf90   rsp = 0x00007ffee3c7ca40
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000112791598
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO - 11  XUL!NS_ProcessNextEvent(nsIThread*, bool) [nsThreadUtils.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 486 + 0xd]
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7cfc0   rsp = 0x00007ffee3c7cfa0
[task 2020-01-06T19:34:23.588Z] 19:34:23     INFO -     rip = 0x0000000112796f7c
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 12  XUL!mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) [MessagePump.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 109 + 0xa]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d020   rsp = 0x00007ffee3c7cfd0
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x0000000112f53aaf
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 13  XUL!MessageLoop::Run() [message_loop.cc:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 290 + 0x5]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d050   rsp = 0x00007ffee3c7d030
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x0000000112ee328e
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 14  XUL!nsBaseAppShell::Run() [nsBaseAppShell.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 137 + 0xd]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d070   rsp = 0x00007ffee3c7d060
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x000000011680b559
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 15  XUL!nsAppShell::Run() [nsAppShell.mm:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 705 + 0x8]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d0c0   rsp = 0x00007ffee3c7d080
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x000000011687db13
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 16  XUL!XRE_RunAppShell() [nsEmbedFunctions.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 946 + 0x13]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d110   rsp = 0x00007ffee3c7d0d0
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x000000011816d503
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 17  XUL!mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) [MessagePump.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 237 + 0x5]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d140   rsp = 0x00007ffee3c7d120
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rip = 0x0000000112f54451
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO - 18  XUL!MessageLoop::Run() [message_loop.cc:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 290 + 0x5]
[task 2020-01-06T19:34:23.589Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d170   rsp = 0x00007ffee3c7d150
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rip = 0x0000000112ee328e
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO - 19  XUL!XRE_InitChildProcess(int, char**, XREChildData const*) [nsEmbedFunctions.cpp:4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61 : 781 + 0x8]
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d4b0   rsp = 0x00007ffee3c7d180
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rip = 0x000000011816cf56
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO - 20  plugin-container + 0xf0b
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d4f0   rsp = 0x00007ffee3c7d4c0
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rip = 0x000000010bf81f0b
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     Found by: previous frame's frame pointer
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO - 21  libdyld.dylib!start + 0x1
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rbp = 0x00007ffee3c7d500   rsp = 0x00007ffee3c7d500
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     rip = 0x00007fff75dca3d5
[task 2020-01-06T19:34:23.590Z] 19:34:23     INFO -     Found by: previous frame's frame pointer

---

## Comment 1 by orangefactor@bots.tld
*2020-01-13T06:13:18Z*

1 failures in 4472 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* macosx1014-64: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1607309&startday=2020-01-06&endday=2020-01-12&tree=all

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2020-01-21T12:06:36Z*

The priority flag is not set for this bug.
:bryce, could you have a look please?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#workflow.2Fno_priority.py).

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2020-01-24T12:06:28Z*

The priority flag is not set for this bug.
:padenot, could you have a look please?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#workflow.2Fno_priority.py).

---

## Comment 4 by karlt@mozbugz.karlt.net
*2020-01-30T03:41:57Z*

I don't know how `proposed` would be null unless the `BlockingResourceBase` has been destroyed.
[`Put()` aborts if it fails](https://searchfox.org/mozilla-central/source/xpcom/ds/nsBaseHashtable.h#176-178).
[`MediaTrackGraphImpl` holds a strong reference to the driver](https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/MediaTrackGraphImpl.h#l689).
[`MediaTrackGraphStableStateRunnable` holds a strong reference to the graph](https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/MediaTrackGraph.cpp#l1606).

https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/xpcom/threads/DeadlockDetector.h#l219
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/xpcom/threads/BlockingResourceBase.cpp#l225
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/xpcom/threads/BlockingResourceBase.cpp#l318
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/GraphDriver.h#l411
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/GraphDriver.cpp#l241
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/MediaTrackGraphImpl.h#l599
https://hg.mozilla.org/integration/autoland/annotate/4ffb6c6fcbc025a7ca7d9dcc92e7a11a3f05ca61/dom/media/MediaTrackGraph.cpp#l1686
```
ASSERTION: missing ordering entry: 'proposed', file /builds/worker/workspace/build/src/obj-firefox/dist/include/mozilla/DeadlockDetector.h, line 219
#01: mozilla::BlockingResourceBase::CheckAcquire() [xpcom/threads/BlockingResourceBase.cpp:226]
#02: mozilla::OffTheBooksMutex::Lock() [xpcom/threads/BlockingResourceBase.cpp:319]
#03: mozilla::ThreadedDriver::EnsureNextIteration() [dom/media/GraphDriver.cpp:241]
#04: mozilla::MediaTrackGraphImpl::RunInStableState(bool) [dom/media/MediaTrackGraph.cpp:1692]
#05: mozilla::(anonymous namespace)::MediaTrackGraphStableStateRunnable::Run() [dom/media/MediaTrackGraph.cpp:0]
#06: mozilla::CycleCollectedJSContext::ProcessStableStateQueue() [xpcom/base/CycleCollectedJSContext.cpp:397]
#07: mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) [xpcom/base/CycleCollectedJSContext.cpp:459]
#08: XPCJSContext::AfterProcessTask(unsigned int) [js/xpconnect/src/XPCJSContext.cpp:1324]
#09: nsThread::ProcessNextEvent(bool, bool*) [xpcom/threads/nsThread.cpp:1306]
#10: NS_ProcessNextEvent(nsIThread*, bool) [xpcom/threads/nsThreadUtils.cpp:486]
#11: mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) [ipc/glue/MessagePump.cpp:109]
#12: MessageLoop::Run() [ipc/chromium/src/base/message_loop.cc:291]
#13: nsBaseAppShell::Run() [widget/nsBaseAppShell.cpp:139]
#14: nsAppShell::Run() [widget/cocoa/nsAppShell.mm:705]
#15: XRE_RunAppShell() [toolkit/xre/nsEmbedFunctions.cpp:946]
#16: mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) [ipc/glue/MessagePump.cpp:237]
```

---

## Comment 5 by karlt@mozbugz.karlt.net
*2020-01-30T05:20:20Z*

Fixed by https://hg.mozilla.org/mozilla-central/rev/287cc842571b

---

## Comment 6 by karlt@mozbugz.karlt.net
*2020-01-30T05:54:03Z*

[Tracking Requested - why for this release]:
New UaF crasher.

Perhaps it makes more sense to track bug 1609400.

---
