# Comments for MOZILLA-1925378

## Comment 0 by jmaher@mozilla.com
*2024-10-17T20:14:36Z*

backed on out [autoland](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=pending%2Crunning%2Csuccess%2Ctestfailed%2Cbusted%2Cexception&fromchange=8341f229117bd46c3787d83ca8f0e4258314a45f&searchStr=linux%2C18.04%2Cx64%2Cwebrender%2Ctsan%2Copt%2Ctest-linux1804-64-tsan-qr%2Fopt-marionette%2Cmn1&tochange=b8170b32208ce0028dff918d744882499e489422&selectedTaskRun=Q_5dKHnvRiC7HbUKGuHTEA.0), reproduced on [try](https://treeherder.mozilla.org/jobs?repo=try&tier=1%2C2%2C3&revision=a6e04f773c9986308af7bb7b058280be9b0ec43c), we have a tsan failure:
`ThreadSanitizer: data race /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.h:72:35 in ProfileResetCleanupAsyncTask::Run()`

```
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO - TEST-UNEXPECTED-ERROR | browser/components/migration/tests/marionette/test_refresh_firefox.py TestFirefoxRefresh.testFxANoSync | socket.timeout: Process unexpectedly quit without restarting (exit code: 0)
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO - Traceback (most recent call last):
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_harness/marionette_test/testcases.py", line 198, in run
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -     testMethod()
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/tests/marionette/tests/browser/components/migration/tests/marionette/test_refresh_firefox.py", line 708, in testFxANoSync
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -     this_cleanup = self.doReset()
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/tests/marionette/tests/browser/components/migration/tests/marionette/test_refresh_firefox.py", line 648, in doReset
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -     self.marionette.restart(clean=False, in_app=True)
[task 2024-10-17T18:38:43.693Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/decorators.py", line 24, in _
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -     return func(*args, **kwargs)
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 1290, in restart
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -     reraise(
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/six.py", line 718, in reraise
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -     raise value.with_traceback(tb)
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 1271, in restart
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -     self.raise_for_port(timeout=timeout_restart, check_process_status=False)
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -   File "/builds/worker/workspace/build/venv/lib/python3.8/site-packages/marionette_driver/marionette.py", line 744, in raise_for_port
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO -     raise socket.timeout(
[task 2024-10-17T18:38:43.694Z] 18:38:43     INFO - TEST-INFO took 493526ms
```

I am filing this so we can turn on the rest of the tests and keep looking for regressions.

---

## Comment 1 by jcristau@mozilla.com
*2024-10-18T08:00:04Z*

The full tsan trace is:
```
[task 2024-10-10T20:21:59.217Z] 20:21:59     INFO -  WARNING: ThreadSanitizer: data race (pid=856)
[task 2024-10-10T20:21:59.222Z] 20:21:59     INFO -    Write of size 1 at 0x7fd2c0614b60 by thread T55:
[task 2024-10-10T20:21:59.223Z] 20:21:59     INFO -      #0 ProfileResetCleanupAsyncTask::Run() /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.h:72:35 (libxul.so+0x96ef04e) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.224Z] 20:21:59     INFO -      #1 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35de7dd) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.224Z] 20:21:59     INFO -      #2 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35e4a94) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.225Z] 20:21:59     INFO -      #3 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40b144e) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.226Z] 20:21:59     INFO -      #4 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x402f648) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.226Z] 20:21:59     INFO -      #5 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x402f648)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #6 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x402f648)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #7 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35da3a3) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #8 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: 66151dc9f780dc598c5a94fd924ebd9e2138032d)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -    Previous read of size 1 at 0x7fd2c0614b60 by main thread:
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #0 operator() /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.cpp:135:39 (libxul.so+0x96eeae7) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #1 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.cpp:135:24)> /builds/worker/workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:175:11 (libxul.so+0x96eeae7)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #2 ProfileResetCleanup(nsToolkitProfileService*, nsIToolkitProfile*) /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.cpp:134:5 (libxul.so+0x96eeae7)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #3 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5498:13 (libxul.so+0x96fc376) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #4 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6021:8 (libxul.so+0x96fd7eb) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #5 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6093:21 (libxul.so+0x96fdfed) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #6 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:49:12 (libxul.so+0x970e922) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #7 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:233:22 (firefox-bin+0x1404df) (BuildId: b86168c6260e174ee067938b1539e9578df7b0bc)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #8 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:470:16 (firefox-bin+0x1404df)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -    Location is global 'gProfileResetCleanupCompleted' of size 1 at 0x7fd2c0614b60 (libxul.so+0xcc98b60)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -    Thread T55 'ResetCleanup' (tid=937, running) created by main thread at:
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc1c7b) (BuildId: b86168c6260e174ee067938b1539e9578df7b0bc)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x4219e) (BuildId: 66151dc9f780dc598c5a94fd924ebd9e2138032d)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x374a4) (BuildId: 66151dc9f780dc598c5a94fd924ebd9e2138032d)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x35dbb97) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:606:22 (libxul.so+0x35e3702) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x35eb01c) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #6 NS_NewNamedThread<13UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:87:10 (libxul.so+0x96ee5bb) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #7 ProfileResetCleanup(nsToolkitProfileService*, nsIToolkitProfile*) /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.cpp:126:8 (libxul.so+0x96ee5bb)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #8 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5498:13 (libxul.so+0x96fc376) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #9 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6021:8 (libxul.so+0x96fd7eb) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #10 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6093:21 (libxul.so+0x96fdfed) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #11 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:49:12 (libxul.so+0x970e922) (BuildId: 11376e6bd800b601a6c73bee4a285ec9599bd30c)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #12 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:233:22 (firefox-bin+0x1404df) (BuildId: b86168c6260e174ee067938b1539e9578df7b0bc)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -      #13 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:470:16 (firefox-bin+0x1404df)
[task 2024-10-10T20:21:59.227Z] 20:21:59     INFO -  SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/toolkit/xre/ProfileReset.h:72:35 in ProfileResetCleanupAsyncTask::Run()
```

---

## Comment 2 by dtownsend@mozilla.com
*2024-10-18T08:41:08Z*

Created attachment 9431786
Bug 1925378: Move accesses to `gProfileResetCleanupCompleted` to be main thread only. r=jhirsch!

---

## Comment 3 by pulsebot@bmo.tld
*2024-10-21T16:15:14Z*

Pushed by nfay@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/2abd9ef54e13
Move accesses to `gProfileResetCleanupCompleted` to be main thread only. r=jhirsch

---

## Comment 4 by nfay@mozilla.com
*2024-10-21T16:19:16Z*

https://hg.mozilla.org/mozilla-central/rev/2abd9ef54e13

---
