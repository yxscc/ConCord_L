# Comments for MOZILLA-1819496

## Comment 0 by twsmith@mozilla.com
*2023-03-01T01:30:33Z*

Found while fuzzing m-c 20230123-1af6fa02884e (--enable-thread-sanitizer --enable-fuzzing)

Unfortunately a reliable test case is not available. However the fuzzers are able to discover it reliably and have reported it daily since it was initially reported.

```
WARNING: ThreadSanitizer: data race (pid=73038)
  Read of size 8 at 0x7b4c00181598 by main thread:
    #0 operator bool /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:310:45 (libxul.so+0x7930899) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #1 operator() /builds/worker/checkouts/gecko/dom/fetch/FetchParent.cpp:214:9 (libxul.so+0x7930899)
    #2 mozilla::detail::RunnableFunction<mozilla::dom::FetchParent::RecvAbortFetchOp()::$_8>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x7930899)
    #3 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:541:16 (libxul.so+0x42e36df) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #4 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:855:26 (libxul.so+0x42dc760) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #5 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:686:15 (libxul.so+0x42dacd6) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #6 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:464:36 (libxul.so+0x42db0b0) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #7 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:188:37 (libxul.so+0x42e62e7) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #8 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_2>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:546:5 (libxul.so+0x42e62e7)
    #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1225:16 (libxul.so+0x42fd575) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x4304126) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #11 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x5021e2b) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4f3b737) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4f3b737)
    #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4f3b737)
    #15 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x9457146) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #16 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0xbe2ad13) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #17 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5650:22 (libxul.so+0xbf8cb96) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #18 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5843:8 (libxul.so+0xbf8d70b) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #19 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xbf8ddba) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #20 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbf9acc2) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #21 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x143001) (BuildId: b8f30972600b7ecb15b491efcd79c0c5edbd2121)
    #22 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x143001)

  Previous write of size 8 at 0x7b4c00181598 by thread T6:
    #0 mozilla::MozPromise<mozilla::dom::ResponseEndArgs, mozilla::CopyableErrorResult, true>::ThenValue<mozilla::dom::FetchParent::RecvFetchOp(mozilla::dom::FetchOpArgs&&)::$_6::operator()()::'lambda'(mozilla::dom::ResponseEndArgs&&), mozilla::dom::FetchParent::RecvFetchOp(mozilla::dom::FetchOpArgs&&)::$_6::operator()()::'lambda'(mozilla::CopyableErrorResult&&)>::DoResolveOrRejectInternal(mozilla::MozPromise<mozilla::dom::ResponseEndArgs, mozilla::CopyableErrorResult, true>::ResolveOrRejectValue&) /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h (libxul.so+0x792f3a3) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #1 mozilla::MozPromise<mozilla::dom::ResponseEndArgs, mozilla::CopyableErrorResult, true>::ThenValueBase::DoResolveOrReject(mozilla::MozPromise<mozilla::dom::ResponseEndArgs, mozilla::CopyableErrorResult, true>::ResolveOrRejectValue&) /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:610:7 (libxul.so+0x7930784) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #2 mozilla::MozPromise<mozilla::dom::ResponseEndArgs, mozilla::CopyableErrorResult, true>::ThenValueBase::ResolveOrRejectRunnable::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:489:21 (libxul.so+0x793024c) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #3 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1219:16 (libxul.so+0x42fd878) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #4 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x4304126) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #5 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x5022a4e) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #6 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4f3b737) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #7 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4f3b737)
    #8 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4f3b737)
    #9 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:384:10 (libxul.so+0x42f8a22) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #10 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)

  Location is heap block of size 392 at 0x7b4c00181540 allocated by thread T6:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:667:5 (firefox-bin+0xc09d1) (BuildId: b8f30972600b7ecb15b491efcd79c0c5edbd2121)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x144f4b) (BuildId: b8f30972600b7ecb15b491efcd79c0c5edbd2121)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x4fd7c84) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #3 MakeAndAddRef<mozilla::dom::FetchParent> /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:590:15 (libxul.so+0x4fd7c84)
    #4 mozilla::ipc::BackgroundParentImpl::AllocPFetchParent() /builds/worker/checkouts/gecko/ipc/glue/BackgroundParentImpl.cpp:1490:10 (libxul.so+0x4fd7c84)
    #5 mozilla::ipc::PBackgroundParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PBackgroundParent.cpp:7083:50 (libxul.so+0x50a03ce) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #6 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x501d61c) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #7 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x501ba37) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #8 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x501c0eb) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #9 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x501cc8e) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #10 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1219:16 (libxul.so+0x42fd878) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #11 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:477:10 (libxul.so+0x4304126) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #12 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x5022ab8) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #13 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:381:10 (libxul.so+0x4f3b737) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #14 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:374:3 (libxul.so+0x4f3b737)
    #15 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:356:3 (libxul.so+0x4f3b737)
    #16 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:384:10 (libxul.so+0x42f8a22) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #17 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x523e3) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)

  Thread T6 'IPDL Background' (tid=73049, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox-bin+0xc213d) (BuildId: b8f30972600b7ecb15b491efcd79c0c5edbd2121)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4948f) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3e2a5) (BuildId: 9ab6315a31bea90084a977f2bfe8f71ab13a9a4c)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:619:18 (libxul.so+0x42fa607) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:548:12 (libxul.so+0x430304f) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:173:57 (libxul.so+0x430bf65) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #6 NS_NewNamedThread<16UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:74:10 (libxul.so+0x4fdccee) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #7 CreateBackgroundThread /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:889:7 (libxul.so+0x4fdccee)
    #8 (anonymous namespace)::ParentImpl::AllocStarter(mozilla::dom::ContentParent*, mozilla::ipc::Endpoint<mozilla::ipc::PBackgroundStarterParent>&&, bool) /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:821:30 (libxul.so+0x4fdccee)
    #9 Startup /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:1166:5 (libxul.so+0x4fdd0ac) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #10 mozilla::ipc::BackgroundChild::Startup() /builds/worker/checkouts/gecko/ipc/glue/BackgroundImpl.cpp:694:35 (libxul.so+0x4fdd0ac)
    #11 mozilla::dom::ContentParent::StartUp() /builds/worker/checkouts/gecko/dom/ipc/ContentParent.cpp:680:3 (libxul.so+0x8bc63ef) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #12 nsLayoutStatics::Initialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutStatics.cpp:150:3 (libxul.so+0x9d9d106) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #13 nsLayoutModuleInitialize() /builds/worker/checkouts/gecko/layout/build/nsLayoutModule.cpp:104:7 (libxul.so+0x9d9cf84) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #14 nsComponentManagerImpl::Init() /builds/worker/checkouts/gecko/xpcom/components/nsComponentManager.cpp:371:5 (libxul.so+0x42c4029) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #15 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:421:51 (libxul.so+0x433feec) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #16 ScopedXPCOMStartup::Initialize(bool) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:1944:8 (libxul.so+0xbf819f3) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #17 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5839:22 (libxul.so+0xbf8d6f5) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #18 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5899:21 (libxul.so+0xbf8ddba) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #19 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0xbf9acc2) (BuildId: f1d3d93734c64aeb11be9fb92a29c1b5425e82f8)
    #20 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:226:22 (firefox-bin+0x143001) (BuildId: b8f30972600b7ecb15b491efcd79c0c5edbd2121)
    #21 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:423:16 (firefox-bin+0x143001)
```

