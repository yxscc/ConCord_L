# Comments for MOZILLA-1814856

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-02-03T11:06:09Z*

**Filed by:** smolnar [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=404475392&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/TRd9BQE9RUq72ppsTB8unQ/runs/0/artifacts/public/logs/live_backing.log

---
```
INFO - TEST-OK | browser/base/content/test/backforward/browser_history_menu.js | took 12116ms
[task 2023-02-03T10:30:35.574Z] 10:30:35     INFO - checking window state
[task 2023-02-03T10:30:37.822Z] 10:30:37     INFO - GECKO(1605) | Completed ShutdownLeaks collections in process 1727
[task 2023-02-03T10:30:37.872Z] 10:30:37     INFO - GECKO(1605) | Completed ShutdownLeaks collections in process 1776
[task 2023-02-03T10:30:37.946Z] 10:30:37     INFO - GECKO(1605) | Completed ShutdownLeaks collections in process 1703
[task 2023-02-03T10:30:38.035Z] 10:30:38     INFO - GECKO(1605) | Completed ShutdownLeaks collections in process 1831
[task 2023-02-03T10:30:39.233Z] 10:30:39     INFO - GECKO(1605) | Completed ShutdownLeaks collections in process 1605
[task 2023-02-03T10:30:39.234Z] 10:30:39     INFO - TEST-START | Shutdown
[task 2023-02-03T10:30:39.235Z] 10:30:39     INFO - Browser Chrome Test Summary
[task 2023-02-03T10:30:39.236Z] 10:30:39     INFO - Passed:  62
[task 2023-02-03T10:30:39.236Z] 10:30:39     INFO - Failed:  0
[task 2023-02-03T10:30:39.237Z] 10:30:39     INFO - Todo:    0
[task 2023-02-03T10:30:39.238Z] 10:30:39     INFO - Mode:    e10s
[task 2023-02-03T10:30:39.239Z] 10:30:39     INFO - *** End BrowserChrome Test Results ***
[task 2023-02-03T10:30:39.731Z] 10:30:39     INFO - GECKO(1605) | 1675420239729	Marionette	TRACE	Received observer notification quit-application
[task 2023-02-03T10:30:39.731Z] 10:30:39     INFO - GECKO(1605) | 1675420239730	Marionette	INFO	Stopped listening on port 2828
[task 2023-02-03T10:30:39.733Z] 10:30:39     INFO - GECKO(1605) | 1675420239732	Marionette	DEBUG	Marionette stopped listening
[task 2023-02-03T10:30:41.507Z] 10:30:41     INFO - GECKO(1605) | ==================
[task 2023-02-03T10:30:41.507Z] 10:30:41     INFO - GECKO(1605) | WARNING: ThreadSanitizer: data race (pid=1605)
[task 2023-02-03T10:30:41.508Z] 10:30:41     INFO - GECKO(1605) |   Read of size 1 at 0x7b5c0009ff08 by thread T45:
[task 2023-02-03T10:30:41.509Z] 10:30:41     INFO - GECKO(1605) |     #0 isSome /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:444:42 (libxul.so+0x846b5d7) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.511Z] 10:30:41     INFO - GECKO(1605) |     #1 operator* /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:825:3 (libxul.so+0x846b5d7)
[task 2023-02-03T10:30:41.511Z] 10:30:41     INFO - GECKO(1605) |     #2 operator* /builds/worker/workspace/obj-build/dist/include/mozilla/InitializedOnce.h:104:43 (libxul.so+0x846b5d7)
[task 2023-02-03T10:30:41.511Z] 10:30:41     INFO - GECKO(1605) |     #3 mozilla::dom::quota::QuotaManager::RecordShutdownStep(mozilla::Maybe<mozilla::dom::quota::Client::Type>, nsTSubstring<char> const&) /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:3273:31 (libxul.so+0x846b5d7)
[task 2023-02-03T10:30:41.511Z] 10:30:41     INFO - GECKO(1605) |     #4 RecordQuotaManagerShutdownStep /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:3256:3 (libxul.so+0x84ad1bb) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.512Z] 10:30:41     INFO - GECKO(1605) |     #5 MaybeRecordQuotaManagerShutdownStep /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:3264:5 (libxul.so+0x84ad1bb)
[task 2023-02-03T10:30:41.513Z] 10:30:41     INFO - GECKO(1605) |     #6 mozilla::dom::quota::(anonymous namespace)::ClearRequestBase::DeleteFiles(mozilla::dom::quota::QuotaManager&, mozilla::dom::quota::PersistenceType) /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:8709:17 (libxul.so+0x84ad1bb)
[task 2023-02-03T10:30:41.513Z] 10:30:41     INFO - GECKO(1605) |     #7 mozilla::dom::quota::(anonymous namespace)::ClearRequestBase::DoDirectoryWork(mozilla::dom::quota::QuotaManager&) /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp (libxul.so+0x84aca67) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.514Z] 10:30:41     INFO - GECKO(1605) |     #8 DirectoryWork /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:7106:3 (libxul.so+0x849cf86) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.515Z] 10:30:41     INFO - GECKO(1605) |     #9 mozilla::dom::quota::(anonymous namespace)::OriginOperationBase::Run() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:7029:12 (libxul.so+0x849cf86)
[task 2023-02-03T10:30:41.519Z] 10:30:41     INFO - GECKO(1605) |     #10 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1191:16 (libxul.so+0x41ef816) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.519Z] 10:30:41     INFO - GECKO(1605) |     #11 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x41f5fd6) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.519Z] 10:30:41     INFO - GECKO(1605) |     #12 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4ebccf8) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.519Z] 10:30:41     INFO - GECKO(1605) |     #13 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4dd51f7) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.519Z] 10:30:41     INFO - GECKO(1605) |     #14 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4dd51f7)
[task 2023-02-03T10:30:41.520Z] 10:30:41     INFO - GECKO(1605) |     #15 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4dd51f7)
INFO - GECKO(1605) |     #16 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:383:10 (libxul.so+0x41eae52) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.521Z] 10:30:41     INFO - GECKO(1605) |     #17 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 8c5c8c99aa8ac4fd06563cefa38dfca8e80cc54b)
[task 2023-02-03T10:30:41.522Z] 10:30:41     INFO - GECKO(1605) |   Previous write of size 1 at 0x7b5c0009ff08 by thread T8:
[task 2023-02-03T10:30:41.522Z] 10:30:41     INFO - GECKO(1605) |     #0 emplace<mozilla::TimeStamp> /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:846:11 (libxul.so+0x8466e6f) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.523Z] 10:30:41     INFO - GECKO(1605) |     #1 init<mozilla::TimeStamp, void> /builds/worker/workspace/obj-build/dist/include/mozilla/InitializedOnce.h:96:12 (libxul.so+0x8466e6f)
[task 2023-02-03T10:30:41.523Z] 10:30:41     INFO - GECKO(1605) |     #2 operator() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:3318:24 (libxul.so+0x8466e6f)
[task 2023-02-03T10:30:41.524Z] 10:30:41     INFO - GECKO(1605) |     #3 mozilla::dom::quota::QuotaManager::Shutdown() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:3474:3 (libxul.so+0x8466e6f)
[task 2023-02-03T10:30:41.525Z] 10:30:41     INFO - GECKO(1605) |     #4 mozilla::dom::quota::QuotaManager::ShutdownInstance() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2859:16 (libxul.so+0x84636fd) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.526Z] 10:30:41     INFO - GECKO(1605) |     #5 mozilla::dom::quota::RecvShutdownQuotaManager() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2546:3 (libxul.so+0x846367b) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.526Z] 10:30:41     INFO - GECKO(1605) |     #6 mozilla::ipc::BackgroundParentImpl::RecvShutdownQuotaManager() /builds/worker/checkouts/gecko/ipc/glue/BackgroundParentImpl.cpp:1072:8 (libxul.so+0x4e71a46) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.527Z] 10:30:41     INFO - GECKO(1605) |     #7 mozilla::ipc::PBackgroundParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundParent.cpp:4597:52 (libxul.so+0x4f384a1) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.528Z] 10:30:41     INFO - GECKO(1605) |     #8 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x4eb779c) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.528Z] 10:30:41     INFO - GECKO(1605) |     #9 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x4eb5ce7) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.529Z] 10:30:41     INFO - GECKO(1605) |     #10 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x4eb639b) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.530Z] 10:30:41     INFO - GECKO(1605) |     #11 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x4eb6dea) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.530Z] 10:30:41     INFO - GECKO(1605) |     #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1191:16 (libxul.so+0x41ef816) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.531Z] 10:30:41     INFO - GECKO(1605) |     #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x41f5fd6) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.532Z] 10:30:41     INFO - GECKO(1605) |     #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4ebccf8) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.534Z] 10:30:41     INFO - GECKO(1605) |     #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4dd51f7) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.534Z] 10:30:41     INFO - GECKO(1605) |     #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4dd51f7)
[task 2023-02-03T10:30:41.535Z] 10:30:41     INFO - GECKO(1605) |     #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4dd51f7)
[task 2023-02-03T10:30:41.536Z] 10:30:41     INFO - GECKO(1605) |     #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:383:10 (libxul.so+0x41eae52) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.536Z] 10:30:41     INFO - GECKO(1605) |     #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 8c5c8c99aa8ac4fd06563cefa38dfca8e80cc54b)
[task 2023-02-03T10:30:41.537Z] 10:30:41     INFO - GECKO(1605) |   Location is heap block of size 808 at 0x7b5c0009fe80 allocated by thread T8:
[task 2023-02-03T10:30:41.537Z] 10:30:41     INFO - GECKO(1605) |     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:667:5 (firefox-bin+0xb24b1) (BuildId: c351dcbe9f2001b79d538ddfca78b71d86bd424c)
[task 2023-02-03T10:30:41.538Z] 10:30:41     INFO - GECKO(1605) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x136a4b) (BuildId: c351dcbe9f2001b79d538ddfca78b71d86bd424c)
[task 2023-02-03T10:30:41.539Z] 10:30:41     INFO - GECKO(1605) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x846535c) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.539Z] 10:30:41     INFO - GECKO(1605) |     #3 MakeRefPtr<mozilla::dom::quota::QuotaManager, nsTString<char16_t> &, nsTString<char16_t> &> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:603:15 (libxul.so+0x846535c)
[task 2023-02-03T10:30:41.540Z] 10:30:41     INFO - GECKO(1605) |     #4 mozilla::dom::quota::QuotaManager::GetOrCreate() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2823:19 (libxul.so+0x846535c)
[task 2023-02-03T10:30:41.541Z] 10:30:41     INFO - GECKO(1605) |     #5 mozilla::dom::quota::QuotaManager::EnsureCreated() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2835:3 (libxul.so+0x8466bdd) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.541Z] 10:30:41     INFO - GECKO(1605) |     #6 FinishOpen /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:15598:3 (libxul.so+0x86ad348) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.542Z] 10:30:41     INFO - GECKO(1605) |     #7 mozilla::dom::indexedDB::(anonymous namespace)::FactoryOp::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:15681:7 (libxul.so+0x86ad348)
[task 2023-02-03T10:30:41.543Z] 10:30:41     INFO - GECKO(1605) |     #8 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1191:16 (libxul.so+0x41ef816) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.543Z] 10:30:41     INFO - GECKO(1605) |     #9 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x41f5fd6) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.544Z] 10:30:41     INFO - GECKO(1605) |     #10 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4ebccf8) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.544Z] 10:30:41     INFO - GECKO(1605) |     #11 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4dd51f7) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.544Z] 10:30:41     INFO - GECKO(1605) |     #12 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4dd51f7)
[task 2023-02-03T10:30:41.545Z] 10:30:41     INFO - GECKO(1605) |     #13 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4dd51f7)
[task 2023-02-03T10:30:41.545Z] 10:30:41     INFO - GECKO(1605) |     #14 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:383:10 (libxul.so+0x41eae52) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.546Z] 10:30:41     INFO - GECKO(1605) |     #15 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 8c5c8c99aa8ac4fd06563cefa38dfca8e80cc54b)
<...>
INFO - GECKO(1605) |   Thread T8 'IPDL Background' (tid=1619, running) created by main thread at:
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox-bin+0xb3c1d) (BuildId: c351dcbe9f2001b79d538ddfca78b71d86bd424c)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4948f) (BuildId: 8c5c8c99aa8ac4fd06563cefa38dfca8e80cc54b)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3e2a5) (BuildId: 8c5c8c99aa8ac4fd06563cefa38dfca8e80cc54b)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:618:18 (libxul.so+0x41ec977) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:542:12 (libxul.so+0x41f4f2f) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:173:57 (libxul.so+0x41fc9b5) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #6 NS_NewNamedThread<16UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:74:10 (libxul.so+0x4e78074) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.564Z] 10:30:41     INFO - GECKO(1605) |     #7 CreateBackgroundThread /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:889:7 (libxul.so+0x4e78074)
[task 2023-02-03T10:30:41.568Z] 10:30:41     INFO - GECKO(1605) |     #8 (anonymous namespace)::ParentImpl::AllocStarter(mozilla::dom::ContentParent*, mozilla::ipc::Endpoint<mozilla::ipc::PBackgroundStarterParent>&&, bool) /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:821:30 (libxul.so+0x4e78074)
[task 2023-02-03T10:30:41.568Z] 10:30:41     INFO - GECKO(1605) |     #9 Startup /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:1166:5 (libxul.so+0x4e783c5) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.569Z] 10:30:41     INFO - GECKO(1605) |     #10 mozilla::ipc::BackgroundChild::Startup() /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:694:35 (libxul.so+0x4e783c5)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #11 mozilla::dom::ContentParent::StartUp() /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:680:3 (libxul.so+0x88b8447) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #12 nsLayoutStatics::Initialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutStatics.cpp:150:3 (libxul.so+0x99bd436) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #13 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:104:7 (libxul.so+0x99bd364) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #14 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:371:5 (libxul.so+0x41bd139) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #15 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:421:51 (libxul.so+0x422e531) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #16 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1944:8 (libxul.so+0xb8f13d3) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #17 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5839:22 (libxul.so+0xb8fd21b) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.570Z] 10:30:41     INFO - GECKO(1605) |     #18 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xb8fd91a) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.571Z] 10:30:41     INFO - GECKO(1605) |     #19 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xb90a5a2) (BuildId: df0095c61ad5263d6b1ae189818505a011f77fa4)
[task 2023-02-03T10:30:41.571Z] 10:30:41     INFO - GECKO(1605) |     #20 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x134a89) (BuildId: c351dcbe9f2001b79d538ddfca78b71d86bd424c)
[task 2023-02-03T10:30:41.571Z] 10:30:41     INFO - GECKO(1605) |     #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x134a89)
[task 2023-02-03T10:30:41.571Z] 10:30:41     INFO - GECKO(1605) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:444:42 in isSome
[task 2023-02-03T10:30:41.571Z] 10:30:41     INFO - GECKO(1605) | ==================
[task 2023-02-03T10:30:41.618Z] 10:30:41     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2023-02-03T10:30:41.619Z] 10:30:41     INFO - Buffered messages finished
[task 2023-02-03T10:30:41.619Z] 10:30:41    ERROR - TEST-UNEXPECTED-FAIL | Last test finished | application terminated with exit code -6
[task 2023-02-03T10:30:41.620Z] 10:30:41     INFO - runtests.py | Application ran for: 0:00:35.348748
[task 2023-02-03T10:30:41.620Z] 10:30:41     INFO - zombiecheck | Reading PID log: /tmp/tmpwy5ga1v9pidlog
```

---

## Comment 1 by continuation@gmail.com
*2023-02-03T16:50:01Z*

Race on QuotaManager::mShutdownStartedAt maybe?

The IPDL background thread is doing QuotaManager::Shutdown() at the same time that the Quota Manager IO thread is doing QuotaManager::RecordShutdownStep.

I'll mark it moderate as I assume this is a process shutdown race which is likely hard to exploit.

---

## Comment 2 by jstutte@mozilla.com
*2023-03-24T14:51:13Z*

Created attachment 9324883
Bug 1814856 - Collapse QuotaManager::mShutdownStarted on gShutdown. r?#dom-storage-reviewers

---

## Comment 3 by jstutte@mozilla.com
*2023-03-24T15:53:15Z*

(In reply to Andrew McCreight [:mccr8] from comment #1)
> Race on QuotaManager::mShutdownStartedAt maybe?

Yes, exactly. Must be very hard to hit, as we start to read it only after the shutdown flag has been set which we set right before initializing the value.

> I'll mark it moderate as I assume this is a process shutdown race which is likely hard to exploit.

Sounds very reasonable, too.

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2023-03-30T15:17:26Z*

Collapse QuotaManager::mShutdownStarted on gShutdown. r=dom-storage-reviewers,janv
https://hg.mozilla.org/integration/autoland/rev/b80334ae642d58782e0721a6e20e38531a253790
https://hg.mozilla.org/mozilla-central/rev/b80334ae642d

---

## Comment 5 by ryanvm@gmail.com
*2023-03-30T17:04:42Z*

I'm going to assume that this isn't high-impact enough to warrant a late Beta uplift for 112, but let's plan to get this onto ESR next cycle if all looks good. And feel free to push back if you disagree!

---

## Comment 6 by jstutte@mozilla.com
*2023-03-30T17:10:24Z*

(In reply to Ryan VanderMeulen [:RyanVM] from comment #5)
> I'm going to assume that this isn't high-impact enough to warrant a late Beta uplift for 112, but let's plan to get this onto ESR next cycle if all looks good. And feel free to push back if you disagree!

Sounds good, thanks. Keeping an ni?  on it.

---

## Comment 7 by jstutte@mozilla.com
*2023-04-20T08:06:24Z*

Comment on attachment 9324883
Bug 1814856 - Collapse QuotaManager::mShutdownStarted on gShutdown. r?#dom-storage-reviewers

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: After all it is a potential race, even if it is only happening during shutdown.
* **User impact if declined**: Hard to say, there are a handful of crashes on crash-stats inside `QuotaManager::RecordShutdownStep` but it is not easy to say if they are caused by this.
* **Fix Landed on Version**: 113
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The code in that area did not change much since 102 and the patch is pretty simple.

---

## Comment 8 by ryanvm@gmail.com
*2023-04-20T17:51:03Z*

Comment on attachment 9324883
Bug 1814856 - Collapse QuotaManager::mShutdownStarted on gShutdown. r?#dom-storage-reviewers

Approved for 102.11esr.

---

## Comment 9 by ryanvm@gmail.com
*2023-04-20T17:53:40Z*

https://hg.mozilla.org/releases/mozilla-esr102/rev/0f7e699e5c18

---
