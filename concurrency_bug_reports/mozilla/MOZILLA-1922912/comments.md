# Comments for MOZILLA-1922912

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2024-10-05T22:14:09Z*

**Filed by:** sstanca [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=476929401&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/P4b6VPcMSt-88J1D8gMGhA/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2024-10-05T21:41:38.051Z] 21:41:38     INFO - TEST-OK | browser/base/content/test/tabMediaIndicator/browser_mediaPlayback_mute.js | took 6509ms
[task 2024-10-05T21:41:38.114Z] 21:41:38     INFO - checking window state
[task 2024-10-05T21:41:38.170Z] 21:41:38     INFO - TEST-START | browser/base/content/test/tabMediaIndicator/browser_mediaplayback_audibility_change.js
[task 2024-10-05T21:41:51.914Z] 21:41:51     INFO - GECKO(1062) | JavaScript error: resource://gre/actors/AudioPlaybackParent.sys.mjs, line 21: TypeError: can't access property "audioPlaybackStopped", browser is null
[task 2024-10-05T21:41:56.624Z] 21:41:56     INFO - GECKO(1062) | JavaScript error: resource://gre/actors/AudioPlaybackParent.sys.mjs, line 21: TypeError: can't access property "audioPlaybackStopped", browser is null
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) | ==================
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) | WARNING: ThreadSanitizer: data race (pid=2232)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |   Read of size 8 at 0x723c0000f070 by thread T10:
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #0 mozilla::AudioSink::InitializeAudioStream(mozilla::AudioSink::PlaybackParams const&, RefPtr<AudioDeviceInfo> const&, mozilla::AudioSink::InitializationType) /builds/worker/checkouts/gecko/dom/media/mediasink/AudioSink.cpp:138:35 (libxul.so+0x71d939c) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #1 operator() /builds/worker/checkouts/gecko/dom/media/mediasink/AudioSinkWrapper.cpp:392:49 (libxul.so+0x71f5fef) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #2 mozilla::detail::ProxyFunctionRunnable<mozilla::AudioSinkWrapper::MaybeAsyncCreateAudioSink(RefPtr<AudioDeviceInfo>)::$_1, mozilla::MozPromise<mozilla::UniquePtr<mozilla::AudioSink, mozilla::DefaultDelete<mozilla::AudioSink>>, nsresult, true>>::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:1816:29 (libxul.so+0x71f5fef)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #3 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:257:20 (libxul.so+0x35c797b) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #4 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x35ef24e) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #5 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35e696d) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #6 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35ecc24) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #7 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40b84be) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #8 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4036578) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.535Z] 21:41:57     INFO - GECKO(1062) |     #9 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.536Z] 21:41:57     INFO - GECKO(1062) |     #10 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.538Z] 21:41:57     INFO - GECKO(1062) |     #11 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35e2533) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.540Z] 21:41:57     INFO - GECKO(1062) |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.540Z] 21:41:57     INFO - GECKO(1062) |   Previous write of size 8 at 0x723c0000f070 by thread T24:
[task 2024-10-05T21:41:57.541Z] 21:41:57     INFO - GECKO(1062) |     #0 mozilla::AudioSinkWrapper::SetVolume(double) /builds/worker/checkouts/gecko/dom/media/mediasink/AudioSinkWrapper.cpp:207:19 (libxul.so+0x71dfd79) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.542Z] 21:41:57     INFO - GECKO(1062) |     #1 mozilla::VideoSink::SetVolume(double) /builds/worker/checkouts/gecko/dom/media/mediasink/VideoSink.cpp:148:15 (libxul.so+0x71ea53b) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.543Z] 21:41:57     INFO - GECKO(1062) |     #2 mozilla::MediaDecoderStateMachine::VolumeChanged() /builds/worker/checkouts/gecko/dom/media/MediaDecoderStateMachine.cpp:3769:15 (libxul.so+0x6ecce96) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.544Z] 21:41:57     INFO - GECKO(1062) |     #3 operator() /builds/worker/workspace/obj-build/dist/include/mozilla/StateWatching.h:251:38 (libxul.so+0x6d00957) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.544Z] 21:41:57     INFO - GECKO(1062) |     #4 mozilla::detail::RunnableFunction<mozilla::WatchManager<mozilla::dom::TextTrackCue>::PerCallbackWatcher::Notify()::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:548:5 (libxul.so+0x6d00957)
[task 2024-10-05T21:41:57.545Z] 21:41:57     INFO - GECKO(1062) |     #5 mozilla::SimpleTaskQueue::DrainTasks() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:44:10 (libxul.so+0x35c82a4) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.545Z] 21:41:57     INFO - GECKO(1062) |     #6 DrainDirectTasks /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:319:16 (libxul.so+0x35c8349) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.546Z] 21:41:57     INFO - GECKO(1062) |     #7 non-virtual thunk to mozilla::TaskQueue::DrainDirectTasks() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp (libxul.so+0x35c8349)
[task 2024-10-05T21:41:57.547Z] 21:41:57     INFO - GECKO(1062) |     #8 mozilla::AutoTaskDispatcher::DrainDirectTasks() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:133:30 (libxul.so+0x35d1390) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.547Z] 21:41:57     INFO - GECKO(1062) |     #9 MaybeDrainDirectTasks /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:243:41 (libxul.so+0x35d14c9) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.548Z] 21:41:57     INFO - GECKO(1062) |     #10 mozilla::AutoTaskDispatcher::TaskGroupRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:226:7 (libxul.so+0x35d14c9)
[task 2024-10-05T21:41:57.549Z] 21:41:57     INFO - GECKO(1062) |     #11 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:257:20 (libxul.so+0x35c797b) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.549Z] 21:41:57     INFO - GECKO(1062) |     #12 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x35ef24e) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.550Z] 21:41:57     INFO - GECKO(1062) |     #13 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35e696d) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.551Z] 21:41:57     INFO - GECKO(1062) |     #14 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35ecc24) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.552Z] 21:41:57     INFO - GECKO(1062) |     #15 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40b84be) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.552Z] 21:41:57     INFO - GECKO(1062) |     #16 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4036578) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.553Z] 21:41:57     INFO - GECKO(1062) |     #17 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.553Z] 21:41:57     INFO - GECKO(1062) |     #18 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.554Z] 21:41:57     INFO - GECKO(1062) |     #19 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35e2533) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.554Z] 21:41:57     INFO - GECKO(1062) |     #20 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.555Z] 21:41:57     INFO - GECKO(1062) |   Location is heap block of size 232 at 0x723c0000f000 allocated by thread T24:
[task 2024-10-05T21:41:57.556Z] 21:41:57     INFO - GECKO(1062) |     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xc031c) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.556Z] 21:41:57     INFO - GECKO(1062) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x1424c8) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.557Z] 21:41:57     INFO - GECKO(1062) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x6ec99ce) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.557Z] 21:41:57     INFO - GECKO(1062) |     #3 mozilla::MediaDecoderStateMachine::CreateAudioSink() /builds/worker/checkouts/gecko/dom/media/MediaDecoderStateMachine.cpp:3511:10 (libxul.so+0x6ec99ce)
[task 2024-10-05T21:41:57.558Z] 21:41:57     INFO - GECKO(1062) |     #4 mozilla::MediaDecoderStateMachine::CreateMediaSink() /builds/worker/checkouts/gecko/dom/media/MediaDecoderStateMachine.cpp:3518:33 (libxul.so+0x6ec9332) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.558Z] 21:41:57     INFO - GECKO(1062) |     #5 mozilla::MediaDecoderStateMachine::InitializationTask(mozilla::MediaDecoder*) /builds/worker/checkouts/gecko/dom/media/MediaDecoderStateMachine.cpp:3474:16 (libxul.so+0x6ec86cc) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.559Z] 21:41:57     INFO - GECKO(1062) |     #6 operator()<StoreRefPtrPassByPtr<mozilla::net::ConnectionData> &> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x376db7b) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.560Z] 21:41:57     INFO - GECKO(1062) |     #7 __invoke_impl<nsresult, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), StoreRefPtrPassByPtr<mozilla::net::ConnectionData> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.560Z] 21:41:57     INFO - GECKO(1062) |     #8 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), StoreRefPtrPassByPtr<mozilla::net::ConnectionData> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.561Z] 21:41:57     INFO - GECKO(1062) |     #9 __apply_impl<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<StoreRefPtrPassByPtr<mozilla::net::ConnectionData> > &, 0UL> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.562Z] 21:41:57     INFO - GECKO(1062) |     #10 apply<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), std::tuple<StoreRefPtrPassByPtr<mozilla::net::ConnectionData> > &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.562Z] 21:41:57     INFO - GECKO(1062) |     #11 apply<mozilla::net::Dashboard, nsresult (mozilla::net::Dashboard::*)(mozilla::net::ConnectionData *)> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1083:12 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.563Z] 21:41:57     INFO - GECKO(1062) |     #12 mozilla::detail::RunnableMethodImpl<mozilla::ChildProfilerController*, void (mozilla::ChildProfilerController::*)(mozilla::ProfileAndAdditionalInformation*), true, (mozilla::RunnableKind)0, mozilla::ProfileAndAdditionalInformation*>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1134:13 (libxul.so+0x376db7b)
[task 2024-10-05T21:41:57.564Z] 21:41:57     INFO - GECKO(1062) |     #13 mozilla::AutoTaskDispatcher::TaskGroupRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:219:39 (libxul.so+0x35d142d) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.564Z] 21:41:57     INFO - GECKO(1062) |     #14 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:257:20 (libxul.so+0x35c797b) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.565Z] 21:41:57     INFO - GECKO(1062) |     #15 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:456:14 (libxul.so+0x35ef24e) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.565Z] 21:41:57     INFO - GECKO(1062) |     #16 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1149:16 (libxul.so+0x35e696d) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.566Z] 21:41:57     INFO - GECKO(1062) |     #17 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35ecc24) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.567Z] 21:41:57     INFO - GECKO(1062) |     #18 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:299:20 (libxul.so+0x40b84be) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.567Z] 21:41:57     INFO - GECKO(1062) |     #19 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4036578) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.568Z] 21:41:57     INFO - GECKO(1062) |     #20 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.568Z] 21:41:57     INFO - GECKO(1062) |     #21 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.569Z] 21:41:57     INFO - GECKO(1062) |     #22 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:366:10 (libxul.so+0x35e2533) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.569Z] 21:41:57     INFO - GECKO(1062) |     #23 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4aef8) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.570Z] 21:41:57     INFO - GECKO(1062) |   Thread T10 'Backgro~Pool #1' (tid=2258, running) created by main thread at:
[task 2024-10-05T21:41:57.570Z] 21:41:57     INFO - GECKO(1062) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc1c7b) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.571Z] 21:41:57     INFO - GECKO(1062) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x4219e) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.571Z] 21:41:57     INFO - GECKO(1062) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x374a4) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.572Z] 21:41:57     INFO - GECKO(1062) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x35e3d27) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.573Z] 21:41:57     INFO - GECKO(1062) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:606:22 (libxul.so+0x35eb892) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.573Z] 21:41:57     INFO - GECKO(1062) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x35f31ac) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.574Z] 21:41:57     INFO - GECKO(1062) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x35ee585) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.574Z] 21:41:57     INFO - GECKO(1062) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:218:17 (libxul.so+0x35ee585)
[task 2024-10-05T21:41:57.575Z] 21:41:57     INFO - GECKO(1062) |     #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:494:3 (libxul.so+0x35f0093) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.575Z] 21:41:57     INFO - GECKO(1062) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x35f0093)
[task 2024-10-05T21:41:57.576Z] 21:41:57     INFO - GECKO(1062) |     #10 BackgroundEventTarget::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:171:16 (libxul.so+0x35e90fc) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.576Z] 21:41:57     INFO - GECKO(1062) |     #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:121:26 (libxul.so+0x35c6576) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.583Z] 21:41:57     INFO - GECKO(1062) |     #12 mozilla::TaskQueue::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:73:14 (libxul.so+0x35bfb57) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.583Z] 21:41:57     INFO - GECKO(1062) |     #13 (anonymous namespace)::ChildImpl::ThreadInfoWrapper::InitStarter(mozilla::ipc::Endpoint<mozilla::ipc::PBackgroundStarterChild>&&) /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:368:18 (libxul.so+0x409aa9d) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.584Z] 21:41:57     INFO - GECKO(1062) |     #14 InitStarter<mozilla::dom::ContentChild> /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:353:7 (libxul.so+0x407a64f) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.588Z] 21:41:57     INFO - GECKO(1062) |     #15 InitContentStarter /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:1246:38 (libxul.so+0x407a64f)
[task 2024-10-05T21:41:57.589Z] 21:41:57     INFO - GECKO(1062) |     #16 mozilla::ipc::BackgroundChild::InitContentStarter(mozilla::dom::ContentChild*) /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:714:3 (libxul.so+0x407a64f)
[task 2024-10-05T21:41:57.590Z] 21:41:57     INFO - GECKO(1062) |     #17 mozilla::dom::ContentProcess::InfallibleInit(int, char**) /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:185:3 (libxul.so+0x8032046) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.590Z] 21:41:57     INFO - GECKO(1062) |     #18 mozilla::dom::ContentProcess::Init(int, char**) /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:71:3 (libxul.so+0x8031712) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |     #19 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:586:21 (libxul.so+0x96e4a9c) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |     #20 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:63:12 (libxul.so+0x96f19a2) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |     #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:403:22 (firefox-bin+0x1401ad) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |   Thread T24 'MediaDe~hine #1' (tid=2300, running) created by main thread at:
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc1c7b) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.591Z] 21:41:57     INFO - GECKO(1062) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x4219e) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.592Z] 21:41:57     INFO - GECKO(1062) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x374a4) (BuildId: 3365a910864c3dfad2d2d048fda80e891eebe228)
[task 2024-10-05T21:41:57.595Z] 21:41:57     INFO - GECKO(1062) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:615:20 (libxul.so+0x35e3d27) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.603Z] 21:41:57     INFO - GECKO(1062) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:606:22 (libxul.so+0x35eb892) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.606Z] 21:41:57     INFO - GECKO(1062) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x35f31ac) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.610Z] 21:41:57     INFO - GECKO(1062) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:168:10 (libxul.so+0x35ee585) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.611Z] 21:41:57     INFO - GECKO(1062) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:218:17 (libxul.so+0x35ee585)
[task 2024-10-05T21:41:57.613Z] 21:41:57     INFO - GECKO(1062) |     #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:494:3 (libxul.so+0x35f0093) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.614Z] 21:41:57     INFO - GECKO(1062) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x35f0093)
[task 2024-10-05T21:41:57.614Z] 21:41:57     INFO - GECKO(1062) |     #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:75:28 (libxul.so+0x35cae4e) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.614Z] 21:41:57     INFO - GECKO(1062) |     #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:121:26 (libxul.so+0x35c6576) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.615Z] 21:41:57     INFO - GECKO(1062) |     #12 mozilla::TaskQueue::Dispatch(already_AddRefed<nsIRunnable>, mozilla::AbstractThread::DispatchReason) /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:88:14 (libxul.so+0x35cb477) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.616Z] 21:41:57     INFO - GECKO(1062) |     #13 DispatchTaskGroup /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:278:20 (libxul.so+0x35d0a5c) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.616Z] 21:41:57     INFO - GECKO(1062) |     #14 mozilla::AutoTaskDispatcher::~AutoTaskDispatcher() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:123:7 (libxul.so+0x35d0a5c)
[task 2024-10-05T21:41:57.616Z] 21:41:57     INFO - GECKO(1062) |     #15 mozilla::AutoTaskDispatcher::~AutoTaskDispatcher() /builds/worker/workspace/obj-build/dist/include/mozilla/TaskDispatcher.h:110:25 (libxul.so+0x35d0c05) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.617Z] 21:41:57     INFO - GECKO(1062) |     #16 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/unique_ptr.h:81:2 (libxul.so+0x35caa35) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.617Z] 21:41:57     INFO - GECKO(1062) |     #17 reset /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/unique_ptr.h:385:4 (libxul.so+0x35caa35)
[task 2024-10-05T21:41:57.618Z] 21:41:57     INFO - GECKO(1062) |     #18 MaybeFireTailDispatcher /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:191:23 (libxul.so+0x35caa35)
[task 2024-10-05T21:41:57.618Z] 21:41:57     INFO - GECKO(1062) |     #19 OnProcessNextEvent /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp:153:5 (libxul.so+0x35caa35)
[task 2024-10-05T21:41:57.619Z] 21:41:57     INFO - GECKO(1062) |     #20 non-virtual thunk to mozilla::XPCOMThreadWrapper::AfterProcessNextEvent(nsIThreadInternal*, bool) /builds/worker/checkouts/gecko/xpcom/threads/AbstractThread.cpp (libxul.so+0x35caa35)
[task 2024-10-05T21:41:57.619Z] 21:41:57     INFO - GECKO(1062) |     #21 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1180:3 (libxul.so+0x35e6bcc) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.620Z] 21:41:57     INFO - GECKO(1062) |     #22 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x35ecc24) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.620Z] 21:41:57     INFO - GECKO(1062) |     #23 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x40b7c56) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.621Z] 21:41:57     INFO - GECKO(1062) |     #24 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:267:30 (libxul.so+0x40b83fb) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.621Z] 21:41:57     INFO - GECKO(1062) |     #25 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4036578) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.622Z] 21:41:57     INFO - GECKO(1062) |     #26 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.623Z] 21:41:57     INFO - GECKO(1062) |     #27 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.623Z] 21:41:57     INFO - GECKO(1062) |     #28 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x871e363) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.623Z] 21:41:57     INFO - GECKO(1062) |     #29 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:469:33 (libxul.so+0x88058cc) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.624Z] 21:41:57     INFO - GECKO(1062) |     #30 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:684:20 (libxul.so+0x96e5a9f) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.624Z] 21:41:57     INFO - GECKO(1062) |     #31 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x40b83aa) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.628Z] 21:41:57     INFO - GECKO(1062) |     #32 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4036578) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.628Z] 21:41:57     INFO - GECKO(1062) |     #33 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.629Z] 21:41:57     INFO - GECKO(1062) |     #34 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4036578)
[task 2024-10-05T21:41:57.630Z] 21:41:57     INFO - GECKO(1062) |     #35 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:619:34 (libxul.so+0x96e4ac1) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.630Z] 21:41:57     INFO - GECKO(1062) |     #36 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:63:12 (libxul.so+0x96f19a2) (BuildId: 56e66d1987fd7acab51e512f622af40c7b3911c5)
[task 2024-10-05T21:41:57.630Z] 21:41:57     INFO - GECKO(1062) |     #37 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:403:22 (firefox-bin+0x1401ad) (BuildId: 5464e59a4f20c52be1b1a1a8b93d2ce3a5c3f335)
[task 2024-10-05T21:41:57.631Z] 21:41:57     INFO - GECKO(1062) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/media/mediasink/AudioSink.cpp:138:35 in mozilla::AudioSink::InitializeAudioStream(mozilla::AudioSink::PlaybackParams const&, RefPtr<AudioDeviceInfo> const&, mozilla::AudioSink::InitializationType)
[task 2024-10-05T21:41:57.632Z] 21:41:57     INFO - GECKO(1062) | ==================
[task 2024-10-05T21:41:57.724Z] 21:41:57     INFO - GECKO(1062) | [Parent 1062, IPC I/O Parent] WARNING: process 2232 exited on signal 6: file /builds/worker/checkouts/gecko/ipc/chromium/src/base/process_util_posix.cc:335
[task 2024-10-05T21:41:58.256Z] 21:41:58     INFO - GECKO(1062) | JavaScript error: resource://gre/actors/AudioPlaybackParent.sys.mjs, line 21: TypeError: can't access property "audioPlaybackStopped", browser is null
[task 2024-10-05T21:41:58.791Z] 21:41:58     INFO - GECKO(1062) | MEMORY STAT | vsize 120591172MB | residentFast 1236MB
[task 2024-10-05T21:41:58.793Z] 21:41:58     INFO - TEST-OK | browser/base/content/test/tabMediaIndicator/browser_mediaplayback_audibility_change.js | took 20622ms
```

---

## Comment 1 by karlt@mozbugz.karlt.net
*2024-10-09T01:53:34Z*

The same race would occur with [any of the `PlaybackParams` members](https://searchfox.org/mozilla-central/rev/b784b4ed27d0fc41a9bbce7d666e1cfcac4778be/dom/media/mediasink/AudioSink.cpp#138-140), and `AudioStream::SetPlaybackRate()` and `SetPreservesPitch()` are [not thread-safe](https://searchfox.org/mozilla-central/rev/488d81581a9142d532bf814efa60564ff11599ca/dom/media/AudioStream.cpp#210,221).

`StartAudioSink()` is [called on the same thread](https://searchfox.org/mozilla-central/rev/b784b4ed27d0fc41a9bbce7d666e1cfcac4778be/dom/media/mediasink/AudioSinkWrapper.cpp#403,466) as [the setters](https://searchfox.org/mozilla-central/rev/b784b4ed27d0fc41a9bbce7d666e1cfcac4778be/dom/media/mediasink/AudioSinkWrapper.cpp#203,221,228), and so may be a better place for setting initial values.

The races do not involve array indices and so are unlikely to leak to security issues.

---

## Comment 2 by karlt@mozbugz.karlt.net
*2024-10-09T02:05:21Z*

(In reply to Karl Tomlinson (:karlt) from comment #1)
>  `AudioStream::SetPlaybackRate()` and `SetPreservesPitch()` are [not thread-safe](https://searchfox.org/mozilla-central/rev/488d81581a9142d532bf814efa60564ff11599ca/dom/media/AudioStream.cpp#210,221).

Those are actually [atomic](https://searchfox.org/mozilla-central/rev/488d81581a9142d532bf814efa60564ff11599ca/dom/media/AudioStream.h#373-374), so should be OK with this use.

---

## Comment 3 by karlt@mozbugz.karlt.net
*2024-10-09T06:12:44Z*

Created attachment 9429798
Bug 1922912 apply PlaybackParams at AudioSink::Start() r?padenot


for single thread access to AudioSinkWrapper::mParams.

---

## Comment 4 by dveditz@mozilla.com
*2024-10-09T21:20:43Z*

The data in the PlaybackParams don't look very useful for an exploit.

---

## Comment 5 by pulsebot@bmo.tld
*2024-10-10T05:58:03Z*

Pushed by ktomlinson@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d02b2a38841c
apply PlaybackParams at AudioSink::Start() r=padenot

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2024-10-10T22:15:13Z*

https://hg.mozilla.org/mozilla-central/rev/d02b2a38841c

---

## Comment 7 by tom@mozilla.com
*2024-11-21T16:53:42Z*

Created attachment 9439140
advisory.txt

---
