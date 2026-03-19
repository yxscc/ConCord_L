# Comments for MOZILLA-1900394

## Comment 0 by twsmith@mozilla.com
*2024-06-03T15:47:59Z*

Found with m-c 20240602-d2b4393709e7 (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

I have not been able to reproduce the issue.

STR: 
- Launch browser and visit: http://canva.me/

```
WARNING: ThreadSanitizer: data race (pid=79696)
  Read of size 8 at 0x724400240c80 by thread T60:
    #0 DatabaseVersion /builds/worker/checkouts/gecko/dom/indexedDB/DatabaseFileManager.h:92:45 (libxul.so+0x7be1641) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #1 mozilla::dom::indexedDB::(anonymous namespace)::GetDatabasesOp::DoDirectoryWork() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:16527:39 (libxul.so+0x7be1641)
    #2 mozilla::dom::indexedDB::(anonymous namespace)::FactoryOp::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:14895:7 (libxul.so+0x7be0153) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #3 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x35835c6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #4 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3589904) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #5 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4046379) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #6 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3fc4388) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #7 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3fc4388)
    #8 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3fc4388)
    #9 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x357ef03) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #10 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4aef8) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)

  Previous write of size 8 at 0x724400240c80 by thread T8:
    #0 UpdateDatabaseVersion /builds/worker/checkouts/gecko/dom/indexedDB/DatabaseFileManager.h:95:22 (libxul.so+0x7beee24) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #1 mozilla::dom::indexedDB::(anonymous namespace)::OpenDatabaseOp::SendResults() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:15721:21 (libxul.so+0x7beee24)
    #2 mozilla::dom::indexedDB::(anonymous namespace)::FactoryOp::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:14919:7 (libxul.so+0x7be00ee) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #3 mozilla::dom::indexedDB::(anonymous namespace)::VersionChangeTransaction::SendCompleteNotification(nsresult) /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:10722:3 (libxul.so+0x7c4fb5e) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #4 mozilla::dom::indexedDB::(anonymous namespace)::TransactionBase::CommitOp::TransactionFinishedAfterUnblock() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:17244:17 (libxul.so+0x7bfa14d) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #5 non-virtual thunk to mozilla::dom::indexedDB::(anonymous namespace)::TransactionBase::CommitOp::TransactionFinishedAfterUnblock() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp (libxul.so+0x7bfa519) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #6 mozilla::dom::indexedDB::(anonymous namespace)::ConnectionPool::FinishCallbackWrapper::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:8555:13 (libxul.so+0x7c03536) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #7 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x35835c6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #8 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3589904) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #9 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x4046379) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #10 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3fc4388) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #11 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3fc4388)
    #12 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3fc4388)
    #13 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x357ef03) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #14 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4aef8) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)

  Location is heap block of size 272 at 0x724400240b80 allocated by thread T60:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xd1b0c) (BuildId: 8b31670fef7d0f613f6b0e47467d5336db0c9bbe)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x153d88) (BuildId: 8b31670fef7d0f613f6b0e47467d5336db0c9bbe)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x7be87eb) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #3 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/dom/SafeRefPtr.h:35:45 (libxul.so+0x7be87eb)
    #4 MakeSafeRefPtr<mozilla::dom::indexedDB::DatabaseFileManager, const mozilla::dom::quota::PersistenceType &, mozilla::dom::quota::OriginMetadata &, const nsTSubstring<char16_t> &, nsTString<char> &, nsTString<char16_t> &, bool &, mozilla::FlippedOnce<false> &> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/SafeRefPtr.h:378:21 (libxul.so+0x7be87eb)
    #5 mozilla::dom::indexedDB::(anonymous namespace)::OpenDatabaseOp::DoDatabaseWork() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:15114:19 (libxul.so+0x7be87eb)
    #6 mozilla::dom::indexedDB::(anonymous namespace)::FactoryOp::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:14907:7 (libxul.so+0x7bdfd6d) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #7 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x35835c6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #8 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3589904) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #9 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x404630e) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #10 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3fc4388) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #11 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3fc4388)
    #12 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3fc4388)
    #13 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x357ef03) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #14 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4aef8) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)

  Thread T60 'QuotaManager IO' (tid=79848, running) created by thread T8 at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xd346b) (BuildId: 8b31670fef7d0f613f6b0e47467d5336db0c9bbe)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4219e) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x374a4) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:620:20 (libxul.so+0x35806a7) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:614:22 (libxul.so+0x3588572) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x358fe7c) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #6 NS_NewNamedThread<16UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:87:10 (libxul.so+0x79abe83) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #7 operator()<const char (&)[16], nsGetterAddRefs<nsIThread> > /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2122:3 (libxul.so+0x79abe83)
    #8 ToResultInvokeInternal<nsCOMPtr<nsIThread>, nsresult, (lambda at /builds/worker/workspace/obj-build/dist/include/mozilla/ResultExtensions.h:140:14), (lambda at /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2122:3), const char (&)[16]> /builds/worker/workspace/obj-build/dist/include/mozilla/ResultExtensions.h:96:17 (libxul.so+0x79abe83)
    #9 ToResultInvokeSelector<nsCOMPtr<nsIThread>, nsresult, (lambda at /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2122:3), const char (&)[16]> /builds/worker/workspace/obj-build/dist/include/mozilla/ResultExtensions.h:139:10 (libxul.so+0x79abe83)
    #10 ToResultInvoke<nsCOMPtr<nsIThread>, nsresult, (lambda at /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2122:3), const char (&)[16]> /builds/worker/workspace/obj-build/dist/include/mozilla/ResultExtensions.h:173:10 (libxul.so+0x79abe83)
    #11 mozilla::dom::quota::QuotaManager::Init() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:2122:3 (libxul.so+0x79abe83)
    #12 mozilla::dom::quota::QuotaManager::GetOrCreate() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:1725:3 (libxul.so+0x79aada6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #13 mozilla::dom::quota::QuotaManager::EnsureCreated() /builds/worker/checkouts/gecko/dom/quota/ActorsParent.cpp:1739:3 (libxul.so+0x79acf30) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #14 Open /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:14558:3 (libxul.so+0x7bdf937) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #15 mozilla::dom::indexedDB::(anonymous namespace)::FactoryOp::Run() /builds/worker/checkouts/gecko/dom/indexedDB/ActorsParent.cpp:14891:7 (libxul.so+0x7bdf937)
    #16 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x35835c6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #17 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x3589904) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #18 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x404630e) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #19 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3fc4388) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #20 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3fc4388)
    #21 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3fc4388)
    #22 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:370:10 (libxul.so+0x357ef03) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #23 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4aef8) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)

  Thread T8 'IPDL Background' (tid=79729, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xd346b) (BuildId: 8b31670fef7d0f613f6b0e47467d5336db0c9bbe)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4219e) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x374a4) (BuildId: d84f3efa1aa56ad83283a6dcd04ef4076071f9c1)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:620:20 (libxul.so+0x35806a7) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:614:22 (libxul.so+0x3588572) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:176:57 (libxul.so+0x358fe7c) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #6 NS_NewNamedThread<16UL> /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:76:10 (libxul.so+0x4007fdc) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #7 CreateBackgroundThread /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:884:7 (libxul.so+0x4007fdc)
    #8 (anonymous namespace)::ParentImpl::AllocStarter(mozilla::dom::ContentParent*, mozilla::ipc::Endpoint<mozilla::ipc::PBackgroundStarterParent>&&, bool) /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:816:30 (libxul.so+0x4007fdc)
    #9 Startup /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:1159:5 (libxul.so+0x40083c6) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #10 mozilla::ipc::BackgroundChild::Startup() /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:682:35 (libxul.so+0x40083c6)
    #11 mozilla::dom::ContentParent::StartUp() /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:675:3 (libxul.so+0x7db01c5) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #12 nsLayoutStatics::Initialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutStatics.cpp:143:3 (libxul.so+0x8972b86) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #13 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:101:7 (libxul.so+0x8972a04) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #14 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:387:5 (libxul.so+0x354d2cf) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #15 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:448:51 (libxul.so+0x35bbd0a) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #16 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1991:8 (libxul.so+0x9435de3) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #17 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5981:22 (libxul.so+0x9441f1b) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #18 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6042:21 (libxul.so+0x94425e1) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #19 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x9451282) (BuildId: d07501e415145472103a27529c6547ade23890d9)
    #20 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:230:22 (firefox-bin+0x151e08) (BuildId: 8b31670fef7d0f613f6b0e47467d5336db0c9bbe)
    #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:448:16 (firefox-bin+0x151e08)

SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/indexedDB/DatabaseFileManager.h:92:45 in DatabaseVersion
```

---

## Comment 1 by twsmith@mozilla.com
*2024-06-03T15:48:22Z*

This might just be a duplicate of bug 1888538.

---

## Comment 2 by jstutte@mozilla.com
*2024-06-05T07:27:12Z*

Can you take a short look if this is related to the underlying reason of bug 1892875 ?

---

## Comment 3 by jvarga@igalia.com
*2024-06-05T08:55:12Z*

This seems to be other race.

---

## Comment 4 by jvarga@igalia.com
*2024-08-20T14:10:56Z*

One thing we can try to do here is to use the `Atomic` wrapper for the version.

---

## Comment 5 by hsingh@mozilla.com
*2024-08-22T13:53:53Z*

Created attachment 9420352
Bug 1900394: Moving DatabaseFileManager::mDatabaseVersion to be a Atomic.r=#dom-storage-reviewers

---

## Comment 6 by jvarga@igalia.com
*2024-08-22T15:00:37Z*

Tyson, would you be able to re-check that this is still an issue ?
bug 1892875 might have fixed it as Jens pointed out in comment 2
bug 1888538 which might be a dupe, currently says there are 0 intermittent failures in the past week (actually 0 failures in last 30 days).

---

## Comment 7 by jvarga@igalia.com
*2024-08-22T15:13:30Z*

(In reply to Jan Varga [:janv] from comment #6)
> Tyson, would you be able to re-check that this is still an issue ?

I'm actually looking at this more closely, let me investigate it more.

---

## Comment 8 by jvarga@igalia.com
*2024-10-09T18:11:28Z*

(In reply to Jan Varga [:janv] from comment #7)
> (In reply to Jan Varga [:janv] from comment #6)
> > Tyson, would you be able to re-check that this is still an issue ?
> 
> I'm actually looking at this more closely, let me investigate it more.

The data race will be fixed by bug 1914599.

---

## Comment 9 by dveditz@mozilla.com
*2024-10-14T03:50:30Z*

Should be fixed now if comment 8 is correct. Needs validation if possible, but maybe it isn't (see comment 0)

---

## Comment 10 by dveditz@mozilla.com
*2024-10-22T19:35:05Z*

Jan: the ESR-115 status is unset, and it would be nice to be explicit about whether the 115 branch is "unaffected" or "wontfix". Could you add that?

---

## Comment 11 by jvarga@igalia.com
*2024-10-22T19:39:47Z*

The relevant feature was added in FF 126, so ESR 115 is unaffected.
https://developer.mozilla.org/en-US/docs/Web/API/IDBFactory/databases

---
