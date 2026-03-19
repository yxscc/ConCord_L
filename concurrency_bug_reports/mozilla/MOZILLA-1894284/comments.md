# Comments for MOZILLA-1894284

## Comment 0 by ryanvm@gmail.com
*2024-04-30T16:26:44Z*

I've been looking at enabling GTests in TSAN mode and this is currently permafailing.

https://treeherder.mozilla.org/logviewer?job_id=456442548&repo=try&lineNumber=33754
```
TEST-START | ImageDecoders.AVIFStackCheck
==================
WARNING: ThreadSanitizer: data race (pid=1002)
  Write of size 4 at 0x7b5000240d58 by main thread:
    #0 TakeProgress /checkouts/gecko/image/Decoder.h:173:15 (libxul.so+0x46597ea)
    #1 CheckDecoderState(mozilla::image::ImageTestCase const&, mozilla::image::Decoder*) /checkouts/gecko/image/test/gtest/TestDecoders.cpp:44:33 (libxul.so+0x46597ea)
    #2 CheckDecoderResults(mozilla::image::ImageTestCase const&, mozilla::image::Decoder*) /checkouts/gecko/image/test/gtest/TestDecoders.cpp:81:35 (libxul.so+0x4658f06)
    #3 operator() /checkouts/gecko/image/test/gtest/TestDecoders.cpp:174:27 (libxul.so+0x45f2969)
    #4 WithSingleChunkDecode<(lambda at /checkouts/gecko/image/test/gtest/TestDecoders.cpp:173:25)> /checkouts/gecko/image/test/gtest/TestDecoders.cpp:167:3 (libxul.so+0x45f2969)
    #5 CheckDecoderSingleChunk(mozilla::image::ImageTestCase const&, bool) /checkouts/gecko/image/test/gtest/TestDecoders.cpp:172:3 (libxul.so+0x45f2969)
    #6 ImageDecoders_AVIFStackCheck_Test::TestBody() /checkouts/gecko/image/test/gtest/TestDecoders.cpp:866:3 (libxul.so+0x45f951e)
    #7 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x428ff3d)
    #8 testing::Test::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2688:5 (libxul.so+0x428fda9)
    #9 testing::TestInfo::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2837:11 (libxul.so+0x42917b8)
    #10 testing::TestSuite::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3016:30 (libxul.so+0x4292db4)
    #11 testing::internal::UnitTestImpl::RunAllTests() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5922:44 (libxul.so+0x42b0849)
    #12 testing::Test::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2688:5 (libxul.so+0x428fda9)
    #13 testing::TestInfo::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2837:11 (libxul.so+0x42917b8)
    #14 testing::TestSuite::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3016:30 (libxul.so+0x4292db4)
    #15 testing::internal::UnitTestImpl::RunAllTests() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5922:44 (libxul.so+0x42b0849)
    #16 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x42affed)
    #17 testing::UnitTest::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5486:10 (libxul.so+0x42afd90)
    #18 RUN_ALL_TESTS /workspace/obj-build/dist/include/gtest/gtest.h:2319:73 (libxul.so+0x426571f)
    #19 mozilla::RunGTestFunc(int*, char**) /checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x426571f)
    #20 XREMain::XRE_mainStartup(bool*) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4686:16 (libxul.so+0xc20a1a9)
    #21 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5946:12 (libxul.so+0xc211ed2)
    #22 XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6015:21 (libxul.so+0xc212611)
    #23 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xc221502)
    #24 do_main /checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x14ea00) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #25 main /checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x14ea00)
  Previous write of size 4 at 0x7b5000240d58 by thread T615:
    #0 mozilla::image::Decoder::PostFrameStop(mozilla::image::Opacity) /checkouts/gecko/image/Decoder.cpp:485:13 (libxul.so+0x6c9be03)
    #1 mozilla::image::nsAVIFDecoder::DoDecodeInternal(mozilla::image::SourceBufferIterator&, mozilla::image::IResumable*) /checkouts/gecko/image/decoders/nsAVIFDecoder.cpp:1930:5 (libxul.so+0x6d152a8)
    #2 mozilla::image::nsAVIFDecoder::DoDecode(mozilla::image::SourceBufferIterator&, mozilla::image::IResumable*) /checkouts/gecko/image/decoders/nsAVIFDecoder.cpp:1224:25 (libxul.so+0x6d11e58)
    #3 mozilla::image::Decoder::Decode(mozilla::image::IResumable*) /checkouts/gecko/image/Decoder.cpp:177:19 (libxul.so+0x6c9201b)
    #4 mozilla::image::AnonymousDecodingTask::Run() /checkouts/gecko/image/IDecodingTask.cpp:158:36 (libxul.so+0x6ca33a6)
    #5 mozilla::image::DecodingTask::Run() /checkouts/gecko/image/DecodePool.cpp:146:12 (libxul.so+0x6ca99bb)
    #6 mozilla::TaskController::RunPoolThread() /checkouts/gecko/xpcom/threads/TaskController.cpp:370:33 (libxul.so+0x574dade)
    #7 mozilla::ThreadFuncPoolThread(void*) /checkouts/gecko/xpcom/threads/TaskController.cpp:222:26 (libxul.so+0x574d21e)
    #8 _pt_root /checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4ba79) (BuildId: bc31c74a45b1d0905acafb431fb8165a84a87c38)
  Location is heap block of size 456 at 0x7b5000240c00 allocated by main thread:
    #0 malloc /fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:663:5 (firefox-bin+0xc3ddc) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #1 moz_xmalloc /checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x150a08) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #2 operator new /workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x6c9d6e4)
    #3 mozilla::image::DecoderFactory::GetDecoder(mozilla::image::DecoderType, mozilla::image::RasterImage*, bool) /checkouts/gecko/image/DecoderFactory.cpp:156:17 (libxul.so+0x6c9d6e4)
    #4 mozilla::image::DecoderFactory::CreateAnonymousDecoder(mozilla::image::DecoderType, mozilla::NotNull<mozilla::image::SourceBuffer*>, mozilla::Maybe<mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits>> const&, mozilla::image::DecoderFlags, mozilla::image::SurfaceFlags) /checkouts/gecko/image/DecoderFactory.cpp:395:7 (libxul.so+0x6c9e85d)
    #5 WithSingleChunkDecode<(lambda at /checkouts/gecko/image/test/gtest/TestDecoders.cpp:173:25)> /checkouts/gecko/image/test/gtest/TestDecoders.cpp:149:36 (libxul.so+0x45f2583)
    #6 CheckDecoderSingleChunk(mozilla::image::ImageTestCase const&, bool) /checkouts/gecko/image/test/gtest/TestDecoders.cpp:172:3 (libxul.so+0x45f2583)
    #7 ImageDecoders_AVIFStackCheck_Test::TestBody() /checkouts/gecko/image/test/gtest/TestDecoders.cpp:866:3 (libxul.so+0x45f951e)
    #8 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x428ff3d)
    #9 testing::Test::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2688:5 (libxul.so+0x428fda9)
    #10 testing::TestInfo::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2837:11 (libxul.so+0x42917b8)
    #11 testing::TestSuite::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3016:30 (libxul.so+0x4292db4)
    #12 testing::internal::UnitTestImpl::RunAllTests() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5922:44 (libxul.so+0x42b0849)
    #13 testing::Test::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2688:5 (libxul.so+0x428fda9)
    #14 testing::TestInfo::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2837:11 (libxul.so+0x42917b8)
    #15 testing::TestSuite::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3016:30 (libxul.so+0x4292db4)
    #16 testing::internal::UnitTestImpl::RunAllTests() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5922:44 (libxul.so+0x42b0849)
    #17 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x42affed)
    #18 testing::UnitTest::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5486:10 (libxul.so+0x42afd90)
    #19 RUN_ALL_TESTS /workspace/obj-build/dist/include/gtest/gtest.h:2319:73 (libxul.so+0x426571f)
    #20 mozilla::RunGTestFunc(int*, char**) /checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x426571f)
    #21 XREMain::XRE_mainStartup(bool*) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4686:16 (libxul.so+0xc20a1a9)
    #22 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5946:12 (libxul.so+0xc211ed2)
    #23 XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6015:21 (libxul.so+0xc212611)
    #24 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xc221502)
    #25 do_main /checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x14ea00) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #26 main /checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x14ea00)
  Thread T615 'TaskCon~ller #1' (tid=1793, running) created by main thread at:
    #0 pthread_create /fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1020:3 (firefox-bin+0xc59bb) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #1 _PR_CreateThread /checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x42cee) (BuildId: bc31c74a45b1d0905acafb431fb8165a84a87c38)
    #2 PR_CreateThread /checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x37f84) (BuildId: bc31c74a45b1d0905acafb431fb8165a84a87c38)
    #3 mozilla::TaskController::InitializeThreadPool() /checkouts/gecko/xpcom/threads/TaskController.cpp:271:10 (libxul.so+0x574e529)
    #4 mozilla::TaskController::AddTask(already_AddRefed<mozilla::Task>&&) /checkouts/gecko/xpcom/threads/TaskController.cpp:436:7 (libxul.so+0x574ef45)
    #5 DispatchOffThreadTask(JS::DispatchReason) /checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1133:26 (libxul.so+0x63fc4a8)
    #6 dispatch /checkouts/gecko/js/src/vm/HelperThreads.cpp:903:5 (libxul.so+0xc4c3091)
    #7 js::GlobalHelperThreadState::submitTask(js::GCParallelTask*, js::AutoLockHelperThreadState const&) /checkouts/gecko/js/src/vm/HelperThreads.cpp:1420:3 (libxul.so+0xc4c3091)
    #8 maybeDispatchParallelTasks /checkouts/gecko/js/src/gc/GCParallelTask.cpp:229:25 (libxul.so+0xca961ba)
    #9 dispatchOrQueueParallelTask /checkouts/gecko/js/src/gc/GCParallelTask.cpp:217:3 (libxul.so+0xca961ba)
    #10 js::GCParallelTask::startWithLockHeld(js::AutoLockHelperThreadState&) /checkouts/gecko/js/src/gc/GCParallelTask.cpp:54:7 (libxul.so+0xca961ba)
    #11 js::gc::GCRuntime::startTask(js::GCParallelTask&, js::AutoLockHelperThreadState&) /checkouts/gecko/js/src/gc/Sweeping.cpp:1317:8 (libxul.so+0xcaddfa0)
    #12 AutoRunParallelTask /checkouts/gecko/js/src/gc/GCInternals.h:175:9 (libxul.so+0xca7c52e)
    #13 js::gc::GCRuntime::endPreparePhase(JS::GCReason) /checkouts/gecko/js/src/gc/GC.cpp:2817:25 (libxul.so+0xca7c52e)
    #14 js::gc::GCRuntime::incrementalSlice(js::SliceBudget&, JS::GCReason, bool) /checkouts/gecko/js/src/gc/GC.cpp:3745:7 (libxul.so+0xca80ab5)
    #15 js::gc::GCRuntime::gcCycle(bool, js::SliceBudget const&, JS::GCReason) /checkouts/gecko/js/src/gc/GC.cpp:4334:3 (libxul.so+0xca82ead)
    #16 js::gc::GCRuntime::collect(bool, js::SliceBudget const&, JS::GCReason) /checkouts/gecko/js/src/gc/GC.cpp:4525:9 (libxul.so+0xca83a0f)
    #17 js::gc::GCRuntime::gc(JS::GCOptions, JS::GCReason) /checkouts/gecko/js/src/gc/GC.cpp:4602:3 (libxul.so+0xca64bd0)
    #18 JS::NonIncrementalGC(JSContext*, JS::GCOptions, JS::GCReason) /checkouts/gecko/js/src/gc/GCAPI.cpp:298:21 (libxul.so+0xca93aba)
    #19 GarbageCollectImpl(JS::GCReason, nsJSContext::IsShrinking, js::SliceBudget const&) /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1081:5 (libxul.so+0x714dc59)
    #20 GarbageCollectNow /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1088:3 (libxul.so+0x714a5e9)
    #21 nsJSContext::DoLowMemoryGC() /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1772:3 (libxul.so+0x714a5e9)
    #22 operator() /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1792:27 (libxul.so+0x71667e3)
    #23 InvokeMethod<(lambda at /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1792:7), void ((lambda at /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1792:7)::*)(bool) const, bool> /workspace/obj-build/dist/include/mozilla/MozPromise.h:652:12 (libxul.so+0x71667e3)
    #24 InvokeCallbackMethod<false, (lambda at /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1792:7), void ((lambda at /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1792:7)::*)(bool) const, bool, RefPtr<mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::Private> > /workspace/obj-build/dist/include/mozilla/MozPromise.h:683:5 (libxul.so+0x71667e3)
    #25 mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenValue<nsJSContext::LowMemoryGC()::$_0, nsJSContext::LowMemoryGC()::$_1>::DoResolveOrRejectInternal(mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ResolveOrRejectValue&) /workspace/obj-build/dist/include/mozilla/MozPromise.h:857:9 (libxul.so+0x71667e3)
    #26 mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenValueBase::DoResolveOrReject(mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ResolveOrRejectValue&) /workspace/obj-build/dist/include/mozilla/MozPromise.h:621:7 (libxul.so+0x3de7581)
    #27 mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenValueBase::ResolveOrRejectRunnable::Run() /workspace/obj-build/dist/include/mozilla/MozPromise.h:488:21 (libxul.so+0x3de6d85)
    #28 mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenValueBase::Dispatch(mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>*) /workspace/obj-build/dist/include/mozilla/MozPromise.h:557:12 (libxul.so+0x3de6868)
    #29 mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenInternal(already_AddRefed<mozilla::MozPromise<bool, mozilla::ipc::ResponseRejectReason, true>::ThenValueBase>, mozilla::StaticString) /workspace/obj-build/dist/include/mozilla/MozPromise.h:1046:18 (libxul.so+0x5dc1496)
    #30 ~ThenCommand /workspace/obj-build/dist/include/mozilla/MozPromise.h:1087:20 (libxul.so+0x714a8a2)
    #31 nsJSContext::LowMemoryGC() /checkouts/gecko/dom/base/nsJSEnvironment.cpp:1790:3 (libxul.so+0x714a8a2)
    #32 nsJSEnvironmentObserver::Observe(nsISupports*, char const*, char16_t const*) /checkouts/gecko/dom/base/nsJSEnvironment.cpp:309:7 (libxul.so+0x714a50f)
    #33 NotifyObservers /checkouts/gecko/xpcom/ds/nsObserverList.cpp:71:19 (libxul.so+0x56cd765)
    #34 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /checkouts/gecko/xpcom/ds/nsObserverService.cpp:289:19 (libxul.so+0x56cd765)
    #35 NS_DispatchMemoryPressure /checkouts/gecko/xpcom/threads/nsMemoryPressure.cpp (libxul.so+0x57718f8)
    #36 nsThread::DoMainThreadSpecificProcessing() const /checkouts/gecko/xpcom/threads/nsThread.cpp:1377:5 (libxul.so+0x57718f8)
    #37 nsThread::ProcessNextEvent(bool, bool*) /checkouts/gecko/xpcom/threads/nsThread.cpp:1089:5 (libxul.so+0x577094a)
    #38 NS_ProcessNextEvent(nsIThread*, bool) /checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x5777784)
    #39 SpinEventLoopUntil<(mozilla::ProcessFailureBehavior)1, (lambda at /checkouts/gecko/xpcom/tests/gtest/TestAvailableMemoryWatcherLinux.cpp:159:56)> /workspace/obj-build/dist/include/mozilla/SpinEventLoopUntil.h:176:25 (libxul.so+0x3854bb8)
    #40 (anonymous namespace)::Spinner::WaitForNotification() /checkouts/gecko/xpcom/tests/gtest/TestAvailableMemoryWatcherLinux.cpp:159:3 (libxul.so+0x3854bb8)
    #41 (anonymous namespace)::AvailableMemoryWatcher_BasicTest_Test::TestBody() /checkouts/gecko/xpcom/tests/gtest/TestAvailableMemoryWatcherLinux.cpp:184:13 (libxul.so+0x38543c6)
    #42 void testing::internal::HandleExceptionsInMethodIfSupported<testing::Test, void>(testing::Test*, void (testing::Test::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x428ff3d)
    #43 testing::Test::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2688:5 (libxul.so+0x428fda9)
    #44 testing::TestInfo::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:2837:11 (libxul.so+0x42917b8)
    #45 testing::TestSuite::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:3016:30 (libxul.so+0x4292db4)
    #46 testing::internal::UnitTestImpl::RunAllTests() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5922:44 (libxul.so+0x42b0849)
    #47 bool testing::internal::HandleExceptionsInMethodIfSupported<testing::internal::UnitTestImpl, bool>(testing::internal::UnitTestImpl*, bool (testing::internal::UnitTestImpl::*)(), char const*) /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc (libxul.so+0x42affed)
    #48 testing::UnitTest::Run() /checkouts/gecko/third_party/googletest/googletest/src/gtest.cc:5486:10 (libxul.so+0x42afd90)
    #49 RUN_ALL_TESTS /workspace/obj-build/dist/include/gtest/gtest.h:2319:73 (libxul.so+0x426571f)
    #50 mozilla::RunGTestFunc(int*, char**) /checkouts/gecko/testing/gtest/mozilla/GTestRunner.cpp:167:10 (libxul.so+0x426571f)
    #51 XREMain::XRE_mainStartup(bool*) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4686:16 (libxul.so+0xc20a1a9)
    #52 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5946:12 (libxul.so+0xc211ed2)
    #53 XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6015:21 (libxul.so+0xc212611)
    #54 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xc221502)
    #55 do_main /checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox-bin+0x14ea00) (BuildId: 2ede03a65e4cf5677d90a82ba9ed33dcd3c461b2)
    #56 main /checkouts/gecko/browser/app/nsBrowserApp.cpp:445:16 (firefox-bin+0x14ea00)
SUMMARY: ThreadSanitizer: data race /checkouts/gecko/image/Decoder.h:173:15 in TakeProgress
```

