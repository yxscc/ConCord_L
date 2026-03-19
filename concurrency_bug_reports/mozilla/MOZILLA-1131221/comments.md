# Comments for MOZILLA-1131221

## Comment 0 by ryanvm@gmail.com
*2015-02-09T20:09:05Z*

09:30:35 INFO - [Child 1941] ###!!! ABORT: Aborting on channel error.: file ../../../gecko/ipc/glue/MessageChannel.cpp, line 1604
09:30:36 INFO - 658 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | A valid string reason is expected
09:30:36 INFO - 659 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | Reason cannot be empty
09:30:36 INFO - 660 INFO TEST-FAIL | dom/ipc/tests/test_NuwaProcessDeadlock.html | The author of the test has indicated that flaky timeouts are expected. Reason: untriaged
09:30:36 INFO - 661 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | Got nuwa-ready
09:30:36 INFO - 662 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | Already received nuwa ready
09:30:36 INFO - 663 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | Got nuwa-add-new-process
09:30:36 INFO - 664 INFO TEST-PASS | dom/ipc/tests/test_NuwaProcessDeadlock.html | Receive nuwa-add-new-process before nuwa-ready
09:30:36 INFO - 665 INFO MEMORY STAT vsize after test: 139034624
09:30:36 INFO - 666 INFO MEMORY STAT residentFast after test: 47906816
09:30:36 INFO - 667 INFO MEMORY STAT heapAllocated after test: 20706996
09:30:36 INFO - 668 INFO TEST-UNEXPECTED-ERROR | dom/ipc/tests/test_NuwaProcessDeadlock.html | This test left crash dumps behind, but we weren't expecting it to!
09:30:36 INFO - TEST-INFO took 28553ms
09:30:36 INFO - 669 INFO TEST-OK | dom/ipc/tests/test_NuwaProcessDeadlock.html |
09:30:37 INFO - 670 INFO TEST-UNEXPECTED-FAIL | dom/ipc/tests/test_NuwaProcessDeadlock.html | undefined assertion name - Result logged after SimpleTest.finish() 
09:31:55 WARNING - PROCESS-CRASH | dom/manifest/test/test_IconsProcessor_type.html | application crashed [@ mozalloc_abort]
09:31:55 INFO - Crash dump filename: /tmp/tmpEJ2XNX/5fef5af7-b33f-17eb-60347a59-3271f011.dmp
09:31:55 INFO - Operating system: Android
09:31:55 INFO - 0.0.0 Linux 2.6.29-g41a03df #22 Thu Jun 26 10:59:09 CST 2014 armv7l Android/full/generic:4.0.4.0.4.0.4/OPENMASTER/eng.cltbld.20150209.095621:eng/test-keys
09:31:55 INFO - CPU: arm
09:31:55 INFO - 0 CPUs
09:31:55 INFO - Crash reason: SIGSEGV
09:31:55 INFO - Crash address: 0x0
09:31:55 INFO - Thread 1 (crashed)
09:31:55 INFO - 0 libxul.so!mozalloc_abort [mozalloc_abort.cpp:690f080dd893 : 37 + 0x4]
09:31:55 INFO - r4 = 0x00000003 r5 = 0x431d67bc r6 = 0x00000002 r7 = 0x400a1608
09:31:55 INFO - r8 = 0x4228a7c0 r9 = 0x407b0c35 r10 = 0x41c676dc fp = 0x41c67b58
09:31:55 INFO - sp = 0x431d6780 lr = 0x417d103f pc = 0x417d1042
09:31:55 INFO - Found by: given as instruction pointer in context
09:31:55 INFO - 1 libxul.so!NS_DebugBreak [nsDebugImpl.cpp:690f080dd893 : 469 + 0x5]
09:31:55 INFO - r4 = 0x00000003 r5 = 0x431d67bc r6 = 0x00000002 r7 = 0x400a1608
09:31:55 INFO - r8 = 0x4228a7c0 r9 = 0x407b0c35 r10 = 0x41c676dc fp = 0x41c67b58
09:31:55 INFO - sp = 0x431d6788 pc = 0x407b0ea5
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 2 libxul.so!mozilla::ipc::MessageChannel::OnChannelErrorFromLink [MessageChannel.cpp:690f080dd893 : 1604 + 0x15]
09:31:55 INFO - r4 = 0x40260c48 r5 = 0x431d6be4 r6 = 0x402780c0 r7 = 0x00000003
09:31:55 INFO - r8 = 0x00000001 r9 = 0x422d32cc r10 = 0x422d32cc fp = 0x00000000
09:31:55 INFO - sp = 0x431d6bd0 pc = 0x4092937d
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 3 libxul.so!mozilla::ipc::ProcessLink::OnChannelError [MessageLink.cpp:690f080dd893 : 405 + 0x5]
09:31:55 INFO - r4 = 0x4023dcc0 r5 = 0x431d6be4 r6 = 0x402780c0 r7 = 0x00000003
09:31:55 INFO - r8 = 0x00000001 r9 = 0x422d32cc r10 = 0x422d32cc fp = 0x00000000
09:31:55 INFO - sp = 0x431d6be0 pc = 0x409293d5
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 4 libxul.so!IPC::Channel::ChannelImpl::OnFileCanReadWithoutBlocking [ipc_channel_posix.cc:690f080dd893 : 846 + 0x7]
09:31:55 INFO - r4 = 0x40276000 r5 = 0x00000000 r6 = 0x402780c0 r7 = 0x00000003
09:31:55 INFO - r8 = 0x00000001 r9 = 0x422d32cc r10 = 0x422d32cc fp = 0x00000000
09:31:55 INFO - sp = 0x431d6bf8 pc = 0x4091aeb7
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 5 libxul.so!base::MessagePumpLibevent::OnLibeventNotification [message_pump_libevent.cc:690f080dd893 : 214 + 0x9]
09:31:55 INFO - r4 = 0x40276000 r5 = 0x00000003 r6 = 0x00000002 r7 = 0x00000001
09:31:55 INFO - r8 = 0x00000001 r9 = 0x422d32cc r10 = 0x422d32cc fp = 0x00000000
09:31:55 INFO - sp = 0x431d6c18 pc = 0x409170b1
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 6 libxul.so!event_base_loop [event.c:690f080dd893 : 1350 + 0xb]
09:31:55 INFO - r4 = 0x40270180 r5 = 0x40230d80 r6 = 0x00000000 r7 = 0x00000001
09:31:55 INFO - r8 = 0x00000001 r9 = 0x422d32cc r10 = 0x422d32cc fp = 0x00000000
09:31:55 INFO - sp = 0x431d6c28 pc = 0x40914bcd
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 7 libxul.so!base::MessagePumpLibevent::Run [message_pump_libevent.cc:690f080dd893 : 340 + 0x7]
09:31:55 INFO - r4 = 0x00000000 r5 = 0x431d6cd8 r6 = 0x40201df0 r7 = 0x431d6cd8
09:31:55 INFO - r8 = 0x00000000 r9 = 0x40201e00 r10 = 0x00020000 fp = 0x00000000
09:31:55 INFO - sp = 0x431d6c78 pc = 0x40916fab
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 8 libxul.so!MessageLoop::RunInternal [message_loop.cc:690f080dd893 : 233 + 0x5]
09:31:55 INFO - r4 = 0x431d6cd8 r5 = 0x431d6cd8 r6 = 0x431d6dd4 r7 = 0x00000078
09:31:55 INFO - r8 = 0x40029d05 r9 = 0x40261000 r10 = 0x00020000 fp = 0x00000000
09:31:55 INFO - sp = 0x431d6cb0 pc = 0x4091c0e9
09:31:55 INFO - Found by: call frame info
09:31:55 INFO - 9 libxul.so!MessageLoop::Run [message_loop.cc:690f080dd893 : 226 + 0x5]
09:31:55 INFO - r4 = 0x431d6cd8 r5 = 0x431d6cd8 r6 = 0x431d6dd4 r7 = 0x00000078
09:31:55 INFO - r8 = 0x40029d05 r9 = 0x40261000 r10 = 0x00020000 fp = 0x00000000
09:31:55 INFO - sp = 0x431d6cb8 pc = 0x4091c19d
09:31:55 INFO - Found by: call frame info

