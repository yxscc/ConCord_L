# Comments for MOZILLA-1727225

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2021-08-24T02:28:45Z*

**Filed by:** ncsoregi [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=349337795&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/asQSz64HRL6PSt6-8PJuiw/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2021-08-24T01:30:38.612Z] 01:30:38     INFO - TEST-START | browser/components/preferences/tests/siteData/browser_siteData.js
[task 2021-08-24T01:30:38.635Z] 01:30:38     INFO - TEST-SKIP | browser/components/preferences/tests/siteData/browser_siteData.js | bound  
[task 2021-08-24T01:30:38.635Z] 01:30:38  WARNING - Skipping test bound 
[task 2021-08-24T01:31:00.845Z] 01:31:00     INFO - GECKO(1976) | ==================
[task 2021-08-24T01:31:00.855Z] 01:31:00     INFO - GECKO(1976) | WARNING: ThreadSanitizer: data race (pid=1976)
[task 2021-08-24T01:31:00.855Z] 01:31:00     INFO - GECKO(1976) |   Read of size 1 at 0x7b60006779a9 by thread T37:
[task 2021-08-24T01:31:00.855Z] 01:31:00     INFO - GECKO(1976) |     #0 nsWindow::IsWaitingForCompositorResume() /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:5980:11 (libxul.so+0x4cd9219)
[task 2021-08-24T01:31:00.855Z] 01:31:00     INFO - GECKO(1976) |     #1 mozilla::widget::GtkCompositorWidget::RemoteLayoutSizeUpdated(mozilla::gfx::RectTyped<mozilla::LayoutDevicePixel, float> const&) /builds/worker/checkouts/gecko/widget/gtk/GtkCompositorWidget.cpp:93:29 (libxul.so+0x4cf3b71)
[task 2021-08-24T01:31:00.856Z] 01:31:00     INFO - GECKO(1976) |     #2 mozilla::layers::WebRenderBridgeParent::SetDisplayList(mozilla::gfx::RectTyped<mozilla::LayoutDevicePixel, float> const&, mozilla::ipc::ByteBuf&&, mozilla::ipc::ByteBuf&&, mozilla::wr::BuiltDisplayListDescriptor const&, nsTArray<mozilla::layers::OpUpdateResource> const&, nsTArray<mozilla::layers::RefCountedShmem> const&, nsTArray<mozilla::ipc::Shmem> const&, mozilla::TimeStamp const&, mozilla::wr::TransactionBuilder&, mozilla::wr::Epoch, bool) /builds/worker/checkouts/gecko/gfx/layers/wr/WebRenderBridgeParent.cpp:1121:25 (libxul.so+0x2032165)
[task 2021-08-24T01:31:00.856Z] 01:31:00     INFO - GECKO(1976) |     #3 mozilla::layers::WebRenderBridgeParent::ProcessDisplayListData(mozilla::layers::DisplayListData&, mozilla::wr::Epoch, mozilla::TimeStamp const&, bool, bool) /builds/worker/checkouts/gecko/gfx/layers/wr/WebRenderBridgeParent.cpp:1179:8 (libxul.so+0x2032775)
[task 2021-08-24T01:31:00.856Z] 01:31:00     INFO - GECKO(1976) |     #4 mozilla::layers::WebRenderBridgeParent::RecvSetDisplayList(mozilla::layers::DisplayListData&&, nsTArray<mozilla::layers::OpDestroy>&&, unsigned long const&, mozilla::layers::BaseTransactionId<mozilla::layers::TransactionIdType> const&, bool const&, mozilla::layers::BaseTransactionId<mozilla::VsyncIdType> const&, mozilla::TimeStamp const&, mozilla::TimeStamp const&, mozilla::TimeStamp const&, nsTString<char> const&, mozilla::TimeStamp const&, nsTArray<mozilla::layers::CompositionPayload>&&) /builds/worker/checkouts/gecko/gfx/layers/wr/WebRenderBridgeParent.cpp:1229:8 (libxul.so+0x2033617)
[task 2021-08-24T01:31:00.860Z] 01:31:00     INFO - GECKO(1976) |     #5 mozilla::layers::PWebRenderBridgeParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PWebRenderBridgeParent.cpp:403:28 (libxul.so+0x19df461)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #6 mozilla::layers::PCompositorManagerParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PCompositorManagerParent.cpp:200:32 (libxul.so+0x169f892)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #7 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2051:25 (libxul.so+0x15a67f1)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #8 mozilla::ipc::MessageChannel::DispatchMessage(IPC::Message&&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1978:9 (libxul.so+0x15a4d65)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #9 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1826:3 (libxul.so+0x15a595a)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #10 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1857:13 (libxul.so+0x15a5f61)
[task 2021-08-24T01:31:00.861Z] 01:31:00     INFO - GECKO(1976) |     #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1142:16 (libxul.so+0xc9364a)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:466:10 (libxul.so+0xc9a3a2)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #13 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x15ab28e)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #14 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x15248cc)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #15 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x15248cc)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #16 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x15248cc)
[task 2021-08-24T01:31:00.862Z] 01:31:00     INFO - GECKO(1976) |     #17 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:390:10 (libxul.so+0xc8fd98)
[task 2021-08-24T01:31:00.863Z] 01:31:00     INFO - GECKO(1976) |     #18 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44cd6)
[..]
[task 2021-08-24T01:31:00.999Z] 01:31:00     INFO - GECKO(1976) |   Thread T37 'Compositor' (tid=2028, running) created by main thread at:
[task 2021-08-24T01:31:00.999Z] 01:31:00     INFO - GECKO(1976) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:965:3 (firefox+0x577eb)
[task 2021-08-24T01:31:01.000Z] 01:31:01     INFO - GECKO(1976) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3be33)
[task 2021-08-24T01:31:01.000Z] 01:31:01     INFO - GECKO(1976) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30915)
[task 2021-08-24T01:31:01.000Z] 01:31:01     INFO - GECKO(1976) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:602:18 (libxul.so+0xc91102)
[task 2021-08-24T01:31:01.001Z] 01:31:01     INFO - GECKO(1976) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:574:12 (libxul.so+0xc9926a)
[task 2021-08-24T01:31:01.002Z] 01:31:01     INFO - GECKO(1976) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:162:57 (libxul.so+0xca10e4)
[task 2021-08-24T01:31:01.002Z] 01:31:01     INFO - GECKO(1976) |     #6 NS_NewNamedThread<11> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:74:10 (libxul.so+0x219e28e)
[task 2021-08-24T01:31:01.003Z] 01:31:01     INFO - GECKO(1976) |     #7 mozilla::layers::CompositorThreadHolder::CreateCompositorThread() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:62:17 (libxul.so+0x219e28e)
[task 2021-08-24T01:31:01.003Z] 01:31:01     INFO - GECKO(1976) |     #8 CompositorThreadHolder /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:39:25 (libxul.so+0x219e4da)
[task 2021-08-24T01:31:01.004Z] 01:31:01     INFO - GECKO(1976) |     #9 mozilla::layers::CompositorThreadHolder::Start() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:103:33 (libxul.so+0x219e4da)
[task 2021-08-24T01:31:01.004Z] 01:31:01     INFO - GECKO(1976) |     #10 InitLayersIPC /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1316:5 (libxul.so+0x21e8732)
[task 2021-08-24T01:31:01.005Z] 01:31:01     INFO - GECKO(1976) |     #11 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:962:3 (libxul.so+0x21e8732)
[task 2021-08-24T01:31:01.005Z] 01:31:01     INFO - GECKO(1976) |     #12 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:477:5 (libxul.so+0x21e7710)
[task 2021-08-24T01:31:01.006Z] 01:31:01     INFO - GECKO(1976) |     #13 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1824:25 (libxul.so+0x4c557e7)
[task 2021-08-24T01:31:01.006Z] 01:31:01     INFO - GECKO(1976) |     #14 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0xcbfa25)
[task 2021-08-24T01:31:01.007Z] 01:31:01     INFO - GECKO(1976) |     #15 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1468:12 (libxul.so+0x1bb7a0f)
[task 2021-08-24T01:31:01.007Z] 01:31:01     INFO - GECKO(1976) |     #16 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:961:10 (libxul.so+0x1bb7a0f)
[task 2021-08-24T01:31:01.008Z] 01:31:01     INFO - GECKO(1976) |     #17 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:401:13 (libxul.so+0x6befea4)
[task 2021-08-24T01:31:01.008Z] 01:31:01     INFO - GECKO(1976) |     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:488:12 (libxul.so+0x6befea4)
[task 2021-08-24T01:31:01.011Z] 01:31:01     INFO - GECKO(1976) |     #19 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:548:10 (libxul.so+0x6bf1193)
[task 2021-08-24T01:31:01.011Z] 01:31:01     INFO - GECKO(1976) |     #20 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:565:8 (libxul.so+0x6bf1193)
[task 2021-08-24T01:31:01.011Z] 01:31:01     INFO - GECKO(1976) |     #21 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:690:10 (libxul.so+0x6bf21f5)
[task 2021-08-24T01:31:01.011Z] 01:31:01     INFO - GECKO(1976) |     #22 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2030:12 (libxul.so+0x6eaafd3)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #23 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2058:12 (libxul.so+0x6eaafd3)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #24 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2204:14 (libxul.so+0x6eaafd3)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #25 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2235:10 (libxul.so+0x6eaafd3)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #26 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:115:10 (libxul.so+0x6be44d9)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #27 GetObjectElementOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:418:10 (libxul.so+0x6be44d9)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #28 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:502:10 (libxul.so+0x6be44d9)
[task 2021-08-24T01:31:01.012Z] 01:31:01     INFO - GECKO(1976) |     #29 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3052:12 (libxul.so+0x6be44d9)
[task 2021-08-24T01:31:01.013Z] 01:31:01     INFO - GECKO(1976) |     #30 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:370:13 (libxul.so+0x6bd9426)
[task 2021-08-24T01:31:01.013Z] 01:31:01     INFO - GECKO(1976) |     #31 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:520:13 (libxul.so+0x6bf0701)
[task 2021-08-24T01:31:01.013Z] 01:31:01     INFO - GECKO(1976) |     #32 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:548:10 (libxul.so+0x6bf1193)
[task 2021-08-24T01:31:01.014Z] 01:31:01     INFO - GECKO(1976) |     #33 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:565:8 (libxul.so+0x6bf1193)
[task 2021-08-24T01:31:01.014Z] 01:31:01     INFO - GECKO(1976) |     #34 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x6d2d1a9)
[task 2021-08-24T01:31:01.015Z] 01:31:01     INFO - GECKO(1976) |     #35 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:973:17 (libxul.so+0x1bae1b9)
[task 2021-08-24T01:31:01.015Z] 01:31:01     INFO - GECKO(1976) |     #36 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0xcc0a01)
[task 2021-08-24T01:31:01.015Z] 01:31:01     INFO - GECKO(1976) |     #37 SharedStub <null> (libxul.so+0xcbfd62)
[task 2021-08-24T01:31:01.016Z] 01:31:01     INFO - GECKO(1976) |     #38 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:976:11 (libxul.so+0x6ac1aee)
[task 2021-08-24T01:31:01.016Z] 01:31:01     INFO - GECKO(1976) |     #39 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5027:18 (libxul.so+0x6ab04bf)
[task 2021-08-24T01:31:01.017Z] 01:31:01     INFO - GECKO(1976) |     #40 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5475:8 (libxul.so+0x6ab1827)
[task 2021-08-24T01:31:01.017Z] 01:31:01     INFO - GECKO(1976) |     #41 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5534:21 (libxul.so+0x6ab1dc4)
[task 2021-08-24T01:31:01.018Z] 01:31:01     INFO - GECKO(1976) |     #42 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6abc402)
[task 2021-08-24T01:31:01.018Z] 01:31:01     INFO - GECKO(1976) |     #43 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xca340)
[task 2021-08-24T01:31:01.018Z] 01:31:01     INFO - GECKO(1976) |     #44 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:378:16 (firefox+0xca340)
[task 2021-08-24T01:31:01.019Z] 01:31:01     INFO - GECKO(1976) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:5980:11 in nsWindow::IsWaitingForCompositorResume()
[task 2021-08-24T01:31:01.019Z] 01:31:01     INFO - GECKO(1976) | ==================
```

---

## Comment 1 by stransky@redhat.com
*2021-08-24T08:06:07Z*

Yes, this is expected. It's very unlikely that nsWindow::IsWaitingForCompositorResume() will return true (the underlying variable it used by Wayland scale change code). When there race condition happens it results to small performance penalty only - we post resume runnable event to main thread and it will be canceled there.

I'm going to fix that when IsWaitingForCompositorResume() is used by more code - resize events for instance.

---

## Comment 2 by dveditz@mozilla.com
*2021-09-29T22:08:00Z*

*** Bug 1730031 has been marked as a duplicate of this bug. ***

---

## Comment 3 by orangefactor@bots.tld
*2021-10-04T06:41:05Z*

1 failures in 3376 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-09-27&endday=2021-10-03&tree=all

---

## Comment 4 by dveditz@mozilla.com
*2021-10-06T21:31:44Z*

*** Bug 1733613 has been marked as a duplicate of this bug. ***

---

## Comment 5 by orangefactor@bots.tld
*2021-10-11T06:17:47Z*

4 failures in 3626 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 3
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-10-04&endday=2021-10-10&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2021-10-18T06:13:41Z*

3 failures in 3315 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-10-11&endday=2021-10-17&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2021-10-25T06:07:16Z*

1 failures in 3186 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-10-18&endday=2021-10-24&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2021-11-01T06:27:16Z*

2 failures in 2845 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-10-25&endday=2021-10-31&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2021-11-08T06:37:14Z*

1 failures in 3030 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-11-01&endday=2021-11-07&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2021-11-15T06:38:40Z*

1 failures in 2723 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-11-08&endday=2021-11-14&tree=all

---

## Comment 11 by dveditz@mozilla.com
*2021-11-18T22:54:38Z*

*** Bug 1739510 has been marked as a duplicate of this bug. ***

---

## Comment 12 by stransky@redhat.com
*2021-11-19T10:49:49Z*

Created attachment 9251530
Bug 1727225 [Linux] Make mCompositorState atomic, r?emilio

---

## Comment 13 by stransky@redhat.com
*2021-11-19T10:51:10Z*

try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=d46481db9561be045fd25de1e4c67c8fdc746c8a

---

## Comment 14 by orangefactor@bots.tld
*2021-11-22T06:19:23Z*

2 failures in 3259 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-11-15&endday=2021-11-21&tree=all

---

## Comment 15 by pulsebot@bmo.tld
*2021-11-22T10:15:12Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/95137e1417fc
[Linux] Make mCompositorState atomic, r=emilio

---

## Comment 16 by imoraru@mozilla.com
*2021-11-22T15:45:04Z*

https://hg.mozilla.org/mozilla-central/rev/95137e1417fc

---

## Comment 17 by orangefactor@bots.tld
*2021-11-29T06:04:11Z*

1 failures in 2819 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2021-11-22&endday=2021-11-28&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2022-01-24T06:45:47Z*

1 failures in 3444 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-asan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1727225&startday=2022-01-17&endday=2022-01-23&tree=all

---
