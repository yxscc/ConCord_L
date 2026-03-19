# Comments for MOZILLA-1951971

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-03-05T15:45:22Z*

**Filed by:** chorotan [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=497686093&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/OMoy4j1NSPqEQkAjm6Taog/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2025-03-05T14:50:21.182Z] 14:50:21     INFO -  TEST-PASS | cubeb.individual_methods | test completed (time: 0ms)
[task 2025-03-05T14:50:21.182Z] 14:50:21     INFO -  TEST-START | cubeb.resampler_typical_uses
[task 2025-03-05T14:53:46.570Z] 14:53:46     INFO -  ==================
[task 2025-03-05T14:53:46.570Z] 14:53:46     INFO -  WARNING: ThreadSanitizer: data race (pid=979)
[task 2025-03-05T14:53:46.570Z] 14:53:46     INFO -    Write of size 8 at 0x7ffe313afcb8 by main thread:
[task 2025-03-05T14:53:46.571Z] 14:53:46     INFO -      #0 pthread_cond_destroy /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1315:3 (firefox-bin+0xcb240) (BuildId: 4340450fd0c96ac15b0a5574b764fd4a0a555d3b)
[task 2025-03-05T14:53:46.571Z] 14:53:46     INFO -      #1 cubeb_resampler_typical_uses_Test::TestBody() /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1554:1 (libxul.so+0x391b777) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.572Z] 14:53:46     INFO -      #2 HandleExceptionsInMethodIfSupported<testing::Test, void> /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x4426b33) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.572Z] 14:53:46     INFO -      #3 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2739:5 (libxul.so+0x4426b33)
[task 2025-03-05T14:53:46.573Z] 14:53:46     INFO -      #4 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2885:11 (libxul.so+0x44282a7) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.573Z] 14:53:46     INFO -      #5 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3063:30 (libxul.so+0x4429914) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.573Z] 14:53:46     INFO -      #6 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:6054:44 (libxul.so+0x44485ac) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.574Z] 14:53:46     INFO -      #7 HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool> /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x444767a) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.574Z] 14:53:46     INFO -      #8 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5594:10 (libxul.so+0x444767a)
[task 2025-03-05T14:53:46.574Z] 14:53:46     INFO -      #9 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2336:73 (libxul.so+0x43fe4d0) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.575Z] 14:53:46     INFO -      #10 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:172:10 (libxul.so+0x43fe4d0)
[task 2025-03-05T14:53:46.575Z] 14:53:46     INFO -      #11 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4781:16 (libxul.so+0xc315398) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.576Z] 14:53:46     INFO -      #12 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6081:12 (libxul.so+0xc31c932) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.576Z] 14:53:46     INFO -      #13 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6179:21 (libxul.so+0xc31d1ad) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.577Z] 14:53:46     INFO -      #14 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:50:12 (libxul.so+0xc32baf2) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.577Z] 14:53:46     INFO -      #15 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:232:22 (firefox-bin+0x14d365) (BuildId: 4340450fd0c96ac15b0a5574b764fd4a0a555d3b)
[task 2025-03-05T14:53:46.578Z] 14:53:46     INFO -      #16 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:464:16 (firefox-bin+0x14d365)
[task 2025-03-05T14:53:46.578Z] 14:53:46     INFO -    Previous read of size 8 at 0x7ffe313afcb8 by thread T420:
[task 2025-03-05T14:53:46.579Z] 14:53:46     INFO -      #0 pthread_cond_signal /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1301:3 (firefox-bin+0xcaeff) (BuildId: 4340450fd0c96ac15b0a5574b764fd4a0a555d3b)
[task 2025-03-05T14:53:46.579Z] 14:53:46     INFO -      #1 std::condition_variable::notify_one() <null> (libstdc++.so.6+0xb78d8) (BuildId: f2119a44a99758114620c8e9d8e243d7094f77f6)
[task 2025-03-05T14:53:46.580Z] 14:53:46     INFO -      #2 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x391d3a6) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.580Z] 14:53:46     INFO -      #3 ThreadPool::ThreadPool(unsigned long)::'lambda'()::operator()() const /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1379:11 (libxul.so+0x391d3a6)
[task 2025-03-05T14:53:46.581Z] 14:53:46     INFO -      #4 __invoke_impl<void, (lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x391d079) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.581Z] 14:53:46     INFO -      #5 __invoke<(lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x391d079)
[task 2025-03-05T14:53:46.581Z] 14:53:46     INFO -      #6 _M_invoke<0UL> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/thread:244:13 (libxul.so+0x391d079)
[task 2025-03-05T14:53:46.582Z] 14:53:46     INFO -      #7 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/thread:253:11 (libxul.so+0x391d079)
[task 2025-03-05T14:53:46.582Z] 14:53:46     INFO -      #8 std::thread::_State_impl<std::thread::_Invoker<std::tuple<ThreadPool::ThreadPool(unsigned long)::'lambda'()>>>::_M_run() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/thread:196:13 (libxul.so+0x391d079)
[task 2025-03-05T14:53:46.583Z] 14:53:46     INFO -      #9 std::StateWrapper::_M_run() /builds/worker/checkouts/gecko/dom/geolocation/Geolocation.cpp:294:15 (libxul.so+0x972d6db) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.584Z] 14:53:46     INFO -      #10 <null> <null> (libstdc++.so.6+0xbda4f) (BuildId: f2119a44a99758114620c8e9d8e243d7094f77f6)
[task 2025-03-05T14:53:46.584Z] 14:53:46     INFO -    Location is stack of main thread.
[task 2025-03-05T14:53:46.584Z] 14:53:46     INFO -    Location is global '??' at 0x7ffe31393000 ([stack]+0x1ccb8)
[task 2025-03-05T14:53:46.584Z] 14:53:46     INFO -    Thread T420 (tid=1610, running) created by main thread at:
[task 2025-03-05T14:53:46.585Z] 14:53:46     INFO -      #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc9a11) (BuildId: 4340450fd0c96ac15b0a5574b764fd4a0a555d3b)
[task 2025-03-05T14:53:46.585Z] 14:53:46     INFO -      #1 std::thread::_M_start_thread(std::shared_ptr<std::thread::_Impl_base>, void (*)()) <null> (libstdc++.so.6+0xbdb63) (BuildId: f2119a44a99758114620c8e9d8e243d7094f77f6)
[task 2025-03-05T14:53:46.586Z] 14:53:46     INFO -      #2 thread<(lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28), void> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/thread:131:9 (libxul.so+0x391b9ff) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.586Z] 14:53:46     INFO -      #3 construct<std::thread, (lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/ext/new_allocator.h:136:23 (libxul.so+0x391b9ff)
[task 2025-03-05T14:53:46.587Z] 14:53:46     INFO -      #4 construct<std::thread, (lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/alloc_traits.h:475:8 (libxul.so+0x391b9ff)
[task 2025-03-05T14:53:46.587Z] 14:53:46     INFO -      #5 emplace_back<(lambda at /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:28)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/vector.tcc:103:6 (libxul.so+0x391b9ff)
[task 2025-03-05T14:53:46.588Z] 14:53:46     INFO -      #6 ThreadPool::ThreadPool(unsigned long) /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1368:15 (libxul.so+0x391b9ff)
[task 2025-03-05T14:53:46.588Z] 14:53:46     INFO -      #7 cubeb_resampler_typical_uses_Test::TestBody() /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1527:14 (libxul.so+0x391b428) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.589Z] 14:53:46     INFO -      #8 HandleExceptionsInMethodIfSupported<testing::Test, void> /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x4426b33) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.589Z] 14:53:46     INFO -      #9 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2739:5 (libxul.so+0x4426b33)
[task 2025-03-05T14:53:46.589Z] 14:53:46     INFO -      #10 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2885:11 (libxul.so+0x44282a7) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.590Z] 14:53:46     INFO -      #11 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3063:30 (libxul.so+0x4429914) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.590Z] 14:53:46     INFO -      #12 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:6054:44 (libxul.so+0x44485ac) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.590Z] 14:53:46     INFO -      #13 HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool> /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x444767a) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.591Z] 14:53:46     INFO -      #14 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5594:10 (libxul.so+0x444767a)
[task 2025-03-05T14:53:46.591Z] 14:53:46     INFO -      #15 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2336:73 (libxul.so+0x43fe4d0) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.591Z] 14:53:46     INFO -      #16 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:172:10 (libxul.so+0x43fe4d0)
[task 2025-03-05T14:53:46.592Z] 14:53:46     INFO -      #17 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4781:16 (libxul.so+0xc315398) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.592Z] 14:53:46     INFO -      #18 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6081:12 (libxul.so+0xc31c932) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.593Z] 14:53:46     INFO -      #19 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6179:21 (libxul.so+0xc31d1ad) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.593Z] 14:53:46     INFO -      #20 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:50:12 (libxul.so+0xc32baf2) (BuildId: 3c53dffc27201bea001fa63c7b50e869ca0a64db)
[task 2025-03-05T14:53:46.593Z] 14:53:46     INFO -      #21 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:232:22 (firefox-bin+0x14d365) (BuildId: 4340450fd0c96ac15b0a5574b764fd4a0a555d3b)
[task 2025-03-05T14:53:46.594Z] 14:53:46     INFO -      #22 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:464:16 (firefox-bin+0x14d365)
[task 2025-03-05T14:53:46.594Z] 14:53:46     INFO -  SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/media/libcubeb/test/test_resampler.cpp:1554:1 in cubeb_resampler_typical_uses_Test::TestBody()
[task 2025-03-05T14:53:46.594Z] 14:53:46     INFO -  ==================
[task 2025-03-05T14:53:46.596Z] 14:53:46     INFO -  gtest INFO | gtest | process wait complete, returncode=-6
[task 2025-03-05T14:53:46.596Z] 14:53:46     INFO -  mozcrash checking /builds/worker/workspace/build/tests/gtest for minidumps...
[task 2025-03-05T14:53:46.597Z] 14:53:46  WARNING -  gtest TEST-UNEXPECTED-FAIL | gtest | test failed with return code -6
[task 2025-03-05T14:53:46.598Z] 14:53:46     INFO -  gtest INFO | rungtests.py exits with code 1
[task 2025-03-05T14:53:46.622Z] 14:53:46     INFO - Return code: 1
[task 2025-03-05T14:53:46.622Z] 14:53:46    ERROR - No tests run or test summary not found
[task 2025-03-05T14:53:46.622Z] 14:53:46     INFO - TinderboxPrint: gtest-gtest<br/><em class="testfail">T-FAIL</em>
[task 2025-03-05T14:53:46.623Z] 14:53:46  WARNING - setting return code to 2
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - The gtest suite: gtest ran with return status: FAILURE
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running post-action listener: _package_coverage_data
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running post-action listener: _resource_record_post_action
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running post-action listener: process_java_coverage_data
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - [mozharness: 2025-03-05 14:53:46.623491Z] Finished run-tests step (success)
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - [mozharness: 2025-03-05 14:53:46.623547Z] Running uninstall step.
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running pre-action listener: _resource_record_pre_action
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running main action method: uninstall
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Skipping uninstall for non-MSIX test
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running post-action listener: _resource_record_post_action
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - [mozharness: 2025-03-05 14:53:46.623785Z] Finished uninstall step (success)
[task 2025-03-05T14:53:46.623Z] 14:53:46     INFO - Running post-run listener: _resource_record_post_run
[task 2025-03-05T14:53:46.752Z] 14:53:46     INFO - Validating Perfherder data against /builds/worker/workspace/mozharness/external_tools/performance-artifact-schema.json
[task 2025-03-05T14:53:46.754Z] 14:53:46     INFO - PERFHERDER_DATA: {"framework": {"name": "job_resource_usage"}, "suites": [{"name": "gtest.gtest.overall", "extraOptions": ["taskcluster-projects/887720501152/machineTypes/c2-standard-4"], "subtests": [{"name": "cpu_percent", "value": 74.91194444444444}, {"name": "io_write_bytes", "value": 2701271040}, {"name": "io.read_bytes", "value": 12288}, {"name": "io_write_time", "value": 2970676}, {"name": "io_read_time", "value": 536}]}, {"name": "gtest.gtest.start-pulseaudio", "subtests": [{"name": "time", "value": 0.015510765000044557}, {"name": "cpu_percent", "value": 0}]}, {"name": "gtest.gtest.install", "subtests": [{"name": "time", "value": 18.88012704700003}, {"name": "cpu_percent", "value": 25.183155080213904}]}, {"name": "gtest.gtest.stage-files", "subtests": [{"name": "time", "value": 1.8725724869999567}, {"name": "cpu_percent", "value": 8.69027777777778}]}, {"name": "gtest.gtest.run-tests", "subtests": [{"name": "time", "value": 267.21514434900007}, {"name": "cpu_percent", "value": 78.89409618263473}]}, {"name": "gtest.gtest.uninstall", "subtests": [{"name": "time", "value": 0.00015397499998925923}, {"name": "cpu_percent", "value": 0}]}]}
```

---

## Comment 1 by continuation@gmail.com
*2025-03-05T21:09:39Z*

This is happening in a gtest (that I don't see on inbound or m-c???) so probably not a security problem but I'll leave it hidden for now.

---

## Comment 2 by continuation@gmail.com
*2025-03-10T15:03:30Z*

Fixed by backout, I presume.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2025-03-10T21:42:33Z*

Set release status flags based on info from the regressing bug 1940319

---

## Comment 4 by dveditz@mozilla.com
*2025-08-07T21:42:51Z*

*** Bug 1952418 has been marked as a duplicate of this bug. ***

---