---

## Comment 1 by tbplbot@gmail.com
*2015-02-09T20:09:39Z*

log: https://treeherder.mozilla.org/logviewer.html#?repo=fx-team&job_id=1939643
repository: fx-team
start_time: 2015-02-09T08:56:42
who: rvandermeulen[at]mozilla[dot]com
machine: tst-linux64-spot-472
buildname: b2g_emulator_vm fx-team opt test mochitest-5
revision: 690f080dd893

[Child 1941] ###!!! ABORT: Aborting on channel error.: file ../../../gecko/ipc/glue/MessageChannel.cpp, line 1604
668 INFO TEST-UNEXPECTED-ERROR | dom/ipc/tests/test_NuwaProcessDeadlock.html | This test left crash dumps behind, but we weren't expecting it to!
670 INFO TEST-UNEXPECTED-FAIL | dom/ipc/tests/test_NuwaProcessDeadlock.html | undefined assertion name - Result logged after SimpleTest.finish()
681 INFO TEST-UNEXPECTED-ERROR | dom/ipc/tests/test_child_docshell.html | This test left crash dumps behind, but we weren't expecting it to!
683 INFO TEST-UNEXPECTED-FAIL | dom/ipc/tests/test_child_docshell.html | undefined assertion name - Result logged after SimpleTest.finish()
PROCESS-CRASH | dom/manifest/test/test_IconsProcessor_type.html | application crashed [@ mozalloc_abort]
02-09 17:30:35.408 I/Gecko   ( 1941): [Child 1941] ###!!! ABORT: Aborting on channel error.: file ../../../gecko/ipc/glue/MessageChannel.cpp, line 1604
02-09 17:30:35.408 E/Gecko   ( 1941): mozalloc_abort: [Child 1941] ###!!! ABORT: Aborting on channel error.: file ../../../gecko/ipc/glue/MessageChannel.cpp, line 1604
Return code: 1

---

## Comment 2 by ryanvm@gmail.com
*2015-02-09T20:50:28Z*

Bustage from bug 1066812. Backed out.

---
