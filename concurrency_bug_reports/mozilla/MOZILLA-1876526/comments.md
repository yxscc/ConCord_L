# Comments for MOZILLA-1876526

## Comment 0 by docfaraday@gmail.com
*2024-01-25T13:48:51Z*

This seems to be the root cause of bug 1441563, or at least most of it.

---

## Comment 1 by apehrson@mozilla.com
*2024-01-25T15:20:42Z*

I want to document how we ended up deadlocking and how we figured it out while it's fresh. Byron did all the work here.

We started with this fairly rare timeout: https://treeherder.mozilla.org/logviewer?job_id=442890414&repo=try&lineNumber=5711
```
[task 2024-01-10T23:51:14.804Z] 23:51:14     INFO - TEST-UNEXPECTED-TIMEOUT | dom/media/webrtc/tests/mochitests/test_enumerateDevices_getUserMediaFake.html | application timed out after 370 seconds with no output
[task 2024-01-10T23:51:14.804Z] 23:51:14     INFO - TEST-INFO took 369636ms
[task 2024-01-10T23:51:14.804Z] 23:51:14     INFO - Buffered messages finished
[task 2024-01-10T23:51:14.804Z] 23:51:14  WARNING - Force-terminating active process(es).
[task 2024-01-10T23:51:14.804Z] 23:51:14     INFO - Determining child pids from psutil...
[task 2024-01-10T23:51:14.807Z] 23:51:14     INFO - [2546, 2578, 2584, 2636, 2669, 2671, 2724]
[task 2024-01-10T23:51:14.808Z] 23:51:14     INFO - ==> process 2460 launched child process 2479
[task 2024-01-10T23:51:14.808Z] 23:51:14     INFO - ==> process 2460 launched child process 2546
[task 2024-01-10T23:51:14.809Z] 23:51:14     INFO - ==> process 2460 launched child process 2576
[task 2024-01-10T23:51:14.810Z] 23:51:14     INFO - ==> process 2460 launched child process 2578
[task 2024-01-10T23:51:14.810Z] 23:51:14     INFO - ==> process 2460 launched child process 2584
[task 2024-01-10T23:51:14.811Z] 23:51:14     INFO - ==> process 2460 launched child process 2636
[task 2024-01-10T23:51:14.811Z] 23:51:14     INFO - ==> process 2460 launched child process 2669
[task 2024-01-10T23:51:14.811Z] 23:51:14     INFO - ==> process 2460 launched child process 2671
[task 2024-01-10T23:51:14.812Z] 23:51:14     INFO - ==> process 2460 launched child process 2724
[task 2024-01-10T23:51:14.812Z] 23:51:14     INFO - Found child pids: {2724, 2636, 2669, 2671, 2479, 2576, 2546, 2578, 2584}
[task 2024-01-10T23:51:14.813Z] 23:51:14     INFO - Failed to get child procs
[task 2024-01-10T23:51:14.813Z] 23:51:14     INFO - Killing process: 2724
[task 2024-01-10T23:51:14.814Z] 23:51:14     INFO - TEST-INFO | started process screentopng
[task 2024-01-10T23:51:14.924Z] 23:51:14     INFO - TEST-INFO | screentopng: exit 0
[task 2024-01-10T23:51:14.924Z] 23:51:14     INFO - Killing process: 2636
[task 2024-01-10T23:51:14.925Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.926Z] 23:51:14     INFO - Killing process: 2669
[task 2024-01-10T23:51:14.927Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.928Z] 23:51:14     INFO - Killing process: 2671
[task 2024-01-10T23:51:14.928Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.929Z] 23:51:14     INFO - Killing process: 2479
[task 2024-01-10T23:51:14.931Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.932Z] 23:51:14     INFO - Can't trigger Breakpad, process no longer exists
[task 2024-01-10T23:51:14.932Z] 23:51:14     INFO - Killing process: 2576
[task 2024-01-10T23:51:14.933Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.935Z] 23:51:14     INFO - Can't trigger Breakpad, process no longer exists
[task 2024-01-10T23:51:14.936Z] 23:51:14     INFO - Killing process: 2546
[task 2024-01-10T23:51:14.936Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.937Z] 23:51:14     INFO - Killing process: 2578
[task 2024-01-10T23:51:14.937Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.938Z] 23:51:14     INFO - Killing process: 2584
[task 2024-01-10T23:51:14.938Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:14.939Z] 23:51:14     INFO - Killing process: 2460
[task 2024-01-10T23:51:14.941Z] 23:51:14     INFO - Not taking screenshot here: see the one that was previously logged
[task 2024-01-10T23:51:15.065Z] 23:51:15     INFO - psutil found pid 2460 dead
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - TEST-INFO | Main app process: exit 0
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - runtests.py | Application ran for: 0:06:23.796940
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Reading PID log: /tmp/tmpacepj93jpidlog
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2479
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2546
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2576
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2578
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2584
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2636
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2669
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2671
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - ==> process 2460 launched child process 2724
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2724
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2636
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2669
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2479
[task 2024-01-10T23:51:15.096Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2576
[task 2024-01-10T23:51:15.098Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2671
[task 2024-01-10T23:51:15.098Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2546
[task 2024-01-10T23:51:15.098Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2578
[task 2024-01-10T23:51:15.098Z] 23:51:15     INFO - zombiecheck | Checking for orphan process with PID: 2584
[task 2024-01-10T23:51:15.098Z] 23:51:15     INFO - mozcrash Copy/paste: /builds/worker/fetches/minidump-stackwalk/minidump-stackwalk --symbols-url=https://symbols.mozilla.org/ --cyborg=/tmp/tmpwjo3ky_s/5d3b4ad2-a6c4-bae6-503a-e15947f90868.trace /tmp/tmp2dhzjyeq.mozrunner/minidumps/5d3b4ad2-a6c4-bae6-503a-e15947f90868.dmp /builds/worker/workspace/build/symbols
[task 2024-01-10T23:51:19.703Z] 23:51:19     INFO - mozcrash Saved minidump as /builds/worker/workspace/build/blobber_upload_dir/5d3b4ad2-a6c4-bae6-503a-e15947f90868.dmp
[task 2024-01-10T23:51:19.703Z] 23:51:19     INFO - mozcrash Saved app info as /builds/worker/workspace/build/blobber_upload_dir/5d3b4ad2-a6c4-bae6-503a-e15947f90868.extra
[task 2024-01-10T23:51:19.885Z] 23:51:19     INFO - PROCESS-CRASH | application crashed [@ libc.so.6 + 0x0000000000114cf9] | dom/media/webrtc/tests/mochitests/mochitest.toml 
[task 2024-01-10T23:51:19.886Z] 23:51:19     INFO - Process type: main
[task 2024-01-10T23:51:19.886Z] 23:51:19     INFO - Process pid: 2460
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO - Crash dump filename: /tmp/tmp2dhzjyeq.mozrunner/minidumps/5d3b4ad2-a6c4-bae6-503a-e15947f90868.dmp
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO - Operating system: Linux
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO -                   4.4.0-1014-aws #14taskcluster1-Ubuntu SMP Tue Apr 3 10:27:00 UTC 2018
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO - CPU: amd64
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO -      family 6 model 85 stepping 7
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO -      2 CPUs
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO - Linux Ubuntu 18.04 - bionic (Ubuntu 18.04.6 LTS)
[task 2024-01-10T23:51:19.887Z] 23:51:19     INFO - 
[task 2024-01-10T23:51:19.888Z] 23:51:19     INFO - Crash reason:  SIGABRT
(...)
[task 2024-01-10T23:51:20.783Z] 23:51:20     INFO - mozcrash Copy/paste: /builds/worker/fetches/minidump-stackwalk/minidump-stackwalk --symbols-url=https://symbols.mozilla.org/ --cyborg=/tmp/tmpa42mun2w/4a951f3e-0086-1fe2-3557-ec2983f4e505.trace /tmp/tmp2dhzjyeq.mozrunner/minidumps/4a951f3e-0086-1fe2-3557-ec2983f4e505.dmp /builds/worker/workspace/build/symbols
[task 2024-01-10T23:51:20.783Z] 23:51:20     INFO - mozcrash Saved minidump as /builds/worker/workspace/build/blobber_upload_dir/4a951f3e-0086-1fe2-3557-ec2983f4e505.dmp
[task 2024-01-10T23:51:20.783Z] 23:51:20     INFO - PROCESS-CRASH | application crashed [None] | dom/media/webrtc/tests/mochitests/mochitest.toml 
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Process type: unknown
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Process pid: None
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Crash dump filename: /tmp/tmp2dhzjyeq.mozrunner/minidumps/4a951f3e-0086-1fe2-3557-ec2983f4e505.dmp
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - stderr from minidump-stackwalk:
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - ERROR MissingSystemInfo - Error processing dump: The system information stream was not found
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Stopping web server
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Server shut down.
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Web server killed.
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Stopping web socket server
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Stopping ssltunnel
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Stopping websocket/process bridge
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - Stopping gst for v4l2loopback
[task 2024-01-10T23:51:20.784Z] 23:51:20     INFO - leakcheck | Processing log file /tmp/tmp2dhzjyeq.mozrunner/runtests_leaks.log for scope dom/media/webrtc/tests/mochitests/mochitest.toml
```