---

## Comment 1 by dveditz@mozilla.com
*2023-03-01T22:24:56Z*

Still reported by the fuzzers as of earlier this afternoon.

Jason: this crash has been reliably found since Jan 23. Did you make any Domino around that time or is it safe-ish to assume can we look into check-ins just prior to that for possible regressors?

---

## Comment 2 by valentin.gosu@gmail.com
*2023-03-02T09:21:40Z*

Bug 1351231 landed on Jan 20.
Thank you for taking this, Eden.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2023-03-02T09:32:22Z*

Set release status flags based on info from the regressing bug 1351231

---

## Comment 4 by dmeehan@mozilla.com
*2023-03-03T13:10:21Z*

Hi :valentin, next week is RC week for 111.
This bug is marked as an S2 - do you think there will be a fix for this soon?
Wondering do we expect to have something safe to uplift for 111 RC, or will this only be ready to ride the train with 112.

---

## Comment 5 by valentin.gosu@gmail.com
*2023-03-05T16:09:20Z*

(In reply to Donal Meehan [:dmeehan] from comment #4)
> Hi :valentin, next week is RC week for 111.
> This bug is marked as an S2 - do you think there will be a fix for this soon?
> Wondering do we expect to have something safe to uplift for 111 RC, or will this only be ready to ride the train with 112.

This is a question for Eden, but I don't think so. Unless any of the other fixed regressions of bug 1351231 fixed this too?

---

## Comment 6 by echuang@mozilla.com
*2023-03-07T11:01:27Z*

Created attachment 9321582
Bug 1819496 - Making FetchParent::mResponsePromises be only accessed on the main thread. r=#dom-worker-reviewers

---

## Comment 7 by echuang@mozilla.com
*2023-03-07T11:09:17Z*

Let's try to fix this in 112 and uplift it to 111.

---

## Comment 8 by aryx.bugmail@gmx-topmail.de
*2023-03-08T09:55:35Z*

Making FetchParent::mResponsePromises be only accessed on the main thread. r=asuth
https://hg.mozilla.org/integration/autoland/rev/69c79bbb96aed729c2f8fb6d8b36c8b9b7b1e228
https://hg.mozilla.org/mozilla-central/rev/69c79bbb96ae

---

## Comment 9 by release-mgmt-account-bot@mozilla.tld
*2023-03-08T12:01:46Z*

The patch landed in nightly and beta is affected.
:edenchuang, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox111` to `wontfix`.

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---

## Comment 10 by echuang@mozilla.com
*2023-03-08T12:06:26Z*

Comment on attachment 9321582
Bug 1819496 - Making FetchParent::mResponsePromises be only accessed on the main thread. r=#dom-worker-reviewers

### Beta/Release Uplift Approval Request
* **User impact if declined**: Users may meet UAF crash when the website uses workers/serviceworkers/sharedworkers.
* **Is this code covered by automated tests?**: No
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The patch change member variable accessing is only on the main thread, so there would not be any race there.
* **String changes made/needed**: No
* **Is Android affected?**: Unknown

---

## Comment 11 by dmeehan@mozilla.com
*2023-03-08T13:42:07Z*

Comment on attachment 9321582
Bug 1819496 - Making FetchParent::mResponsePromises be only accessed on the main thread. r=#dom-worker-reviewers

111 is now in RC, changing the beta uplift request to a release uplift request. This will be included for consideration for a later 111 release build.
If it is not intended to request for release, please cancel the request.

---

## Comment 12 by dmeehan@mozilla.com
*2023-03-09T23:20:31Z*

Comment on attachment 9321582
Bug 1819496 - Making FetchParent::mResponsePromises be only accessed on the main thread. r=#dom-worker-reviewers

Approved for 111.0 RC2

---

## Comment 13 by dmeehan@mozilla.com
*2023-03-09T23:24:08Z*

https://hg.mozilla.org/releases/mozilla-release/rev/f7469488452b

---
