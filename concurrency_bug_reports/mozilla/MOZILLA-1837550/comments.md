# Comments for MOZILLA-1837550

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-06-09T00:52:28Z*

Found while attempting to enable TSAN for GTests. Not sure if this really needs to be s-s or not. Feel free to open up if it's not a sec bug. Note that the Try push also had the fix for bug 1829445 applied to expose this failure.

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=418668511&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/aquYs3nSS5WRrTQsA1QXEQ/runs/0/artifacts/public/logs/live_backing.log

Log excerpt:
```
TEST-START | PortsTest.Basic1
LLVMSymbolizer: error reading file: No such file or directory
==================
WARNING: ThreadSanitizer: data race (pid=1547)
  Write of size 8 at 0x7ffc0b5d6bb0 by main thread:
    #0 pthread_cond_destroy /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1329:3 (firefox-bin+0xad4cd) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #1 ConditionVariable::~ConditionVariable() /builds/worker/checkouts/gecko/ipc/chromium/src/base/condition_variable_posix.cc:55:12 (libxul.so+0x750e255) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #2 base::WaitableEvent::WaitMany(base::WaitableEvent**, unsigned long) /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event_posix.cc:268:1 (libxul.so+0x7536624) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #3 mojo::core::ports::test::(anonymous namespace)::PortsTest::WaitForIdle() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:364:7 (libxul.so+0x4d73dfe) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #4 mojo::core::ports::test::PortsTest_Basic1_Test::TestBody() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:470:3 (libxul.so+0x4d71a62) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #5 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x523b11d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #6 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2674:5 (libxul.so+0x523af89) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #7 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2853:11 (libxul.so+0x523c988) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #8 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3012:30 (libxul.so+0x523df24) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #9 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5870:44 (libxul.so+0x525d799) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #10 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x525cf3d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #11 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5444:10 (libxul.so+0x525cce0) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #12 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2295:73 (libxul.so+0x51fd43d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #13 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x51fd43d)
    #14 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4671:16 (libxul.so+0xe43de48) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #15 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5847:12 (libxul.so+0xe445a5a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #16 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5915:21 (libxul.so+0xe4461f1) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #17 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xe455712) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #18 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x13482e) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #19 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x13482e)
  Previous read of size 8 at 0x7ffc0b5d6bb0 by thread T140799 (mutexes: write M0, write M1):
    #0 pthread_cond_broadcast /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1322:3 (firefox-bin+0xad318) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #1 ConditionVariable::Broadcast() /builds/worker/checkouts/gecko/ipc/chromium/src/base/condition_variable_posix.cc:103:12 (libxul.so+0x750e3b5) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #2 base::SyncWaiter::Fire(base::WaitableEvent*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event_posix.cc:93:10 (libxul.so+0x753e303) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #3 SignalAll /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event_posix.cc:316:15 (libxul.so+0x7534c80) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #4 base::WaitableEvent::Signal() /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event_posix.cc:55:5 (libxul.so+0x7534c80)
    #5 mojo::core::ports::test::(anonymous namespace)::TestNode::ProcessEvents() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:292:19 (libxul.so+0x4da855a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #6 operator()<> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1164:18 (libxul.so+0x4da87e9) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #7 __invoke_impl<void, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x4da87e9)
    #8 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x4da87e9)
    #9 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x4da87e9)
    #10 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x4da87e9)
    #11 apply<mojo::core::ports::test::(anonymous namespace)::TestNode, void (mojo::core::ports::test::(anonymous namespace)::TestNode::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1162:12 (libxul.so+0x4da87e9)
    #12 mozilla::detail::RunnableMethodImpl<mojo::core::ports::test::(anonymous namespace)::TestNode*, void (mojo::core::ports::test::(anonymous namespace)::TestNode::*)(), false, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1213:13 (libxul.so+0x4da87e9)
    #13 MessageLoop::RunTask(already_AddRefed<nsIRunnable>) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:493:11 (libxul.so+0x7516b2a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #14 DeferOrRunPendingTask /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:502:5 (libxul.so+0x751804b) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #15 MessageLoop::DoWork() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:577:13 (libxul.so+0x751804b)
    #16 base::MessagePumpDefault::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_pump_default.cc:36:31 (libxul.so+0x7519092) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #17 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x7516748) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #18 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x7516748)
    #19 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x7516748)
    #20 base::Thread::ThreadMain() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:187:16 (libxul.so+0x7534b0a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #21 ThreadFunc(void*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:41:13 (libxul.so+0x7522c2e) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
  Location is stack of main thread.
  Location is global '??' at 0x7ffc0b5ba000 ([stack]+0x1cbb0)
  Mutex M0 (0x7ffc0b5d7058) created at:
    #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1341:3 (firefox-bin+0xad660) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox-bin+0x1a066e) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:46:12 (libxul.so+0x4d7219c) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:125:39 (libxul.so+0x4d7219c)
    #4 mojo::core::ports::test::(anonymous namespace)::TestNode::TestNode(unsigned long) /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:305:39 (libxul.so+0x4d7219c)
    #5 mojo::core::ports::test::PortsTest_Basic1_Test::TestBody() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:453:12 (libxul.so+0x4d71353) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #6 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x523b11d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #7 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2674:5 (libxul.so+0x523af89) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #8 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2853:11 (libxul.so+0x523c988) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #9 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3012:30 (libxul.so+0x523df24) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #10 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5870:44 (libxul.so+0x525d799) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #11 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x525cf3d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #12 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5444:10 (libxul.so+0x525cce0) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #13 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2295:73 (libxul.so+0x51fd43d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #14 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x51fd43d)
    #15 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4671:16 (libxul.so+0xe43de48) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #16 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5847:12 (libxul.so+0xe445a5a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #17 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5915:21 (libxul.so+0xe4461f1) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #18 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xe455712) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #19 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x13482e) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #20 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x13482e)
  Mutex M1 (0x7b1400300438) created at:
    #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1341:3 (firefox-bin+0xad660) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #1 base::internal::LockImpl::LockImpl() /builds/worker/checkouts/gecko/ipc/chromium/src/base/lock_impl_posix.cc:46:8 (libxul.so+0x7513d39) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #2 Lock /builds/worker/checkouts/gecko/ipc/chromium/src/base/lock.h:18:12 (libxul.so+0x753567d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #3 WaitableEventKernel /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event.h:138:5 (libxul.so+0x753567d)
    #4 base::WaitableEvent::WaitableEvent(bool, bool) /builds/worker/checkouts/gecko/ipc/chromium/src/base/waitable_event_posix.cc:40:19 (libxul.so+0x753567d)
    #5 mojo::core::ports::test::(anonymous namespace)::TestNode::TestNode(unsigned long) /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:79:9 (libxul.so+0x4d72190) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #6 mojo::core::ports::test::PortsTest_Basic1_Test::TestBody() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:453:12 (libxul.so+0x4d71353) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #7 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x523b11d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #8 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2674:5 (libxul.so+0x523af89) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #9 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2853:11 (libxul.so+0x523c988) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #10 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3012:30 (libxul.so+0x523df24) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #11 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5870:44 (libxul.so+0x525d799) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #12 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x525cf3d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #13 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5444:10 (libxul.so+0x525cce0) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #14 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2295:73 (libxul.so+0x51fd43d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #15 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x51fd43d)
    #16 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4671:16 (libxul.so+0xe43de48) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #17 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5847:12 (libxul.so+0xe445a5a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #18 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5915:21 (libxul.so+0xe4461f1) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #19 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xe455712) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #20 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x13482e) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x13482e)
  Thread T140799 'Node 0 thread' (tid=13635, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xabceb) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #1 CreateThread /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:124:14 (libxul.so+0x751f1a8) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #2 PlatformThread::Create(unsigned long, PlatformThread::Delegate*, unsigned long*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:135:10 (libxul.so+0x751f1a8)
    #3 base::Thread::StartWithOptions(base::Thread::Options const&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:93:8 (libxul.so+0x75345d5) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #4 base::Thread::Start() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:83:31 (libxul.so+0x75344c2) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #5 Start /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:113:18 (libxul.so+0x4d72c13) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #6 mojo::core::ports::test::(anonymous namespace)::PortsTest::AddNode(mojo::core::ports::test::(anonymous namespace)::TestNode*) /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:325:11 (libxul.so+0x4d72c13)
    #7 mojo::core::ports::test::PortsTest_Basic1_Test::TestBody() /builds/worker/checkouts/gecko/ipc/chromium/gtest/ports_unittest.cc:454:3 (libxul.so+0x4d7135e) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #8 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x523b11d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #9 testing::Test::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2674:5 (libxul.so+0x523af89) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #10 testing::TestInfo::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2853:11 (libxul.so+0x523c988) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #11 testing::TestSuite::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3012:30 (libxul.so+0x523df24) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #12 testing::internal::UnitTestImpl::RunAllTests() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5870:44 (libxul.so+0x525d799) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #13 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x525cf3d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #14 testing::UnitTest::Run() /builds/worker/checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5444:10 (libxul.so+0x525cce0) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #15 RUN_ALL_TESTS /builds/worker/workspace/obj-build/dist/include/gtest/gtest.h:2295:73 (libxul.so+0x51fd43d) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #16 mozilla::RunGTestFunc(int*, char**) /builds/worker/checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x51fd43d)
    #17 XREMain::XRE_mainStartup(bool*) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4671:16 (libxul.so+0xe43de48) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #18 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5847:12 (libxul.so+0xe445a5a) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #19 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5915:21 (libxul.so+0xe4461f1) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #20 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xe455712) (BuildId: a9b28a06d196144c390cb6fbc8c4de53382518f7)
    #21 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x13482e) (BuildId: 75bd2793533294d7461d12e412581f6583ad95d3)
    #22 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x13482e)
SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/ipc/chromium/src/base/condition_variable_posix.cc:55:12 in ConditionVariable::~ConditionVariable()
```