Notice here how there are no dumps for any processes other than the parent process. Had there been we'd have been able to find this deadlock much sooner, i.e. years ago.

Byron instead manually [hooked up some of those operations](https://hg.mozilla.org/try/rev/72c5d04c115948ead7a4b132390bc748b7356eb3#l2.12) we could see from the parent process were blocked, to try and crash the content process if they hung, before the 370 second timeout.
It finally resulted in a [crash in the content process, with a dump of its stacks](https://treeherder.mozilla.org/logviewer?job_id=444538794&repo=try&lineNumber=3843). These four threads are part of the deadlock:
```
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO - Thread 0 Isolated Web Co
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO -  0  libc.so.6 + 0x11b959
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO -      rax = 0xfffffffffffffe00    rdx = 0x00000000ffffffff
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO -      rcx = 0x00007f88c2eaf959    rbx = 0x00007f88a6d5b100
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO -      rsi = 0x0000000000000089    rdi = 0x00007f88a6d5b128
[task 2024-01-25T02:46:20.455Z] 02:46:20     INFO -      rbp = 0x00007f88c3cdc0f0    rsp = 0x00007ffdd88ab488
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -       r8 = 0x0000000000000000     r9 = 0x00000000ffffffff
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -      r10 = 0x0000000000000000    r11 = 0x0000000000000246
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -      r12 = 0x0000000000000000    r13 = 0x00007f88c2eaf940
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -      r14 = 0x00007f88a6d5b128    r15 = 0x00007ffdd88ab4a8
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -      rip = 0x00007f88c2eaf959
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -     Found by: given as instruction pointer in context
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -  1  libxul.so!std::sys::unix::futex::futex_wait [futex.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 62]
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.456Z] 02:46:20     INFO -  2  libxul.so!std::sys_common::thread_parking::futex::Parker::park [futex.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 52]
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -  3  libxul.so!std::thread::park [mod.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 1070 + 0x54]
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab490    rip = 0x00007f88b56d1e85
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -  4  libxul.so!audioipc2::rpccore::Completion<T>::wait [rpccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 43]
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -  5  libxul.so!audioipc2::rpccore::Proxy<Request,Response>::call [rpccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 167 + 0x11]
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -      rbx = 0x00007ffdd88ab890    rbp = 0x00007ffdd88ab7d0
[task 2024-01-25T02:46:20.457Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab4f0    r12 = 0x0000000000000000
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -      r13 = 0x00007f88c2e97f01    r14 = 0x00007ffdd88ab870
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -      r15 = 0x00007f88a7b97c00    rip = 0x00007f88b4dfcc3d
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -  6  libxul.so!<audioipc2_client::stream::ClientStream as core::ops::drop::Drop>::drop [stream.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 241]
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -  7  libxul.so!core::ptr::drop_in_place<audioipc2_client::stream::ClientStream> [mod.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 498]
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.458Z] 02:46:20     INFO -  8  libxul.so!core::ptr::drop_in_place<alloc::boxed::Box<audioipc2_client::stream::ClientStream>> [mod.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 498]
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -  9  libxul.so!cubeb_backend::capi::capi_stream_destroy [capi.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 234 + 0x95]
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -      rbx = 0x00007f88a6df7f40    rbp = 0x00007ffdd88ab910
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab7e0    r12 = 0x00007ffdd88ab890
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007ffdd88ab870
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b4dfe53d
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO - 10  libxul.so!nsAutoRefTraits<cubeb_stream>::Release(cubeb_stream*) [GraphDriver.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 37 + 0x7]
[task 2024-01-25T02:46:20.459Z] 02:46:20     INFO -      rbx = 0x00007f88a6df7f40    rbp = 0x00007ffdd88ab970
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab920    r12 = 0x00007f88a75b7130
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007f88a7529860
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b225ec43
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO - 11  libxul.so!nsAutoRefBase<cubeb_stream>::SafeRelease() [nsAutoRef.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 484]
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO - 12  libxul.so!nsAutoRefBase<cubeb_stream>::~nsAutoRefBase() [nsAutoRef.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 434]
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.460Z] 02:46:20     INFO - 13  libxul.so!mozilla::AudioCallbackDriver::~AudioCallbackDriver() [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 512 + 0x10]
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      rbx = 0x00007f88a8009cc0    rbp = 0x00007ffdd88ab990
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab980    r12 = 0x00007f88a75b7130
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007f88a8009dc0
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b22096d1
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO - 14  libxul.so!mozilla::AudioCallbackDriver::~AudioCallbackDriver() [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 507 + 0xd]
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      rbx = 0x00007f88a8009cc0    rbp = 0x00007ffdd88ab9b0
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab9a0    r12 = 0x00007f88a75b7130
[task 2024-01-25T02:46:20.461Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007f88a6175200
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b220977e
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO - 15  libxul.so!mozilla::AudioCallbackDriver::Release() [GraphDriver.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 579 + 0xd]
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -      rbx = 0x00007f88a6175100    rbp = 0x00007ffdd88ab9c0
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab9c0    r12 = 0x00007f88a75b7130
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007f88a6175200
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b225cf90
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.462Z] 02:46:20     INFO - 16  libxul.so!mozilla::RefPtrTraits<mozilla::GraphDriver>::Release(mozilla::GraphDriver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 49]
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO - 17  libxul.so!RefPtr<mozilla::GraphDriver>::ConstRemovingRefPtrTraits<mozilla::GraphDriver>::Release(mozilla::GraphDriver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 409]
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO - 18  libxul.so!RefPtr<mozilla::GraphDriver>::assign_assuming_AddRef(mozilla::GraphDriver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 68]
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO - 19  libxul.so!RefPtr<mozilla::GraphDriver>::assign_with_AddRef(mozilla::GraphDriver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 61]
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO - 20  libxul.so!RefPtr<mozilla::GraphDriver>::operator=(mozilla::GraphDriver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 202]
[task 2024-01-25T02:46:20.463Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO - 21  libxul.so!mozilla::MediaTrackGraphImpl::SetCurrentDriver(mozilla::GraphDriver*) [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 4073]
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO - 22  libxul.so!mozilla::(anonymous namespace)::MediaTrackGraphShutDownRunnable::Run() [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1826 + 0x46]
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -      rbx = 0x00007f88a6175100    rbp = 0x00007ffdd88abb40
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -      rsp = 0x00007ffdd88ab9d0    r12 = 0x00007f88a75b7130
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -      r13 = 0x00007f88a6175100    r14 = 0x00007f88a6175200
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b22fc19f
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.464Z] 02:46:20     INFO - 23  libxul.so!mozilla::RunnableTask::Run() [TaskController.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 568 + 0x5]
[task 2024-01-25T02:46:20.465Z] 02:46:20     INFO -      rbx = 0x00007f88a6dba380    rbp = 0x00007ffdd88abb60
[task 2024-01-25T02:46:20.465Z] 02:46:20     INFO -      rsp = 0x00007ffdd88abb50    r12 = 0x0000000000000001
[task 2024-01-25T02:46:20.465Z] 02:46:20     INFO -      r13 = 0x0003001100000000    r14 = 0x00007f88a6dba380
[task 2024-01-25T02:46:20.465Z] 02:46:20     INFO -      r15 = 0x00007f88c2940820    rip = 0x00007f88b027c6f3
[task 2024-01-25T02:46:20.465Z] 02:46:20     INFO -     Found by: call frame info
(...)
[task 2024-01-25T02:46:20.692Z] 02:46:20     INFO - Thread 25 AudioIP~allback
[task 2024-01-25T02:46:20.692Z] 02:46:20     INFO -  0  libpthread.so.0 + 0xd9f3
[task 2024-01-25T02:46:20.692Z] 02:46:20     INFO -      rax = 0xfffffffffffffe00    rdx = 0x0000000000000000
[task 2024-01-25T02:46:20.692Z] 02:46:20     INFO -      rcx = 0x00007f88c3cd59f3    rbx = 0x00007f88a67ecc00
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      rsi = 0x0000000000000080    rdi = 0x00007f88a67ecc2c
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b250
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -       r8 = 0x0000000000000001     r9 = 0x0000000000000000
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      r10 = 0x0000000000000000    r11 = 0x0000000000000246
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      r12 = 0x00007f88a67ecc2c    r13 = 0x0000000000000000
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      r14 = 0x00007f88a67ecbd0    r15 = 0x0000000000000007
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -      rip = 0x00007f88c3cd59f3
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -     Found by: given as instruction pointer in context
[task 2024-01-25T02:46:20.693Z] 02:46:20     INFO -  1  libpthread.so.0 + 0xd68f
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b298
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -      rip = 0x00007f88c3cd5690
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -  2  firefox-bin!mozilla::detail::ConditionVariableImpl::wait(mozilla::detail::MutexImpl&) [ConditionVariable_posix.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 106 + 0xa]
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b320
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -      rip = 0x0000563bfcca92dc
[task 2024-01-25T02:46:20.694Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -  3  libxul.so!mozilla::OffTheBooksCondVar::Wait() [CondVar.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 58]
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -  4  libxul.so!mozilla::Monitor::Wait() [Monitor.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 37]
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -  5  libxul.so!mozilla::GraphRunner::OneIteration(long, long, mozilla::AudioMixer*) [GraphRunner.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 86 + 0x16]
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b340
[task 2024-01-25T02:46:20.695Z] 02:46:20     INFO -      rip = 0x00007f88b220bf71
[task 2024-01-25T02:46:20.696Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.696Z] 02:46:20     INFO -  6  firefox-bin!mozilla::detail::ConditionVariableImpl::notify_one() [ConditionVariable_posix.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 93 + 0x4]
[task 2024-01-25T02:46:20.696Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b360
[task 2024-01-25T02:46:20.696Z] 02:46:20     INFO -      rip = 0x0000563bfcca9269
[task 2024-01-25T02:46:20.696Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -  7  libxul.so!mozilla::OffTheBooksCondVar::Notify() [CondVar.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 77]
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -  8  libxul.so!mozilla::TaskController::EnsureMainThreadTasksScheduled() [TaskController.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1056]
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -  9  libxul.so!mozilla::TaskController::MaybeInterruptTask(mozilla::Task*) [TaskController.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 993 + 0x32]
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b370
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -      rip = 0x00007f88b0274a97
[task 2024-01-25T02:46:20.697Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO - 10  libxul.so!mozilla::OffTheBooksMutex::Unlock() [Mutex.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 76]
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO - 11  libxul.so!mozilla::detail::BaseAutoLock<mozilla::Mutex&>::~BaseAutoLock() [Mutex.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 240]
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO - 12  libxul.so!mozilla::TaskController::AddTask(already_AddRefed<mozilla::Task>&&) [TaskController.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 478 + 0x7]
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b3a0
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -      rip = 0x00007f88b0274db5
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO - 13  firefox-bin!mozilla::detail::MutexImpl::unlock() [Mutex_posix.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 119 + 0x4]
[task 2024-01-25T02:46:20.698Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b410
[task 2024-01-25T02:46:20.699Z] 02:46:20     INFO -      rip = 0x0000563bfcca9c8b
[task 2024-01-25T02:46:20.699Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.699Z] 02:46:20     INFO - 14  libxul.so!mozilla::RefPtrTraits<nsIThreadObserver>::Release(nsIThreadObserver*) [RefPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 49]
[task 2024-01-25T02:46:20.699Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO - 15  libxul.so!nsCOMPtr<nsIThreadObserver>::~nsCOMPtr() [nsCOMPtr.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 344]
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO - 16  libxul.so!mozilla::ThreadEventQueue::PutEventInternal(already_AddRefed<nsIRunnable>&&, mozilla::EventQueuePriority, mozilla::ThreadEventQueue::NestedSink*) [ThreadEventQueue.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 148 + 0x8]
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b430
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO -      rip = 0x00007f88b0277aa1
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.700Z] 02:46:20     INFO - 17  libxul.so!mozilla::MediaTrackGraphImpl::OneIteration(long, long, mozilla::AudioMixer*) [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1546]
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO - 18  libxul.so!{virtual override thunk({offset(-16)}, mozilla::MediaTrackGraphImpl::OneIteration(long, long, mozilla::AudioMixer*))} [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 0 + 0x13]
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO -      rbp = 0x00007f88a67ecc24    rsp = 0x00007f88a663b4d0
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO -      rip = 0x00007f88b22e7f3d
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO - 19  libxul.so!<.plt ELF section in libxul.so> + 0x2930ff
[task 2024-01-25T02:46:20.701Z] 02:46:20     INFO -      rsp = 0x00007f88a663b4d8    rip = 0x00007f88b64c11b0
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO - 20  libxul.so!mozilla::AudioCallbackDriver::DataCallback(float const*, float*, long) [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 993 + 0x16]
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO -      rsp = 0x00007f88a663b4f0    rip = 0x00007f88b220aece
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO - 21  libc.so.6 + 0x166a7f
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO -      rsp = 0x00007f88a663b558    rip = 0x00007f88c2efaa80
[task 2024-01-25T02:46:20.702Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO - 22  ld-linux-x86-64.so.2 + 0x146e5
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO -      rsp = 0x00007f88a663b630    rip = 0x00007f88c3efb6e6
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO - 23  libnspr4.so!PR_SetCurrentThreadName [ptthread.c:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1692 + 0x10]
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO -      rsp = 0x00007f88a663b648    rip = 0x00007f88c40b51e9
[task 2024-01-25T02:46:20.703Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.704Z] 02:46:20     INFO - 24  libxul.so!mozilla::LogModuleManager::Print(char const*, mozilla::LogLevel, char const*, __va_list_tag*) [Logging.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 585]
[task 2024-01-25T02:46:20.704Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.704Z] 02:46:20     INFO - 25  libxul.so!mozilla::LogModule::Printv(mozilla::LogLevel, char const*, __va_list_tag*) const [Logging.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 884]
[task 2024-01-25T02:46:20.704Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.704Z] 02:46:20     INFO - 26  libxul.so!mozilla::detail::log_print(mozilla::LogModule const*, mozilla::LogLevel, char const*, ...) [Logging.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 62 + 0x25]
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO -      rsp = 0x00007f88a663b690    rip = 0x00007f88b01ee453
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO - 27  libdl.so.2 + 0x10e3
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO -      rsp = 0x00007f88a663b730    rip = 0x00007f88c3ac50e4
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.705Z] 02:46:20     INFO - 28  libc.so.6 + 0x16751e
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -      rsp = 0x00007f88a663b740    rip = 0x00007f88c2efb51f
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO - 29  libxul.so!<audioipc2_client::stream::CallbackServer as audioipc2::rpccore::Server>::process::{{closure}} [stream.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 111]
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO - 30  libxul.so!audioipc2_client::run_in_callback [lib.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 50]
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO - 31  libxul.so!<audioipc2_client::stream::CallbackServer as audioipc2::rpccore::Server>::process [stream.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 94]
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO - 32  libxul.so!<audioipc2::rpccore::ServerHandler<S> as audioipc2::rpccore::Handler>::consume [rpccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 370]
[task 2024-01-25T02:46:20.706Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO - 33  libxul.so!<audioipc2::ipccore::FramedDriver<T> as audioipc2::ipccore::Driver>::process_inbound [ipccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 624 + 0x4c7]
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO -      rsp = 0x00007f88a663b7b0    rip = 0x00007f88b4e06518
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO - 34  libpthread.so.0 + 0x125cf
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO -      rsp = 0x00007f88a663b7e0    rip = 0x00007f88c3cda5d0
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.707Z] 02:46:20     INFO - 35  libxul.so!core::intrinsics::copy_nonoverlapping [intrinsics.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 2690]
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO - 36  libxul.so!bytes::bytes_mut::BytesMut::extend_from_slice [bytes_mut.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 773]
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO - 37  libxul.so!<audioipc2::codec::LengthDelimitedCodec<In,Out> as audioipc2::codec::Codec>::encode [codec.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 199]
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO - 38  libxul.so!<audioipc2::ipccore::FramedDriver<T> as audioipc2::ipccore::Driver>::flush_outbound [ipccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 649 + 0x1fe]
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO -      rsp = 0x00007f88a663b860    rip = 0x00007f88b4e06e6d
[task 2024-01-25T02:46:20.708Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO - 39  libxul.so!audioipc2::ipccore::Connection::recv_inbound [ipccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 474]
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO - 40  libxul.so!audioipc2::ipccore::Connection::handle_event [ipccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 419]
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO - 41  libxul.so!audioipc2::ipccore::EventLoop::poll [ipccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 214 + 0x2ed]
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO -      rsp = 0x00007f88a663b910    rip = 0x00007f88b4df6ed2
[task 2024-01-25T02:46:20.709Z] 02:46:20     INFO -     Found by: stack scanning
(...)
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO - Thread 27 CubebOp~tion #1
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -  0  libc.so.6 + 0x11b959
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      rax = 0xfffffffffffffe00    rdx = 0x00000000ffffffff
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      rcx = 0x00007f88c2eaf959    rbx = 0x00007f88a6df77f0
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      rsi = 0x0000000000000089    rdi = 0x00007f88a6df7818
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      rbp = 0x00007f88c3cdc0f0    rsp = 0x00007f88a65f60f8
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -       r8 = 0x0000000000000000     r9 = 0x00000000ffffffff
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      r10 = 0x0000000000000000    r11 = 0x0000000000000246
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      r12 = 0x0000000000000000    r13 = 0x00007f88c2eaf940
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      r14 = 0x00007f88a6df7818    r15 = 0x00007f88a65f6118
[task 2024-01-25T02:46:20.742Z] 02:46:20     INFO -      rip = 0x00007f88c2eaf959
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -     Found by: given as instruction pointer in context
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -  1  libxul.so!std::sys::unix::futex::futex_wait [futex.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 62]
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -  2  libxul.so!std::sys_common::thread_parking::futex::Parker::park [futex.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 52]
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -  3  libxul.so!std::thread::park [mod.rs:82e1608dfa6e0b5569232559e3d385fea5a93112 : 1070 + 0x54]
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -      rsp = 0x00007f88a65f6100    rip = 0x00007f88b56d1e85
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -     Found by: stack scanning
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -  4  libxul.so!audioipc2::rpccore::Completion<T>::wait [rpccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 43]
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.743Z] 02:46:20     INFO -  5  libxul.so!audioipc2::rpccore::Proxy<Request,Response>::call [rpccore.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 167 + 0x11]
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      rbx = 0x00007f88a65f64c0    rbp = 0x00007f88a65f6440
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      rsp = 0x00007f88a65f6160    r12 = 0x0000000000000000
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      r13 = 0x00007f88c2e97f01    r14 = 0x00007f88a65f64f8
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      r15 = 0x00007f88a7b97c00    rip = 0x00007f88b4dfcc3d
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -  6  libxul.so!<audioipc2_client::context::ClientContext as cubeb_backend::traits::ContextOps>::min_latency [context.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 234]
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -  7  libxul.so!cubeb_backend::capi::capi_get_min_latency [capi.rs:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 120 + 0xd5]
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      rbx = 0x00007f88a65f65a4    rbp = 0x00007f88a65f6540
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      rsp = 0x00007f88a65f6450    r12 = 0x00007f88a65f6618
[task 2024-01-25T02:46:20.744Z] 02:46:20     INFO -      r13 = 0x00007f88a65f6758    r14 = 0x00007f88a65f64f8
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      r15 = 0x00007f88a6b34d00    rip = 0x00007f88b4dfd2a0
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -  8  libxul.so!cubeb_get_min_latency [cubeb.c:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 327 + 0x2f]
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      rbx = 0x00007f88a65f6618    rbp = 0x00007f88a65f6590
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      rsp = 0x00007f88a65f6550    r12 = 0x00007f88a65f6618
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      r13 = 0x00007f88a65f6758    r14 = 0x00007f88a65f65a4
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      r15 = 0x00007f88a6d89be8    rip = 0x00007f88b3867285
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -  9  libxul.so!mozilla::CubebUtils::GetCubebMTGLatencyInFrames(cubeb_stream_params*) [CubebUtils.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 613 + 0xd]
[task 2024-01-25T02:46:20.745Z] 02:46:20     INFO -      rbx = 0x00007f88a65f6618    rbp = 0x00007f88a65f65c0
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      rsp = 0x00007f88a65f65a0    r12 = 0x00007f88a65f6618
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      r13 = 0x00007f88a65f6758    r14 = 0x00007f88a65f65a4
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      r15 = 0x00007f88a6d89be8    rip = 0x00007f88b21b6ba9
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO - 10  libxul.so!mozilla::AudioCallbackDriver::Init(nsTString<char> const&) [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 611 + 0x7]
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      rbx = 0x00007f88a80098a0    rbp = 0x00007f88a65f68a0
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      rsp = 0x00007f88a65f65d0    r12 = 0x00007f88a65f6618
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      r13 = 0x00007f88a65f6758    r14 = 0x0000000000000003
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -      r15 = 0x00007f88a6d89be8    rip = 0x00007f88b2209b73
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.746Z] 02:46:20     INFO - 11  libxul.so!mozilla::AudioCallbackDriver::Start()::$_1::operator()() const [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 754]
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO - 12  libxul.so!mozilla::detail::RunnableFunction<mozilla::AudioCallbackDriver::Start()::$_1>::Run() [nsThreadUtils.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 548 + 0xf]
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      rbx = 0x00007f88a6de0a60    rbp = 0x00007f88a65f68b0
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      rsp = 0x00007f88a65f68b0    r12 = 0x0000000000000000
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      r13 = 0x00007f88a6de0af8    r14 = 0x00007f88a6d89bc0
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      r15 = 0x00007f88a6de0a90    rip = 0x00007f88b2268b84
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO - 13  libxul.so!nsThreadPool::Run() [nsThreadPool.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 341 + 0x8]
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      rbx = 0x00007f88a6de0a60    rbp = 0x00007f88a65f69d0
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      rsp = 0x00007f88a65f68c0    r12 = 0x0000000000000000
[task 2024-01-25T02:46:20.747Z] 02:46:20     INFO -      r13 = 0x00007f88a6de0af8    r14 = 0x00007f88a6d89bc0
[task 2024-01-25T02:46:20.748Z] 02:46:20     INFO -      r15 = 0x00007f88a6de0a90    rip = 0x00007f88b028fdf9
[task 2024-01-25T02:46:20.748Z] 02:46:20     INFO -     Found by: call frame info
(...)
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO - Thread 32 GraphRunner
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -  0  libpthread.so.0 + 0x1111d
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -      rax = 0xfffffffffffffe00    rdx = 0x0000000000000002
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -      rcx = 0x00007f88c3cd911d    rbx = 0x00007f88a8009e20
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -      rsi = 0x0000000000000080    rdi = 0x00007f88a889cd30
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -      rbp = 0x00007f88a629d0d0    rsp = 0x00007f88a629d018
[task 2024-01-25T02:46:20.799Z] 02:46:20     INFO -       r8 = 0x00007f88a889cd30     r9 = 0x0000000000000001
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -      r10 = 0x0000000000000000    r11 = 0x0000000000000202
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -      r12 = 0x00007f88a80095e0    r13 = 0x0000000000000000
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -      r14 = 0x0000000000000002    r15 = 0x00007f88a8009ed8
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -      rip = 0x00007f88c3cd911d
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -     Found by: given as instruction pointer in context
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -  1  libxul.so!mozilla::OffTheBooksMutex::Lock() [Mutex.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 66]
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -  2  libxul.so!mozilla::StaticMutex::Lock() [StaticMutex.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 39]
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -  3  libxul.so!mozilla::detail::BaseAutoLock<mozilla::StaticMutex&>::BaseAutoLock(mozilla::StaticMutex&) [Mutex.h:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 237]
[task 2024-01-25T02:46:20.800Z] 02:46:20     INFO -     Found by: inlining
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -  4  libxul.so!mozilla::CubebUtils::SandboxEnabled() [CubebUtils.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 693 + 0x4c]
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -      rbp = 0x00007f88a629d0f0    rsp = 0x00007f88a629d0e0
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -      rip = 0x00007f88b21b6f91
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -     Found by: previous frame's frame pointer
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -  5  libxul.so!mozilla::AudioCallbackDriver::AudioCallbackDriver(mozilla::GraphInterface*, mozilla::GraphDriver*, unsigned int, unsigned int, unsigned int, void const*, void const*, mozilla::AudioInputType) [GraphDriver.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 482 + 0x4]
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -      rbx = 0x00007f88a8009e20    rbp = 0x00007f88a629d140
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -      rsp = 0x00007f88a629d100    r14 = 0x0000000000000002
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -      rip = 0x00007f88b2209465
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.801Z] 02:46:20     INFO -  6  libxul.so!mozilla::MediaTrackGraphImpl::OpenAudioInputImpl(mozilla::DeviceInputTrack*) [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 775 + 0x1b]
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      rbx = 0x00007f88a6177500    rbp = 0x00007f88a629d1e0
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      rsp = 0x00007f88a629d150    r12 = 0x0000000000000002
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      r13 = 0x0000000000000002    r14 = 0x0000000000000000
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      r15 = 0x0000000000000001    rip = 0x00007f88b22e42cc
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -  7  libxul.so!mozilla::MediaTrackGraphImpl::OpenAudioInput(mozilla::DeviceInputTrack*)::Message::Run() [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 810 + 0xc]
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      rbx = 0x00007f88a6bfa7a0    rbp = 0x00007f88a629d330
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      rsp = 0x00007f88a629d1f0    r12 = 0x00007f88a629d350
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      r13 = 0x0000000000000003    r14 = 0x00007f88a629d1f8
[task 2024-01-25T02:46:20.802Z] 02:46:20     INFO -      r15 = 0x00007f88ad786256    rip = 0x00007f88b23027bd
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -  8  libxul.so!mozilla::MediaTrackGraphImpl::RunMessagesInQueue() [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1331 + 0x5]
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      rbx = 0x0000000000000002    rbp = 0x00007f88a629d5c0
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      rsp = 0x00007f88a629d340    r12 = 0x00007f88a629d350
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      r13 = 0x0000000000000003    r14 = 0x00007f88a6db9980
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      r15 = 0x00007f88ad786256    rip = 0x00007f88b22e696e
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -  9  libxul.so!mozilla::MediaTrackGraphImpl::OneIterationImpl(long, long, mozilla::AudioMixer*) [MediaTrackGraph.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 1584 + 0x7]
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      rbx = 0x00007f88a629d868    rbp = 0x00007f88a629d840
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      rsp = 0x00007f88a629d5d0    r12 = 0x0000000000000900
[task 2024-01-25T02:46:20.803Z] 02:46:20     INFO -      r13 = 0x0000000000001fa7    r14 = 0x00007f88a6177500
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -      r15 = 0x00007f88a8009698    rip = 0x00007f88b22e7c87
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -     Found by: call frame info
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO - 10  libxul.so!mozilla::GraphRunner::Run() [GraphRunner.cpp:dcfee8c5d4049863281695b2b43c7d74c31ebbd4 : 139 + 0x7]
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -      rbx = 0x00007f88a67ecbb0    rbp = 0x00007f88a629d9d0
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -      rsp = 0x00007f88a629d850    r12 = 0x00007f88a67ecc00
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -      r13 = 0x00007f88a67ecc58    r14 = 0x00007f88a629d868
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -      r15 = 0x00007f88a629d880    rip = 0x00007f88b220c232
[task 2024-01-25T02:46:20.804Z] 02:46:20     INFO -     Found by: call frame info
(...)
```

TL;DR
- Main thread in the Child calls [cubeb_stream_destroy because of a dropped AudioCallbackDriver ref](https://searchfox.org/mozilla-central/rev/a2709c2f0e31b2ad1a7b6447117626a34063fe57/dom/media/GraphDriver.h#29)
- CubebOperationThread in the Child [calls cubeb_get_min_latency under the `sMutex` lock](https://searchfox.org/mozilla-central/rev/a2709c2f0e31b2ad1a7b6447117626a34063fe57/dom/media/CubebUtils.cpp#594,613)
- The Parent is processing the cubeb_stream_destroy, but blocked on locking the pulseaudio mainloop
- The Parent will process the cubeb_get_min_latency after the cubeb_stream_destroy, because it's a message queue
- The Parent is holding the pulseaudio mainloop lock while in a data callback, which is blocked on a response from the Child
- The Data Callback RPC thread in the Child has handed off the data callback to the GraphRunner thread
- The GraphRunner thread in the Child is [blocked on locking `sMutex`](https://searchfox.org/mozilla-central/rev/a2709c2f0e31b2ad1a7b6447117626a34063fe57/dom/media/GraphDriver.cpp#446) that is held by CubebOperation thread per above

Fixing this deadlock is not hard. The bigger question is how to enforce some policy that ensures we don't hit a similar deadlock again. The even bigger question is why the [test harness wasn't able to crash and generate stacks](https://searchfox.org/mozilla-central/rev/24f9846b7d8ea0819edee7aafc51a39753f1619a/testing/mochitest/runtests.py#3849-3905) from both the parent and content processes. Manually making the content process crash in the right place was the real time sink here.

---

## Comment 2 by docfaraday@gmail.com
*2024-01-26T20:53:10Z*

With changes:
https://treeherder.mozilla.org/jobs?repo=try&revision=a65efd44cf3e9c74c5f938807abc7a8755d1ad2c
https://treeherder.mozilla.org/jobs?repo=try&revision=387acd7c4143503204cd1e89aee62c1bf4185072
https://treeherder.mozilla.org/jobs?repo=try&revision=0159f2ae679f667a517605802e3761c15e3ff6a2

Baseline:
https://treeherder.mozilla.org/jobs?repo=try&revision=9963fa96a6437cf9ed1e6233da6d411435fb8683

---

## Comment 3 by docfaraday@gmail.com
*2024-01-26T20:54:55Z*

Created attachment 9376736
Bug 1876526: Make sure AudioCallbackDriver is destroyed on the cubeb operation thread. r?pehrsons

---

## Comment 4 by docfaraday@gmail.com
*2024-01-31T16:01:37Z*

Created attachment 9377441
Bug 1876526: Make cubeb singleton refcounted. r?pehrsons



Depends on D199774

---

## Comment 5 by docfaraday@gmail.com
*2024-02-01T22:51:30Z*

Created attachment 9377819
Bug 1876526: Avoid holding the cubeb singleton mutex while calling into cubeb. r?pehrsons



Depends on D200178

---

## Comment 6 by docfaraday@gmail.com
*2024-02-01T23:04:30Z*

https://treeherder.mozilla.org/jobs?repo=try&revision=3716edf09c22ff96b73ee93cea707f94b1fec735
https://treeherder.mozilla.org/jobs?repo=try&revision=019c6d96c9f1bf16ece2131eb55c9edfc9a87945
https://treeherder.mozilla.org/jobs?repo=try&revision=cadf1dba081b2c685ffc7777eaf871323a19915c

---

## Comment 7 by docfaraday@gmail.com
*2024-02-02T01:31:49Z*

https://treeherder.mozilla.org/jobs?repo=try&revision=d5986ba1c12e42702e8d46d078c367a53214d82d
https://treeherder.mozilla.org/jobs?repo=try&revision=469ac9720dac7777b0579132bbbf1ba780f11a44
https://treeherder.mozilla.org/jobs?repo=try&revision=3c16f385983e854c5a2d4d76a3fd8fb279bcb5f2

---

## Comment 8 by docfaraday@gmail.com
*2024-02-02T12:53:59Z*

https://treeherder.mozilla.org/jobs?repo=try&revision=e28ce9ed79d34c7987f0496ec3a6609aae11f1c1
https://treeherder.mozilla.org/jobs?repo=try&revision=15853c65e464a393557bdea4b3efe1e7191e451d

---

## Comment 9 by docfaraday@gmail.com
*2024-02-05T15:14:43Z*

Seeing some oranges on gtest still. Trying to determine if they are new or not.

---

## Comment 10 by docfaraday@gmail.com
*2024-02-06T13:26:21Z*

https://treeherder.mozilla.org/jobs?repo=try&revision=0fb0564951fd7d71c936ede50ff292374dd462cc
https://treeherder.mozilla.org/jobs?repo=try&revision=56d24be7d59ad9ce1f1d32ffa8846f2eb07be1e4
https://treeherder.mozilla.org/jobs?repo=try&revision=42b72c52f6cd01141cebe27f9d9d396ca1ed2f71

---

## Comment 11 by docfaraday@gmail.com
*2024-02-06T14:44:53Z*

Try looks fine.

---

## Comment 12 by pulsebot@bmo.tld
*2024-02-07T15:40:12Z*

Pushed by bcampen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/60c24f7a2294
Make sure AudioCallbackDriver is destroyed on the cubeb operation thread. r=pehrsons
https://hg.mozilla.org/integration/autoland/rev/cd358cbc7365
Make cubeb singleton refcounted. r=pehrsons
https://hg.mozilla.org/integration/autoland/rev/2d60a4692649
Avoid holding the cubeb singleton mutex while calling into cubeb. r=pehrsons

---

## Comment 13 by ncsoregi@mozilla.com
*2024-02-07T19:31:46Z*

Backed out for causing crashes due to CubebDeviceEnumerator.cpp

* *backout:* https://hg.mozilla.org/integration/autoland/rev/d0b48f4fd80ad4a76182b57e04e07731809b285c
* *push:* https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&revision=2d60a4692649fd0392b2f9177c282265fd0fcc6d&selectedTaskRun=OaicOicVRd-kWXR-i5gqDA.0
* *failure log:* https://treeherder.mozilla.org/logviewer?job_id=446379266&repo=autoland&lineNumber=8738

```
[task 2024-02-07T17:47:28.487Z] 17:47:28     INFO - REFTEST PROCESS-CRASH | MOZ_ASSERT(mRawPtr != nullptr) (You can't dereference a NULL RefPtr with operator->().) [@ RefPtr<mozilla::CubebUtils::CubebHandle>::operator->] | dom/media/tests/crashtests/834100.html 
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Process type: content
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Process pid: 8724
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Mozilla crash reason: MOZ_ASSERT(mRawPtr != nullptr) (You can't dereference a NULL RefPtr with operator->().)
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Crash dump filename: C:\Users\task_170732704972757\AppData\Local\Temp\tmpbnht3d5z.mozrunner\minidumps\18b4eeb4-79ee-4729-aac4-ed4d559458f4.dmp
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Operating system: Windows NT
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO -                   10.0.22621
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - CPU: amd64
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO -      family 6 model 106 stepping 6
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO -      8 CPUs
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - 
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Crash reason:  EXCEPTION_BREAKPOINT
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Crash address: 0x00007fff10989865
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Crashing instruction: `int 0x3`
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - No memory accessed by instruction
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - Process uptime: 181 seconds
[task 2024-02-07T17:47:28.488Z] 17:47:28     INFO - 
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO - Thread 39 MediaSupervisor #3 (crashed)
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -  0  xul.dll!RefPtr<mozilla::CubebUtils::CubebHandle>::operator->() const [RefPtr.h:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 342]
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -     Found by: inlining
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -  1  xul.dll!mozilla::CubebDeviceEnumerator::CubebDeviceEnumerator::<lambda_2>::operator()() const [CubebDeviceEnumerator.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 81 + 0x56]
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rax = 0x00007fff16583a1e    rdx = 0x0000000000000000
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rcx = 0x00007fff452a6d48    rbx = 0x000001ea92dd9108
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rsi = 0x000001ea92dd9040    rdi = 0x00007fff16579321
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rbp = 0xaaaaaaaaaaaaaaaa    rsp = 0x0000000fe323eb90
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -       r8 = 0x000000000000000e     r9 = 0x00007fff50a5ebf8
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      r10 = 0x00007fff508d0000    r11 = 0x0000000fe323e140
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      r12 = 0x00007fff165e21b0    r13 = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      r14 = 0x00007fff16f577c0    r15 = 0x00007fff452061a0
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rip = 0x00007fff10989865
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -     Found by: given as instruction pointer in context
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -  2  xul.dll!mozilla::mscom::EnsureMTA::EnsureMTA(mozilla::CubebDeviceEnumerator::CubebDeviceEnumerator::<lambda_2>&&, mozilla::mscom::EnsureMTA::Option) [EnsureMTA.h:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 66]
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -     Found by: inlining
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -  3  xul.dll!mozilla::CubebDeviceEnumerator::CubebDeviceEnumerator() [CubebDeviceEnumerator.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 59 + 0x12]
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rbx = 0x000001ea92dd9108    rsi = 0x000001ea92dd9040
[task 2024-02-07T17:47:28.489Z] 17:47:28     INFO -      rbp = 0xaaaaaaaaaaaaaaaa    rsp = 0x0000000fe323ebe0
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r12 = 0x00007fff165e21b0    r13 = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r14 = 0x00007fff16f577c0    r15 = 0x00007fff452061a0
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rip = 0x00007fff1098825e
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -  4  xul.dll!mozilla::CubebDeviceEnumerator::GetInstance() [CubebDeviceEnumerator.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 32 + 0x7]
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rbx = 0x00007fff10989e30    rsi = 0x000001ea92dd9040
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rdi = 0x000001ea98ff8b90    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rsp = 0x0000000fe323ec60    r12 = 0x000001ea959bc040
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x000001ea98ff8b98
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff10988059
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -  5  xul.dll!mozilla::GetEnumerator() [MediaEngineWebRTC.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 34]
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -     Found by: inlining
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -  6  xul.dll!mozilla::MediaEngineWebRTC::MediaEngineWebRTC() [MediaEngineWebRTC.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 44 + 0x4]
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rbx = 0x00007fff10989e30    rsi = 0x000001ea98ff8b80
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rbp = 0xaaaaaaaaaaaaaaaa    rsp = 0x0000000fe323ec90
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r12 = 0x000001ea959bc040    r13 = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      r14 = 0x000001ea98ff8b98    r15 = 0x0000000000000000
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -      rip = 0x00007fff10989b9c
[task 2024-02-07T17:47:28.490Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -  7  xul.dll!mozilla::MediaManager::GetBackend() [MediaManager.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 3312 + 0x7]
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rbx = 0x000001ea98ff8b80    rsi = 0x000001ea92dbdc10
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rdi = 0x0000000000000000    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rsp = 0x0000000fe323ed20    r12 = 0x000001ea959bc040
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff1032c9dc
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -  8  xul.dll!mozilla::MediaManager::EnumerateRawDevices(mozilla::MediaManager::EnumerationParams) [MediaManager.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 2105 + 0x7]
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rbx = 0x000001ea8b78ff90    rsi = 0x0000000fe323eea8
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rdi = 0x0000000fe323eeb0    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rsp = 0x0000000fe323ed90    r12 = 0x000001ea959bc040
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff1032b9ed
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -  9  xul.dll!mozilla::MediaManager::MaybeRequestPermissionAndEnumerateRawDevices::<lambda_103>::operator()::<lambda_1>::operator()() [MediaManager.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 2082]
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -     Found by: inlining
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO - 10  xul.dll!mozilla::detail::ProxyFunctionRunnable<`lambda at /builds/worker/checkouts/gecko/dom/media/MediaManager.cpp:2081:37',mozilla::MozPromise<RefPtr<mozilla::media::Refcountable<nsTArray<RefPtr<mozilla::MediaDevice> > > >,RefPtr<mozilla::MediaMgrError>,1> >::Run() [MozPromise.h:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 1690 + 0x113]
[task 2024-02-07T17:47:28.491Z] 17:47:28     INFO -      rbx = 0x000001ea8b78ff90    rsi = 0x000001ea9461d4c0
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rdi = 0x0000000fe323eea8    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rsp = 0x0000000fe323ee70    r12 = 0x000001ea959bc040
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff103e44d7
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO - 11  xul.dll!mozilla::TaskQueue::Runner::Run() [TaskQueue.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 257 + 0xc]
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rbx = 0x000001ea959bc040    rsi = 0x000001ea95167818
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rdi = 0x000001ea951677f0    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rsp = 0x0000000fe323f020    r12 = 0x000001ea959bc040
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff0cd14598
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO - 12  xul.dll!nsThreadPool::Run() [nsThreadPool.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 341 + 0xc]
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rbx = 0x0000000000000000    rsi = 0x000001ea959a4320
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rdi = 0x000001ea959a4358    rbp = 0xaaaaaaaaaaaaaaaa
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rsp = 0x0000000fe323f170    r12 = 0x0000000fe323f250
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      r15 = 0x0000008bb2c97000    rip = 0x00007fff0cd45030
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO - 13  xul.dll!nsThread::ProcessNextEvent(bool, bool*) [nsThread.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 1193 + 0x11]
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rbx = 0x0000000000000000    rsi = 0x000001ea954cf850
[task 2024-02-07T17:47:28.492Z] 17:47:28     INFO -      rdi = 0x0000000fe323f59f    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rsp = 0x0000000fe323f380    r12 = 0x00000000ffffffff
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r13 = 0xaaaaaaaaaaaaaaaa    r14 = 0x000001ea954cf9a0
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff0cd3ae09
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO - 14  xul.dll!NS_ProcessNextEvent(nsIThread*, bool) [nsThreadUtils.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 480 + 0x16]
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rbx = 0x0000000000000000    rsi = 0x000001ea8b7871c0
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rdi = 0x0000000fe323f720    rbp = 0x0000000fe323f650
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rsp = 0x0000000fe323f570    r12 = 0x000001ea926fce38
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r13 = 0x000001ea926fce48    r14 = 0x000001ea8b7871f0
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r15 = 0x0000000fe323f5e8    rip = 0x00007fff0cd423d5
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO - 15  xul.dll!mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) [MessagePump.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 300 + 0x9]
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rbx = 0x000001ea954cf850    rsi = 0x000001ea8b7871c0
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rbp = 0x0000000fe323f650    rsp = 0x0000000fe323f5c0
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r12 = 0x000001ea926fce38    r13 = 0x000001ea926fce48
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      r14 = 0x000001ea8b7871f0    r15 = 0x0000000fe323f5e8
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rip = 0x00007fff0d84b36e
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO - 16  xul.dll!MessageLoop::RunHandler() [message_loop.cc:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 363 + 0x7]
[task 2024-02-07T17:47:28.493Z] 17:47:28     INFO -      rbx = 0x0000000fe323f720    rsi = 0x0000000fe323f720
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rdi = 0x000001ea946991a8    rbp = 0x0000000fe323f650
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rsp = 0x0000000fe323f630    r12 = 0x000001ea926fce38
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r13 = 0x000001ea926fce48    r14 = 0x00007fff1c7b5b09
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r15 = 0x00007fff1c7b5bc5    rip = 0x00007fff0d7cc9d0
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO - 17  xul.dll!MessageLoop::Run() [message_loop.cc:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 345 + 0x4]
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rbx = 0x0000000fe323f720    rsi = 0x000001ea946991a0
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rdi = 0x000001ea946991a8    rbp = 0x0000000000000012
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rsp = 0x0000000fe323f680    r12 = 0x000001ea926fce38
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r13 = 0x000001ea926fce48    r14 = 0x00007fff1c7b5b09
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r15 = 0x00007fff1c7b5bc5    rip = 0x00007fff0d7cc88f
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO - 18  xul.dll!nsThread::ThreadFunc(void*) [nsThread.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 370 + 0x7]
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rbx = 0x0000000fe323f720    rbp = 0x0000000000000012
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rsp = 0x0000000fe323f6d0    r12 = 0x000001ea926fce38
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r13 = 0x000001ea926fce48    r14 = 0x00007fff1c7b5b09
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      r15 = 0x00007fff1c7b5bc5    rip = 0x00007fff0cd35d3b
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO - 19  nss3.dll!_PR_NativeRunThread(void*) [pruthr.c:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 399 + 0xd]
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rbx = 0x00007fff1c7b5be4    rsi = 0x000001ea926fcd00
[task 2024-02-07T17:47:28.494Z] 17:47:28     INFO -      rdi = 0x00007fff1c8215d0    rbp = 0x00007fff1c81ec10
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rsp = 0x0000000fe323f8e0    r12 = 0x000001ea926fce38
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r13 = 0x000001ea926fce48    r14 = 0x00007fff1c7b5b09
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r15 = 0x00007fff1c7b5bc5    rip = 0x00007fff1c660161
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO - 20  nss3.dll!pr_root(void*) [w95thred.c:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 139 + 0xc]
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rbx = 0x000001ea8dbe18a0    rsi = 0x000001ea8dbe18a0
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rdi = 0x00007fff4dc792d0    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rsp = 0x0000000fe323f960    r12 = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff1c6511c1
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO - 21  ucrtbase.dll!thread_start<unsigned int (__cdecl*)(void *),1> + 0x92
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rbx = 0x000001ea8dbe18a0    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rsp = 0x0000000fe323f990    r12 = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff4dc79363
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO - 22  kernel32.dll!BaseThreadInitThunk + 0x1c
[task 2024-02-07T17:47:28.495Z] 17:47:28     INFO -      rbx = 0x000001ea8dbe18a0    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO -      rsp = 0x0000000fe323f9c0    r12 = 0x0000000000000000
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff4f99257d
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO - 23  mozglue.dll!mozilla::interceptor::FuncHook<mozilla::interceptor::WindowsDllInterceptor<mozilla::interceptor::VMSharingPolicyShared>,void (*)(int, void *, void *)>::operator()(int&, void*&, void*&) const [nsWindowsDllInterceptor.h:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 150]
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO -     Found by: inlining
[task 2024-02-07T17:47:28.496Z] 17:47:28     INFO - 24  mozglue.dll!patched_BaseThreadInitThunk(int, void*, void*) [WindowsDllBlocklist.cpp:2d60a4692649fd0392b2f9177c282265fd0fcc6d : 561 + 0x14]
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rbx = 0x0000000000000000    rsi = 0x000001ea8dbe18a0
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rdi = 0x00007fff4dc792d0    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rsp = 0x0000000fe323f9f0    r12 = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff4521e925
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO - 25  ntdll.dll!RtlUserThreadStart + 0x27
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rbx = 0x0000000000000000    rsi = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rdi = 0x0000000000000000    rbp = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      rsp = 0x0000000fe323fa60    r12 = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      r13 = 0x0000000000000000    r14 = 0x0000000000000000
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -      r15 = 0x0000000000000000    rip = 0x00007fff5092aa78
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO -     Found by: call frame info
[task 2024-02-07T17:47:28.497Z] 17:47:28     INFO - 
```

---

## Comment 14 by pulsebot@bmo.tld
*2024-02-07T22:05:19Z*

Backout by ncsoregi@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d5e66d2f63ce
Backed out 3 changesets for causing crashes due to CubebDeviceEnumerator.cpp. CLOSED TREE

---

## Comment 15 by pulsebot@bmo.tld
*2024-02-08T15:10:45Z*

Pushed by bcampen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fe2c2e89b91d
Make sure AudioCallbackDriver is destroyed on the cubeb operation thread. r=pehrsons
https://hg.mozilla.org/integration/autoland/rev/989f0a85b641
Make cubeb singleton refcounted. r=pehrsons
https://hg.mozilla.org/integration/autoland/rev/93879670d147
Avoid holding the cubeb singleton mutex while calling into cubeb. r=pehrsons

---

## Comment 16 by abutkovits@mozilla.com
*2024-02-09T09:41:11Z*

https://hg.mozilla.org/mozilla-central/rev/fe2c2e89b91d
https://hg.mozilla.org/mozilla-central/rev/989f0a85b641
https://hg.mozilla.org/mozilla-central/rev/93879670d147

---
