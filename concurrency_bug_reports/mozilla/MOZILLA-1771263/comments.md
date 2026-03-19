# Comments for MOZILLA-1771263

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-05-26T04:37:44Z*

**Filed by:** ctuns [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=379322447&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/aFU0IILfS5OW0vlTb9q8DA/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-05-26T04:13:26.758Z] 04:13:26     INFO - TEST-START | netwerk/test/browser/browser_test_io_activity.js
[task 2022-05-26T04:13:28.654Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/places.sqlite-wal
[task 2022-05-26T04:13:28.661Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/places.sqlite
[task 2022-05-26T04:13:28.664Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/content-prefs.sqlite
[task 2022-05-26T04:13:28.666Z] 04:13:28     INFO - GECKO(9013) | console.log: socket://127.0.0.1:11999
[task 2022-05-26T04:13:28.668Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/protections.sqlite
[task 2022-05-26T04:13:28.670Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/prefs-1.js
[task 2022-05-26T04:13:28.671Z] 04:13:28     INFO - GECKO(9013) | console.log: file:///tmp/tmph9gcijrk.mozrunner/sessionstore-backups/recovery.jsonlz4.tmp
[task 2022-05-26T04:13:29.036Z] 04:13:29     INFO - GECKO(9013) | MEMORY STAT | vsize 130567770MB | residentFast 1009MB
[task 2022-05-26T04:13:29.038Z] 04:13:29     INFO - TEST-OK | netwerk/test/browser/browser_test_io_activity.js | took 2279ms
[task 2022-05-26T04:13:29.115Z] 04:13:29     INFO - checking window state
[task 2022-05-26T04:13:31.224Z] 04:13:31     INFO - GECKO(9013) | Completed ShutdownLeaks collections in process 9279
[task 2022-05-26T04:13:31.259Z] 04:13:31     INFO - GECKO(9013) | Completed ShutdownLeaks collections in process 9109
[task 2022-05-26T04:13:31.388Z] 04:13:31     INFO - GECKO(9013) | Completed ShutdownLeaks collections in process 9159
[task 2022-05-26T04:13:31.464Z] 04:13:31     INFO - GECKO(9013) | Completed ShutdownLeaks collections in process 9082
[task 2022-05-26T04:13:32.631Z] 04:13:32     INFO - GECKO(9013) | Completed ShutdownLeaks collections in process 9013
[task 2022-05-26T04:13:32.632Z] 04:13:32     INFO - TEST-START | Shutdown
[task 2022-05-26T04:13:32.633Z] 04:13:32     INFO - Browser Chrome Test Summary
[task 2022-05-26T04:13:32.633Z] 04:13:32     INFO - Passed:  38
[task 2022-05-26T04:13:32.634Z] 04:13:32     INFO - Failed:  0
[task 2022-05-26T04:13:32.634Z] 04:13:32     INFO - Todo:    0
[task 2022-05-26T04:13:32.635Z] 04:13:32     INFO - Mode:    e10s
[task 2022-05-26T04:13:32.635Z] 04:13:32     INFO - *** End BrowserChrome Test Results ***
[task 2022-05-26T04:13:33.006Z] 04:13:33     INFO - GECKO(9013) | 1653538413005	Marionette	TRACE	Received observer notification quit-application
[task 2022-05-26T04:13:33.007Z] 04:13:33     INFO - GECKO(9013) | 1653538413006	Marionette	INFO	Stopped listening on port 2828
[task 2022-05-26T04:13:33.010Z] 04:13:33     INFO - GECKO(9013) | 1653538413007	Marionette	DEBUG	Marionette stopped listening
[task 2022-05-26T04:13:33.325Z] 04:13:33     INFO - GECKO(9013) | ==================
[task 2022-05-26T04:13:33.331Z] 04:13:33     INFO - GECKO(9013) | WARNING: ThreadSanitizer: data race (pid=9013)
[task 2022-05-26T04:13:33.331Z] 04:13:33     INFO - GECKO(9013) |   Read of size 8 at 0x7fbfa479ee40 by thread T102:
[task 2022-05-26T04:13:33.331Z] 04:13:33     INFO - GECKO(9013) |     #0 get /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:150:27 (libxul.so+0x130ff26) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.332Z] 04:13:33     INFO - GECKO(9013) |     #1 operator==<mozilla::net::IOActivityMonitor> /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:250:1 (libxul.so+0x130ff26)
[task 2022-05-26T04:13:33.332Z] 04:13:33     INFO - GECKO(9013) |     #2 operator!=<mozilla::net::IOActivityMonitor> /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:250:1 (libxul.so+0x130ff26)
[task 2022-05-26T04:13:33.332Z] 04:13:33     INFO - GECKO(9013) |     #3 mozilla::net::IOActivityMonitor::IsActive() /builds/worker/checkouts/gecko/netwerk/base/IOActivityMonitor.cpp:298:55 (libxul.so+0x130ff26)
[task 2022-05-26T04:13:33.332Z] 04:13:33     INFO - GECKO(9013) |     #4 nsFileStreamBase::DoOpen() /builds/worker/checkouts/gecko/netwerk/base/nsFileStreams.cpp:328:22 (libxul.so+0x136d6d1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.333Z] 04:13:33     INFO - GECKO(9013) |     #5 MaybeOpen /builds/worker/checkouts/gecko/netwerk/base/nsFileStreams.cpp:289:10 (libxul.so+0x136ff64) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.333Z] 04:13:33     INFO - GECKO(9013) |     #6 nsFileOutputStream::Init(nsIFile*, int, int, int) /builds/worker/checkouts/gecko/netwerk/base/nsFileStreams.cpp:672:10 (libxul.so+0x136ff64)
[task 2022-05-26T04:13:33.335Z] 04:13:33     INFO - GECKO(9013) |     #7 mozilla::dom::IOUtils::WriteSync(nsIFile*, mozilla::Span<unsigned char const, 18446744073709551615ul> const&, mozilla::dom::IOUtils::InternalWriteOpts const&) /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:1225:31 (libxul.so+0x5259394) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.335Z] 04:13:33     INFO - GECKO(9013) |     #8 operator() /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:580:22 (libxul.so+0x5272897) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.335Z] 04:13:33     INFO - GECKO(9013) |     #9 operator() /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:1977:62 (libxul.so+0x5272897)
[task 2022-05-26T04:13:33.341Z] 04:13:33     INFO - GECKO(9013) |     #10 mozilla::detail::RunnableFunction<RefPtr<mozilla::MozPromise<mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock, mozilla::dom::IOUtils::IOError, true> > mozilla::dom::IOUtils::EventQueue::Dispatch<unsigned int, auto mozilla::dom::IOUtils::WriteJSON(mozilla::dom::GlobalObject&, nsTSubstring<char16_t> const&, JS::Handle<JS::Value>, mozilla::dom::WriteOptions const&, mozilla::ErrorResult&)::$_7::operator()<mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock>(mozilla::dom::Promise*, mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock&) const::'lambda'()>(auto mozilla::dom::IOUtils::WriteJSON(mozilla::dom::GlobalObject&, nsTSubstring<char16_t> const&, JS::Handle<JS::Value>, mozilla::dom::WriteOptions const&, mozilla::ErrorResult&)::$_7::operator()<mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock>(mozilla::dom::Promise*, mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock&) const::'lambda'())::'lambda'()>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:531:5 (libxul.so+0x5272897)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #11 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x11b349f) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #12 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:310:14 (libxul.so+0x11cd971) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #13 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1174:16 (libxul.so+0x11c4da8) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #14 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:465:10 (libxul.so+0x11cb255) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #15 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x1e1e42e) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #16 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d3dccc) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #17 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #18 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #19 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:378:10 (libxul.so+0x11c02aa) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #20 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x45f5d) (BuildId: 41f54c8558946277ef23d47b768a79e38d0ae9ee)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |   Previous write of size 8 at 0x7fbfa479ee40 by main thread (mutexes: write M0):
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #0 AssignAssumingAddRef /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:171:13 (libxul.so+0x1310e05) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #1 AssignWithAddref /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:166:5 (libxul.so+0x1310e05)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #2 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:120:5 (libxul.so+0x1310e05)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #3 ShutdownInternal /builds/worker/checkouts/gecko/netwerk/base/IOActivityMonitor.cpp:345:13 (libxul.so+0x1310e05)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #4 mozilla::net::IOActivityMonitor::Shutdown() /builds/worker/checkouts/gecko/netwerk/base/IOActivityMonitor.cpp:339:15 (libxul.so+0x1310e05)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #5 mozilla::net::nsSocketTransportService::ShutdownThread() /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:883:3 (libxul.so+0x13d5493) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.342Z] 04:13:33     INFO - GECKO(9013) |     #6 mozilla::net::nsSocketTransportService::Shutdown(bool) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:841:12 (libxul.so+0x13d5173) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.343Z] 04:13:33     INFO - GECKO(9013) |     #7 mozilla::net::nsIOService::SetOfflineInternal(bool, bool) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp:1356:57 (libxul.so+0x13796d7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.343Z] 04:13:33     INFO - GECKO(9013) |     #8 mozilla::net::nsIOService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp (libxul.so+0x137af33) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.344Z] 04:13:33     INFO - GECKO(9013) |     #9 non-virtual thunk to mozilla::net::nsIOService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsIOService.cpp (libxul.so+0x137b3e9) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.344Z] 04:13:33     INFO - GECKO(9013) |     #10 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0x111a043) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.345Z] 04:13:33     INFO - GECKO(9013) |     #11 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:291:19 (libxul.so+0x111da46) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.345Z] 04:13:33     INFO - GECKO(9013) |     #12 AdvanceShutdownPhaseInternal /builds/worker/checkouts/gecko/xpcom/base/AppShutdown.cpp:372:21 (libxul.so+0x1090c81) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.346Z] 04:13:33     INFO - GECKO(9013) |     #13 mozilla::AppShutdown::AdvanceShutdownPhase(mozilla::ShutdownPhase, char16_t const*, nsCOMPtr<nsISupports> const&) /builds/worker/checkouts/gecko/xpcom/base/AppShutdown.cpp:391:3 (libxul.so+0x1090c81)
[task 2022-05-26T04:13:33.347Z] 04:13:33     INFO - GECKO(9013) |     #14 nsXREDirProvider::DoShutdown() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:973:5 (libxul.so+0x84ed769) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.347Z] 04:13:33     INFO - GECKO(9013) |     #15 ScopedXPCOMStartup::~ScopedXPCOMStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:2041:26 (libxul.so+0x84d1e86) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.348Z] 04:13:33     INFO - GECKO(9013) |     #16 operator() /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:463:5 (libxul.so+0x84dd0e2) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.348Z] 04:13:33     INFO - GECKO(9013) |     #17 reset /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:305:7 (libxul.so+0x84dd0e2)
[task 2022-05-26T04:13:33.349Z] 04:13:33     INFO - GECKO(9013) |     #18 mozilla::UniquePtr<ScopedXPCOMStartup, mozilla::DefaultDelete<ScopedXPCOMStartup> >::operator=(std::nullptr_t) /builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h:275:5 (libxul.so+0x84dd0e2)
[task 2022-05-26T04:13:33.349Z] 04:13:33     INFO - GECKO(9013) |     #19 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5945:16 (libxul.so+0x84dccfc) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.350Z] 04:13:33     INFO - GECKO(9013) |     #20 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5983:21 (libxul.so+0x84dd324) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.350Z] 04:13:33     INFO - GECKO(9013) |     #21 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84e8ec2) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.351Z] 04:13:33     INFO - GECKO(9013) |     #22 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.351Z] 04:13:33     INFO - GECKO(9013) |     #23 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-05-26T04:13:33.352Z] 04:13:33     INFO - GECKO(9013) |   Location is global 'gInstance' of size 8 at 0x7fbfa479ee40 (libxul.so+0xdf2be40)
[task 2022-05-26T04:13:33.352Z] 04:13:33     INFO - GECKO(9013) |   Mutex M0 (0x7b180002e538) created at:
[task 2022-05-26T04:13:33.353Z] 04:13:33     INFO - GECKO(9013) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1316:3 (firefox+0x5f7df) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.353Z] 04:13:33     INFO - GECKO(9013) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:78:3 (firefox+0x145c42) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.354Z] 04:13:33     INFO - GECKO(9013) |     #2 OffTheBooksMutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:46:12 (libxul.so+0x130fdb8) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.354Z] 04:13:33     INFO - GECKO(9013) |     #3 Mutex /builds/worker/workspace/obj-build/dist/include/mozilla/Mutex.h:125:39 (libxul.so+0x130fdb8)
[task 2022-05-26T04:13:33.355Z] 04:13:33     INFO - GECKO(9013) |     #4 mozilla::net::IOActivityMonitor::IOActivityMonitor() /builds/worker/checkouts/gecko/netwerk/base/IOActivityMonitor.cpp:248:42 (libxul.so+0x130fdb8)
[task 2022-05-26T04:13:33.355Z] 04:13:33     INFO - GECKO(9013) |     #5 mozilla::net::IOActivityMonitor::Init() /builds/worker/checkouts/gecko/netwerk/base/IOActivityMonitor.cpp:304:39 (libxul.so+0x13103ac) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.356Z] 04:13:33     INFO - GECKO(9013) |     #6 mozilla::net::nsSocketTransportService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp:1581:12 (libxul.so+0x13d832d) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.356Z] 04:13:33     INFO - GECKO(9013) |     #7 non-virtual thunk to mozilla::net::nsSocketTransportService::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/base/nsSocketTransportService2.cpp (libxul.so+0x13d8689) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.357Z] 04:13:33     INFO - GECKO(9013) |     #8 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0x111a043) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.357Z] 04:13:33     INFO - GECKO(9013) |     #9 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:291:19 (libxul.so+0x111da46) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.358Z] 04:13:33     INFO - GECKO(9013) |     #10 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x11f5995) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.358Z] 04:13:33     INFO - GECKO(9013) |     #11 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:963:10 (libxul.so+0x1fae846) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.359Z] 04:13:33     INFO - GECKO(9013) |     #12 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95a1c7a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.359Z] 04:13:33     INFO - GECKO(9013) |     #13 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95a1c7a)
[task 2022-05-26T04:13:33.360Z] 04:13:33     INFO - GECKO(9013) |     #14 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x9597806) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.361Z] 04:13:33     INFO - GECKO(9013) |     #15 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:578:10 (libxul.so+0x9597806)
[task 2022-05-26T04:13:33.361Z] 04:13:33     INFO - GECKO(9013) |     #16 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3314:16 (libxul.so+0x9597806)
[task 2022-05-26T04:13:33.363Z] 04:13:33     INFO - GECKO(9013) |     #17 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:389:13 (libxul.so+0x958a8e7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.363Z] 04:13:33     INFO - GECKO(9013) |     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95a1e01) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.364Z] 04:13:33     INFO - GECKO(9013) |     #19 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.365Z] 04:13:33     INFO - GECKO(9013) |     #20 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.367Z] 04:13:33     INFO - GECKO(9013) |     #21 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1590:10 (libxul.so+0x893fa07) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.368Z] 04:13:33     INFO - GECKO(9013) |     #22 js::jit::InterpretResume(JSContext*, JS::Handle<JSObject*>, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/VMFunctions.cpp:1093:10 (libxul.so+0x8f1c87e) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.369Z] 04:13:33     INFO - GECKO(9013) |     #23 <null> <null> (0x7fbf0d7a89e0)
[task 2022-05-26T04:13:33.370Z] 04:13:33     INFO - GECKO(9013) |     #24 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:379:32 (libxul.so+0x958a7f1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.371Z] 04:13:33     INFO - GECKO(9013) |     #25 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95a1e01) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.372Z] 04:13:33     INFO - GECKO(9013) |     #26 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.374Z] 04:13:33     INFO - GECKO(9013) |     #27 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.375Z] 04:13:33     INFO - GECKO(9013) |     #28 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1590:10 (libxul.so+0x893fa07) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.376Z] 04:13:33     INFO - GECKO(9013) |     #29 AsyncFunctionResume(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, ResumeKind, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:152:8 (libxul.so+0x8718ad8) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.377Z] 04:13:33     INFO - GECKO(9013) |     #30 js::AsyncFunctionAwaitedFulfilled(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:193:10 (libxul.so+0x8718857) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.378Z] 04:13:33     INFO - GECKO(9013) |     #31 AsyncFunctionPromiseReactionJob /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2113:12 (libxul.so+0x88bd160) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.379Z] 04:13:33     INFO - GECKO(9013) |     #32 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2176:12 (libxul.so+0x88bd160)
[task 2022-05-26T04:13:33.379Z] 04:13:33     INFO - GECKO(9013) |     #33 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95a1c7a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.380Z] 04:13:33     INFO - GECKO(9013) |     #34 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95a1c7a)
[task 2022-05-26T04:13:33.380Z] 04:13:33     INFO - GECKO(9013) |     #35 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.381Z] 04:13:33     INFO - GECKO(9013) |     #36 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.381Z] 04:13:33     INFO - GECKO(9013) |     #37 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x8739dc1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.382Z] 04:13:33     INFO - GECKO(9013) |     #38 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:35:8 (libxul.so+0x31f030e) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.382Z] 04:13:33     INFO - GECKO(9013) |     #39 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:89:12 (libxul.so+0x10b1dde) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.383Z] 04:13:33     INFO - GECKO(9013) |     #40 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:102:12 (libxul.so+0x10b1dde)
[task 2022-05-26T04:13:33.383Z] 04:13:33     INFO - GECKO(9013) |     #41 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0x10b1dde)
[task 2022-05-26T04:13:33.384Z] 04:13:33     INFO - GECKO(9013) |     #42 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:674:17 (libxul.so+0x109ee93) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.384Z] 04:13:33     INFO - GECKO(9013) |     #43 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:463:3 (libxul.so+0x109fbe7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.385Z] 04:13:33     INFO - GECKO(9013) |     #44 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1481:28 (libxul.so+0x1f72aff) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.385Z] 04:13:33     INFO - GECKO(9013) |     #45 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1217:24 (libxul.so+0x11c50a6) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.386Z] 04:13:33     INFO - GECKO(9013) |     #46 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:465:10 (libxul.so+0x11cb255) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.386Z] 04:13:33     INFO - GECKO(9013) |     #47 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x1e1d80b) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.387Z] 04:13:33     INFO - GECKO(9013) |     #48 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d3dccc) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.387Z] 04:13:33     INFO - GECKO(9013) |     #49 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.389Z] 04:13:33     INFO - GECKO(9013) |     #50 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.389Z] 04:13:33     INFO - GECKO(9013) |     #51 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5a66556) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.389Z] 04:13:33     INFO - GECKO(9013) |     #52 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x839d8b3) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.389Z] 04:13:33     INFO - GECKO(9013) |     #53 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5731:22 (libxul.so+0x84dc1f7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.390Z] 04:13:33     INFO - GECKO(9013) |     #54 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5916:8 (libxul.so+0x84dccaf) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.390Z] 04:13:33     INFO - GECKO(9013) |     #55 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5983:21 (libxul.so+0x84dd324) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.390Z] 04:13:33     INFO - GECKO(9013) |     #56 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84e8ec2) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.391Z] 04:13:33     INFO - GECKO(9013) |     #57 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.391Z] 04:13:33     INFO - GECKO(9013) |     #58 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-05-26T04:13:33.392Z] 04:13:33     INFO - GECKO(9013) |   Thread T102 'BgIOThr~Pool #3' (tid=9575, running) created by main thread at:
[task 2022-05-26T04:13:33.392Z] 04:13:33     INFO - GECKO(9013) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox+0x5dfdd) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.393Z] 04:13:33     INFO - GECKO(9013) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3cfb5) (BuildId: 41f54c8558946277ef23d47b768a79e38d0ae9ee)
[task 2022-05-26T04:13:33.393Z] 04:13:33     INFO - GECKO(9013) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x320a5) (BuildId: 41f54c8558946277ef23d47b768a79e38d0ae9ee)
[task 2022-05-26T04:13:33.394Z] 04:13:33     INFO - GECKO(9013) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:604:18 (libxul.so+0x11c1d45) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.394Z] 04:13:33     INFO - GECKO(9013) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:534:12 (libxul.so+0x11ca164) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.395Z] 04:13:33     INFO - GECKO(9013) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:161:57 (libxul.so+0x11d2374) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.396Z] 04:13:33     INFO - GECKO(9013) |     #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:153:10 (libxul.so+0x11ccf15) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.396Z] 04:13:33     INFO - GECKO(9013) |     #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:123:17 (libxul.so+0x11ccf15)
[task 2022-05-26T04:13:33.400Z] 04:13:33     INFO - GECKO(9013) |     #8 nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:362:5 (libxul.so+0x11ce41a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.400Z] 04:13:33     INFO - GECKO(9013) |     #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x11ceb28) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.400Z] 04:13:33     INFO - GECKO(9013) |     #10 BackgroundEventTarget::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:161:16 (libxul.so+0x11c77ba) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.400Z] 04:13:33     INFO - GECKO(9013) |     #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:122:26 (libxul.so+0x11b1fa1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.401Z] 04:13:33     INFO - GECKO(9013) |     #12 mozilla::TaskQueue::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:73:14 (libxul.so+0x11d5f08) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.401Z] 04:13:33     INFO - GECKO(9013) |     #13 Dispatch<mozilla::Ok, (lambda at /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:620:13)> /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:1974:27 (libxul.so+0x5251b53) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.401Z] 04:13:33     INFO - GECKO(9013) |     #14 DispatchAndResolve<mozilla::Ok, (lambda at /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:620:13)> /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:301:42 (libxul.so+0x5251b53)
[task 2022-05-26T04:13:33.402Z] 04:13:33     INFO - GECKO(9013) |     #15 operator()<mozilla::DataMutexBase<mozilla::dom::IOUtils::State, mozilla::StaticMutexNameless>::AutoLock> /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:618:9 (libxul.so+0x5251b53)
[task 2022-05-26T04:13:33.402Z] 04:13:33     INFO - GECKO(9013) |     #16 WithPromiseAndState<(lambda at /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:614:24)> /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:282:5 (libxul.so+0x5251b53)
[task 2022-05-26T04:13:33.403Z] 04:13:33     INFO - GECKO(9013) |     #17 mozilla::dom::IOUtils::Remove(mozilla::dom::GlobalObject&, nsTSubstring<char16_t> const&, mozilla::dom::RemoveOptions const&, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/system/IOUtils.cpp:613:10 (libxul.so+0x5251b53)
[task 2022-05-26T04:13:33.404Z] 04:13:33     INFO - GECKO(9013) |     #18 mozilla::dom::IOUtils_Binding::remove(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/IOUtilsBinding.cpp:1629:39 (libxul.so+0x2f08b45) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.404Z] 04:13:33     INFO - GECKO(9013) |     #19 mozilla::dom::StaticMethodPromiseWrapper(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3310:13 (libxul.so+0x3cd6f6a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.405Z] 04:13:33     INFO - GECKO(9013) |     #20 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95a1c7a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.405Z] 04:13:33     INFO - GECKO(9013) |     #21 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95a1c7a)
[task 2022-05-26T04:13:33.406Z] 04:13:33     INFO - GECKO(9013) |     #22 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x9597806) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.407Z] 04:13:33     INFO - GECKO(9013) |     #23 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:578:10 (libxul.so+0x9597806)
[task 2022-05-26T04:13:33.407Z] 04:13:33     INFO - GECKO(9013) |     #24 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3314:16 (libxul.so+0x9597806)
[task 2022-05-26T04:13:33.408Z] 04:13:33     INFO - GECKO(9013) |     #25 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:389:13 (libxul.so+0x958a8e7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.408Z] 04:13:33     INFO - GECKO(9013) |     #26 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95a1e01) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.409Z] 04:13:33     INFO - GECKO(9013) |     #27 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.412Z] 04:13:33     INFO - GECKO(9013) |     #28 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.412Z] 04:13:33     INFO - GECKO(9013) |     #29 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1590:10 (libxul.so+0x893fa07) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.412Z] 04:13:33     INFO - GECKO(9013) |     #30 js::jit::InterpretResume(JSContext*, JS::Handle<JSObject*>, JS::Value*, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jit/VMFunctions.cpp:1093:10 (libxul.so+0x8f1c87e) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #31 <null> <null> (0x7fbf0d7a89e0)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #32 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:379:32 (libxul.so+0x958a7f1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #33 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95a1e01) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #34 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #35 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #36 js::CallSelfHostedFunction(JSContext*, JS::Handle<js::PropertyName*>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/SelfHosting.cpp:1590:10 (libxul.so+0x893fa07) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #37 AsyncFunctionResume(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, ResumeKind, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:152:8 (libxul.so+0x8718ad8) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #38 js::AsyncFunctionAwaitedFulfilled(JSContext*, JS::Handle<js::AsyncFunctionGeneratorObject*>, JS::Handle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/AsyncFunction.cpp:193:10 (libxul.so+0x8718857) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.413Z] 04:13:33     INFO - GECKO(9013) |     #39 AsyncFunctionPromiseReactionJob /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2113:12 (libxul.so+0x88bd160) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.414Z] 04:13:33     INFO - GECKO(9013) |     #40 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2176:12 (libxul.so+0x88bd160)
[task 2022-05-26T04:13:33.414Z] 04:13:33     INFO - GECKO(9013) |     #41 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95a1c7a) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.415Z] 04:13:33     INFO - GECKO(9013) |     #42 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95a1c7a)
[task 2022-05-26T04:13:33.415Z] 04:13:33     INFO - GECKO(9013) |     #43 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a2d5c) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.416Z] 04:13:33     INFO - GECKO(9013) |     #44 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95a2d5c)
[task 2022-05-26T04:13:33.416Z] 04:13:33     INFO - GECKO(9013) |     #45 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x8739dc1) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.417Z] 04:13:33     INFO - GECKO(9013) |     #46 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:35:8 (libxul.so+0x31f030e) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.417Z] 04:13:33     INFO - GECKO(9013) |     #47 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:89:12 (libxul.so+0x10b1dde) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.418Z] 04:13:33     INFO - GECKO(9013) |     #48 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:102:12 (libxul.so+0x10b1dde)
[task 2022-05-26T04:13:33.418Z] 04:13:33     INFO - GECKO(9013) |     #49 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0x10b1dde)
[task 2022-05-26T04:13:33.419Z] 04:13:33     INFO - GECKO(9013) |     #50 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:674:17 (libxul.so+0x109ee93) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.419Z] 04:13:33     INFO - GECKO(9013) |     #51 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:463:3 (libxul.so+0x109fbe7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.420Z] 04:13:33     INFO - GECKO(9013) |     #52 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1481:28 (libxul.so+0x1f72aff) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.420Z] 04:13:33     INFO - GECKO(9013) |     #53 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1217:24 (libxul.so+0x11c50a6) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.421Z] 04:13:33     INFO - GECKO(9013) |     #54 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:465:10 (libxul.so+0x11cb255) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.421Z] 04:13:33     INFO - GECKO(9013) |     #55 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x1e1d80b) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.422Z] 04:13:33     INFO - GECKO(9013) |     #56 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d3dccc) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.424Z] 04:13:33     INFO - GECKO(9013) |     #57 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.425Z] 04:13:33     INFO - GECKO(9013) |     #58 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d3dccc)
[task 2022-05-26T04:13:33.425Z] 04:13:33     INFO - GECKO(9013) |     #59 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5a66556) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.425Z] 04:13:33     INFO - GECKO(9013) |     #60 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x839d8b3) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.426Z] 04:13:33     INFO - GECKO(9013) |     #61 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5731:22 (libxul.so+0x84dc1f7) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.426Z] 04:13:33     INFO - GECKO(9013) |     #62 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5916:8 (libxul.so+0x84dccaf) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.426Z] 04:13:33     INFO - GECKO(9013) |     #63 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5983:21 (libxul.so+0x84dd324) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.427Z] 04:13:33     INFO - GECKO(9013) |     #64 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84e8ec2) (BuildId: 6c2ab51d6163ac4355f0366b583b03a7af0eb798)
[task 2022-05-26T04:13:33.427Z] 04:13:33     INFO - GECKO(9013) |     #65 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: 38fb139934195fd97c32f6c5e4b4969c2d7a3997)
[task 2022-05-26T04:13:33.428Z] 04:13:33     INFO - GECKO(9013) |     #66 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-05-26T04:13:33.428Z] 04:13:33     INFO - GECKO(9013) | SUMMARY: ThreadSanitizer: data race /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:150:27 in get
[task 2022-05-26T04:13:33.428Z] 04:13:33     INFO - GECKO(9013) | ==================
[task 2022-05-26T04:13:33.429Z] 04:13:33     INFO - GECKO(9013) | Exiting due to channel error.
[task 2022-05-26T04:13:33.429Z] 04:13:33     INFO - GECKO(9013) | Exiting due to channel error.
[task 2022-05-26T04:13:33.429Z] 04:13:33     INFO - GECKO(9013) | Exiting due to channel error.
[task 2022-05-26T04:13:33.429Z] 04:13:33     INFO - GECKO(9013) | Exiting due to channel error.
[task 2022-05-26T04:13:33.430Z] 04:13:33     INFO - GECKO(9013) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=2.40284) Exiting due to channel error.
[task 2022-05-26T04:13:33.430Z] 04:13:33     INFO - GECKO(9013) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=2.34052) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=43.5984) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=2.3762) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=31.5006) Exiting due to channel error.
[task 2022-05-26T04:13:34.417Z] 04:13:34     INFO - GECKO(9013) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=38.7006)
[task 2022-05-26T04:13:34.418Z] 04:13:34     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2022-05-26T04:13:34.419Z] 04:13:34     INFO - Buffered messages finished
[task 2022-05-26T04:13:34.419Z] 04:13:34    ERROR - TEST-UNEXPECTED-FAIL | Last test finished | application terminated with exit code -6
[task 2022-05-26T04:13:34.419Z] 04:13:34     INFO - runtests.py | Application ran for: 0:00:50.055412
[task 2022-05-26T04:13:34.420Z] 04:13:34     INFO - zombiecheck | Reading PID log: /tmp/tmplyd7a422pidlog
[task 2022-05-26T04:13:34.420Z] 04:13:34     INFO - ==> process 9013 launched child process 9029
[task 2022-05-26T04:13:34.421Z] 04:13:34     INFO - ==> process 9013 launched child process 9082
[task 2022-05-26T04:13:34.421Z] 04:13:34     INFO - ==> process 9013 launched child process 9109
[task 2022-05-26T04:13:34.422Z] 04:13:34     INFO - ==> process 9013 launched child process 9159
[task 2022-05-26T04:13:34.422Z] 04:13:34     INFO - ==> process 9013 launched child process 9171
[task 2022-05-26T04:13:34.423Z] 04:13:34     INFO - ==> process 9013 launched child process 9196
[task 2022-05-26T04:13:34.423Z] 04:13:34     INFO - ==> process 9013 launched child process 9234
[task 2022-05-26T04:13:34.423Z] 04:13:34     INFO - ==> process 9013 launched child process 9253
[task 2022-05-26T04:13:34.424Z] 04:13:34     INFO - ==> process 9013 launched child process 9279
[task 2022-05-26T04:13:34.424Z] 04:13:34     INFO - ==> process 9013 launched child process 9296
[task 2022-05-26T04:13:34.424Z] 04:13:34     INFO - ==> process 9013 launched child process 9334
[task 2022-05-26T04:13:34.425Z] 04:13:34     INFO - ==> process 9013 launched child process 9351
[task 2022-05-26T04:13:34.425Z] 04:13:34     INFO - ==> process 9013 launched child process 9372
[task 2022-05-26T04:13:34.428Z] 04:13:34     INFO - ==> process 9013 launched child process 9405
[task 2022-05-26T04:13:34.429Z] 04:13:34     INFO - ==> process 9013 launched child process 9449
[task 2022-05-26T04:13:34.429Z] 04:13:34     INFO - ==> process 9013 launched child process 9477
[task 2022-05-26T04:13:34.429Z] 04:13:34     INFO - ==> process 9013 launched child process 9480
[task 2022-05-26T04:13:34.429Z] 04:13:34     INFO - ==> process 9013 launched child process 9528
[task 2022-05-26T04:13:34.430Z] 04:13:34     INFO - ==> process 9013 launched child process 9531
[task 2022-05-26T04:13:34.430Z] 04:13:34     INFO - ==> process 9013 launched child process 9532
[task 2022-05-26T04:13:34.430Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9029
[task 2022-05-26T04:13:34.431Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9253
[task 2022-05-26T04:13:34.431Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9159
[task 2022-05-26T04:13:34.431Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9351
[task 2022-05-26T04:13:34.431Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9449
[task 2022-05-26T04:13:34.431Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9477
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9480
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9196
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9296
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9234
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9171
[task 2022-05-26T04:13:34.432Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9109
[task 2022-05-26T04:13:34.433Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9334
[task 2022-05-26T04:13:34.433Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9532
[task 2022-05-26T04:13:34.434Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9528
[task 2022-05-26T04:13:34.434Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9082
[task 2022-05-26T04:13:34.434Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9531
[task 2022-05-26T04:13:34.435Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9372
[task 2022-05-26T04:13:34.435Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9405
[task 2022-05-26T04:13:34.435Z] 04:13:34     INFO - zombiecheck | Checking for orphan process with PID: 9279
[task 2022-05-26T04:13:34.435Z] 04:13:34     INFO - Stopping web server
[task 2022-05-26T04:13:34.436Z] 04:13:34     INFO - Server shut down.
[task 2022-05-26T04:13:34.454Z] 04:13:34     INFO - Web server killed.
[task 2022-05-26T04:13:34.454Z] 04:13:34     INFO - Stopping web socket server
[task 2022-05-26T04:13:34.474Z] 04:13:34     INFO - Stopping ssltunnel
[task 2022-05-26T04:13:34.494Z] 04:13:34  WARNING - leakcheck | refcount logging is off, so leaks can't be detected!
<...>
[task 2022-05-26T04:13:49.557Z] 04:13:49     INFO - GECKO(9631) | 1653538429556	Marionette	DEBUG	2 <- [1,8,null,{"value":null}]
[task 2022-05-26T04:13:49.628Z] 04:13:49     INFO - runtests.py | Waiting for browser...
[task 2022-05-26T04:13:49.679Z] 04:13:49     INFO - GECKO(9631) | 1653538429678	Marionette	DEBUG	Closed connection 2
[task 2022-05-26T04:13:50.264Z] 04:13:50     INFO - *** Start BrowserChrome Test Results ***
[task 2022-05-26T04:13:50.421Z] 04:13:50     INFO - checking window state
[task 2022-05-26T04:13:50.531Z] 04:13:50     INFO - TEST-START | toolkit/components/remotebrowserutils/tests/browser/browser_RemoteWebNavigation.js
```

---

## Comment 1 by continuation@gmail.com
*2022-05-26T14:06:41Z*

Some kind of shutdown race between IOActivityMonitor::Shutdown() and mozilla::net::IOActivityMonitor::IsActive(). Doesn't look very exploitable.

---

## Comment 2 by nika@thelayzells.com
*2022-05-26T15:42:28Z*

Looks like the race is probably `IOActivityMonitor`'s fault. The `gInstance` static is completely unsynchronized and accessed in suspicious ways from potentially multiple threads, and is shut down during a fairly early stage of xpcom shutdown before we've shut down other xpcom threads.

The `gInstance` static probably needs to be guarded by a static mutex, and `IOActivityMonitor::IsActive()` method probably needs to be removed so that code like [this](https://searchfox.org/mozilla-central/rev/301e9545863b14ff85aa110fabd4274da4593f9d/netwerk/base/IOActivityMonitor.cpp#350-353) which loads the value and then checks `IsActive` instead just checks the loaded `mon` value (which was hopefully loaded with a mutex held).

---

## Comment 3 by kershaw@mozilla.com
*2022-09-20T12:26:51Z*

Created attachment 9295416
Bug 1771263 - Avoid racing on IOActivityMonitor::gInstance, r=#necko

---

## Comment 4 by continuation@gmail.com
*2022-09-21T17:31:01Z*

It looks like IOActivityMonitor.cpp hasn't changed much recently, so I'll assume this is an old issue.

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2022-09-21T22:00:30Z*

Avoid racing on IOActivityMonitor::gInstance, r=necko-reviewers,valentin
https://hg.mozilla.org/integration/autoland/rev/c5004298ec0288332b684cad732c4cc08c8fa909
https://hg.mozilla.org/mozilla-central/rev/c5004298ec02

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2022-09-22T12:01:08Z*

The patch landed in nightly and beta is affected.
:kershaw, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox106` to `wontfix`.

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---

## Comment 7 by kershaw@mozilla.com
*2022-09-22T12:06:20Z*

IOActivityMonitor is default disabled, so I think we don't need to uplift.

---

## Comment 8 by valentin.gosu@gmail.com
*2023-05-05T10:55:11Z*

*** Bug 1684451 has been marked as a duplicate of this bug. ***

---

## Comment 9 by orangefactor@bots.tld
*2023-08-07T06:07:46Z*

1 failures in 3276 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1771263&startday=2023-07-31&endday=2023-08-06&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2023-08-21T06:49:18Z*

2 failures in 3076 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1771263&startday=2023-08-14&endday=2023-08-20&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2023-09-11T06:55:45Z*

2 failures in 3267 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* comm-central: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1771263&startday=2023-09-04&endday=2023-09-10&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2023-09-18T06:50:07Z*

2 failures in 3337 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1771263&startday=2023-09-11&endday=2023-09-17&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2023-09-25T06:48:59Z*

2 failures in 3850 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1771263&startday=2023-09-18&endday=2023-09-24&tree=all

---