---

## Comment 1 by nika@thelayzells.com
*2023-06-12T17:08:30Z*

Interesting. This test is derived from the equivalent test in the code imported from chromium (https://source.chromium.org/chromium/chromium/src/+/main:mojo/core/ports/ports_unittest.cc;drc=d70f89acd09b75f61ae0d18689737246eca6c499), though it uses our old forked `base::WaitableEvent` and `base::ConditionVariable` types, rather than chromiums.

After some digging into the differences between our ancient fork of `base` and the one in chromium today, I discovered that Chromium fixed an issue like this in August 2009 (https://codereview.chromium.org/173059), but our fork of `base` is too old to have these changes. Specifically, our version releases `lock_` before calling `cv_->Broadcast()`, whereas the code should hold onto `lock_` for the full duration of the function (https://searchfox.org/mozilla-central/rev/b91e9bef5a6d6f7b549fbc9cba70cb4665ed3866/ipc/chromium/src/base/waitable_event_posix.cc#85,89,93).

While we don't use `WaitMany` anywhere outside of this unit test in Gecko, we do use `Wait` and `TimedWait` in a couple of places in this code. I think this error will be significantly harder (though likely not impossible) to encounter in these call-sites as we don't have the potential for multiple waiters to be waking up at the same time. Racing with the condvar's wait timeout, or racily notifying it before ever waiting on the condvar, could also potentially cause this issue. Because of this I'd probably consider this issue to also impact Firefox outside of these GTests to be safe.

---

## Comment 2 by jld@mozilla.com
*2023-06-17T03:38:15Z*

This may be a duplicate of bug 1392831; I'm not entirely sure, but the partial call stacks / possible event orderings mentioned in the comments look similar.

There was an attempt to remove `WaitableEvent` entirely in bug 1524072, replacing it with condvar-protected bools.  That ran into problems and never landed; bug 1062533 comment #8 mentions a trivial memory leak associated with the `PipeMap` class, which it turns out we weren't actually using and has since been removed (bug 1632687).  So if that's the only problem, then that approach might work — and, as it happens, froydnj's patches from early 2019 rebase more or less cleanly onto present-day m-c — but now we have these Mojo unit tests using it, complete with `WaitMany`, so that won't work anyway.

I looked at changes to `waitable_event_posix.cc` in Chromium since the patch in comment #1; the only one I saw that looked security-sensitive was “[Take extra lock in base::WaitableEvent::WaitMany][e70af]”.

There are also a few about timekeeping, none of which look security-sensitive: [using monotonic time for timeouts][4ca4e] (note that that also changes time handling on macOS, but in a different way from regular Unix), [better handling “unreasonable large timeouts”][ac3c7], and [avoiding reading the clock if waiting without a timeout][cf48d] (mentions a race condition but we don't have the code it would be racing with).  (And there's [the patch to make `WaitMany` always return the first signaled event in index order][926b7], but we have only one call site and it ignores the return value so we probably don't need to care.)  Again, none of those look security-sensitive.

[e70af]: https://chromium.googlesource.com/chromium/src.git/+/e70af3abb3c92dd43fe668295cc1108f63ffd5a2
[4ca4e]: https://chromium.googlesource.com/chromium/src.git/+/4ca4e669680d85f209541df5c2bbdda4f9d3051b
[ac3c7]: https://chromium.googlesource.com/chromium/src.git/+/ac3c7563ee4a116ec66cbec8679afc9ec1a61da4
[cf48d]: https://chromium.googlesource.com/chromium/src.git/+/cf48d6c719253546845c3d485e57ce40775f9ce0
[926b7]: https://chromium.googlesource.com/chromium/src.git/+/926b72bf8aba665d906fe411a11a9f587335c1bb

---

## Comment 3 by jld@mozilla.com
*2023-08-01T16:41:07Z*

*** Bug 1846226 has been marked as a duplicate of this bug. ***

---

## Comment 4 by jld@mozilla.com
*2024-05-01T02:26:36Z*

RyanVM asked me about this and mentioned that it's 100% reproducible, which I hadn't realized (the `Permanent` in the bug title is more obvious in hindsight), so I tried the important part of the patch that Nika mentioned in comment #1 and it works.  (The upstream patch doesn't apply cleanly to our copy, but most of it is cleanup.)  I could take this bug if there are no objections.

---

## Comment 5 by nika@thelayzells.com
*2024-05-01T16:40:17Z*

I have no objections to importing the patches from chromium to clean up the type.

---

## Comment 6 by ryanvm@gmail.com
*2024-05-03T03:23:45Z*

FYI, you'll need to revert the below change to re-enable the test when there's a fix ready.
https://hg.mozilla.org/mozilla-central/diff/8ceeacec0dfd1398a7cc01d1b5a08ae5be835435/ipc/chromium/gtest/moz.build

---

## Comment 7 by jld@mozilla.com
*2024-06-05T03:16:26Z*

Created attachment 9405623
Bug 1837550 - Clean up control flow in WaitableEvent.

---

## Comment 8 by jld@mozilla.com
*2024-06-05T03:16:31Z*

Created attachment 9405624
Bug 1837550 - Re-enable tests.

---

## Comment 9 by pulsebot@bmo.tld
*2024-06-06T03:34:33Z*

Pushed by jedavis@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ae5566d5fee8
Clean up control flow in WaitableEvent. r=nika
https://hg.mozilla.org/integration/autoland/rev/2b931b70e2cb
Re-enable tests. r=nika

---

## Comment 10 by aryx.bugmail@gmx-topmail.de
*2024-06-06T16:59:42Z*

https://hg.mozilla.org/mozilla-central/rev/ae5566d5fee8
https://hg.mozilla.org/mozilla-central/rev/2b931b70e2cb

---

## Comment 11 by ryanvm@gmail.com
*2024-06-11T03:27:16Z*

Please nominate this for ESR115 approval when you get a chance.

---

## Comment 12 by nika@thelayzells.com
*2024-06-11T15:24:59Z*

Comment on attachment 9405623
Bug 1837550 - Clean up control flow in WaitableEvent.

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Relatively low-risk potential data race. This data-race is likely not possible to encounter outside of tests due to only using a single waiter in all non-test uses.
* **User impact if declined**: Potential data race.
* **Fix Landed on Version**: 128
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Straightforward improvement to condvar code (holding mutex while broadcasting to condvar)

---

## Comment 13 by ryanvm@gmail.com
*2024-06-11T17:12:48Z*

Comment on attachment 9405623
Bug 1837550 - Clean up control flow in WaitableEvent.

Approved for 115.13esr.

---

## Comment 14 by pulsebot@bmo.tld
*2024-06-11T17:13:19Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/2e7e4151f271

---