---

## Comment 1 by ryanvm@gmail.com
*2024-05-03T03:26:50Z*

FYI, you'll need to revert the below change to re-enable the test when there's a fix ready.
https://hg.mozilla.org/mozilla-central/diff/8ceeacec0dfd1398a7cc01d1b5a08ae5be835435/image/test/gtest/moz.build

---

## Comment 2 by tnikkel@gmail.com
*2024-05-06T02:19:56Z*

There is a data race here, but I think some artifact of how TSAN works means the stack/access it is reporting is after the actual data race. We can't hit the first stack (TakeProgress) until GetDecodeDone returns true, and that can't return true until after PostFrameStop is called.

I think the actual race is

https://searchfox.org/mozilla-central/rev/bf57a034d975b990b549f990563f1bdab3ca559d/image/test/gtest/TestDecoders.cpp#159

where we check if the decode is done without any synchronization on the main thread but the off main thread decode is expected to change that value.

We just need to give image gtests a safe way to wait here. Normally we'd do that by waiting on the monitor in the imgFrame but we don't have access to that here.

---

## Comment 3 by tnikkel@gmail.com
*2024-05-06T02:25:51Z*

Created attachment 9400189
Bug 1894284. Give image gtests a threadsafe way to wait for decodes in the decode thread pool to finish. r?#gfx-reviewers,aosmond

---

## Comment 4 by pulsebot@bmo.tld
*2024-05-22T03:32:13Z*

Pushed by tnikkel@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/60390b199083
Give image gtests a threadsafe way to wait for decodes in the decode thread pool to finish. r=gfx-reviewers,nical

---

## Comment 5 by ctuns@mozilla.com
*2024-05-22T09:21:21Z*

https://hg.mozilla.org/mozilla-central/rev/60390b199083

---
