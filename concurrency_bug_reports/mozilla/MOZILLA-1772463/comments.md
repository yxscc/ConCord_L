# Comments for MOZILLA-1772463

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-06-03T03:29:49Z*

**Filed by:** nfay [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=380109210&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/IVLvtJjWQQmItrLXUcrTeA/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-06-03T02:46:06.061Z] 02:46:06     INFO - TEST-START | browser/base/content/test/permissions/browser_canvas_fingerprinting_resistance.js
[task 2022-06-03T02:46:22.925Z] 02:46:22     INFO - GECKO(1656) | ==================
[task 2022-06-03T02:46:22.925Z] 02:46:22     INFO - GECKO(1656) | WARNING: ThreadSanitizer: data race (pid=1656)
[task 2022-06-03T02:46:22.925Z] 02:46:22     INFO - GECKO(1656) |   Write of size 4 at 0x7b1c0005bca8 by thread T27:
[task 2022-06-03T02:46:22.932Z] 02:46:22     INFO - GECKO(1656) |     #0 mozilla::VsyncDispatcher::NotifyVsync(mozilla::VsyncEvent const&) /builds/worker/checkouts/gecko/widget/VsyncDispatcher.cpp:129:7 (libxul.so+0x5a7452e) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #1 mozilla::gfx::VsyncSource::NotifyVsync(mozilla::TimeStamp const&, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/gfx/thebes/VsyncSource.cpp:42:17 (libxul.so+0x26ca474) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #2 mozilla::gfx::SoftwareVsyncSource::NotifyVsync(mozilla::TimeStamp const&, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/gfx/thebes/SoftwareVsyncSource.cpp:97:16 (libxul.so+0x26ca23a) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #3 mozilla::gfx::SoftwareVsyncSource::EnableVsync() /builds/worker/checkouts/gecko/gfx/thebes/SoftwareVsyncSource.cpp:49:3 (libxul.so+0x26c9f95) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #4 applyImpl<mozilla::gfx::SoftwareVsyncSource, void (mozilla::gfx::SoftwareVsyncSource::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1147:12 (libxul.so+0x2718616) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #5 apply<mozilla::gfx::SoftwareVsyncSource, void (mozilla::gfx::SoftwareVsyncSource::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1153:12 (libxul.so+0x2718616)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #6 mozilla::detail::RunnableMethodImpl<mozilla::gfx::SoftwareVsyncSource*, void (mozilla::gfx::SoftwareVsyncSource::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1200:13 (libxul.so+0x2718616)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #7 RunTask /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:503:11 (libxul.so+0x1d4fe87) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #8 MessageLoop::DeferOrRunPendingTask(MessageLoop::PendingTask&&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:512:5 (libxul.so+0x1d4fe87)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #9 MessageLoop::DoWork() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:587:13 (libxul.so+0x1d50a14) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #10 base::MessagePumpDefault::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_pump_default.cc:36:31 (libxul.so+0x1d5156d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #11 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d4f25c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.935Z] 02:46:22     INFO - GECKO(1656) |     #12 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:22.936Z] 02:46:22     INFO - GECKO(1656) |     #13 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:22.936Z] 02:46:22     INFO - GECKO(1656) |     #14 base::Thread::ThreadMain() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:187:16 (libxul.so+0x1d71c50) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.936Z] 02:46:22     INFO - GECKO(1656) |     #15 ThreadFunc(void*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:40:13 (libxul.so+0x1d5c0de) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.936Z] 02:46:22     INFO - GECKO(1656) |   Previous write of size 4 at 0x7b1c0005bca8 by thread T98:
[task 2022-06-03T02:46:22.936Z] 02:46:22     INFO - GECKO(1656) |     #0 mozilla::VsyncDispatcher::NotifyVsync(mozilla::VsyncEvent const&) /builds/worker/checkouts/gecko/widget/VsyncDispatcher.cpp:129:7 (libxul.so+0x5a7452e) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.939Z] 02:46:22     INFO - GECKO(1656) |     #1 mozilla::gfx::VsyncSource::NotifyVsync(mozilla::TimeStamp const&, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/gfx/thebes/VsyncSource.cpp:42:17 (libxul.so+0x26ca474) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.940Z] 02:46:22     INFO - GECKO(1656) |     #2 mozilla::gfx::SoftwareVsyncSource::NotifyVsync(mozilla::TimeStamp const&, mozilla::TimeStamp const&) /builds/worker/checkouts/gecko/gfx/thebes/SoftwareVsyncSource.cpp:97:16 (libxul.so+0x26ca23a) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.944Z] 02:46:22     INFO - GECKO(1656) |     #3 applyImpl<mozilla::gfx::SoftwareVsyncSource, void (mozilla::gfx::SoftwareVsyncSource::*)(const mozilla::TimeStamp &, const mozilla::TimeStamp &), StoreCopyPassByConstLRef<mozilla::TimeStamp>, StoreCopyPassByConstLRef<mozilla::TimeStamp>, 0UL, 1UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1147:12 (libxul.so+0x27189a7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.945Z] 02:46:22     INFO - GECKO(1656) |     #4 apply<mozilla::gfx::SoftwareVsyncSource, void (mozilla::gfx::SoftwareVsyncSource::*)(const mozilla::TimeStamp &, const mozilla::TimeStamp &)> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1153:12 (libxul.so+0x27189a7)
[task 2022-06-03T02:46:22.947Z] 02:46:22     INFO - GECKO(1656) |     #5 mozilla::detail::RunnableMethodImpl<mozilla::gfx::SoftwareVsyncSource*, void (mozilla::gfx::SoftwareVsyncSource::*)(mozilla::TimeStamp const&, mozilla::TimeStamp const&), true, (mozilla::RunnableKind)1, mozilla::TimeStamp, mozilla::TimeStamp>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1200:13 (libxul.so+0x27189a7)
[task 2022-06-03T02:46:22.948Z] 02:46:22     INFO - GECKO(1656) |     #6 RunTask /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:503:11 (libxul.so+0x1d4fe87) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.948Z] 02:46:22     INFO - GECKO(1656) |     #7 MessageLoop::DeferOrRunPendingTask(MessageLoop::PendingTask&&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:512:5 (libxul.so+0x1d4fe87)
[task 2022-06-03T02:46:22.949Z] 02:46:22     INFO - GECKO(1656) |     #8 MessageLoop::DoDelayedWork(base::TimeTicks*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:613:10 (libxul.so+0x1d50c36) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.950Z] 02:46:22     INFO - GECKO(1656) |     #9 base::MessagePumpDefault::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_pump_default.cc:40:27 (libxul.so+0x1d5159e) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.951Z] 02:46:22     INFO - GECKO(1656) |     #10 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d4f25c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.951Z] 02:46:22     INFO - GECKO(1656) |     #11 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:22.952Z] 02:46:22     INFO - GECKO(1656) |     #12 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:22.952Z] 02:46:22     INFO - GECKO(1656) |     #13 base::Thread::ThreadMain() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:187:16 (libxul.so+0x1d71c50) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.953Z] 02:46:22     INFO - GECKO(1656) |     #14 ThreadFunc(void*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:40:13 (libxul.so+0x1d5c0de) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.954Z] 02:46:22     INFO - GECKO(1656) |   Location is heap block of size 112 at 0x7b1c0005bc40 allocated by main thread:
[task 2022-06-03T02:46:22.954Z] 02:46:22     INFO - GECKO(1656) |     #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:667:5 (firefox+0x5c821) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:22.955Z] 02:46:22     INFO - GECKO(1656) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xe0f5b) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:22.956Z] 02:46:22     INFO - GECKO(1656) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x26af388) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.957Z] 02:46:22     INFO - GECKO(1656) |     #3 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:940:35 (libxul.so+0x26af388)
[task 2022-06-03T02:46:22.957Z] 02:46:22     INFO - GECKO(1656) |     #4 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:467:5 (libxul.so+0x26ae250) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.958Z] 02:46:22     INFO - GECKO(1656) |     #5 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1871:25 (libxul.so+0x5a411f7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.959Z] 02:46:22     INFO - GECKO(1656) |     #6 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x12074d5) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.960Z] 02:46:22     INFO - GECKO(1656) |     #7 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1470:12 (libxul.so+0x1fc151b) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.961Z] 02:46:22     INFO - GECKO(1656) |     #8 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:1003:10 (libxul.so+0x1fc151b)
[task 2022-06-03T02:46:22.961Z] 02:46:22     INFO - GECKO(1656) |     #9 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95b2cfa) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.962Z] 02:46:22     INFO - GECKO(1656) |     #10 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95b2cfa)
[task 2022-06-03T02:46:22.963Z] 02:46:22     INFO - GECKO(1656) |     #11 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95b3ddc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.964Z] 02:46:22     INFO - GECKO(1656) |     #12 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95b3ddc)
[task 2022-06-03T02:46:22.965Z] 02:46:22     INFO - GECKO(1656) |     #13 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:731:10 (libxul.so+0x95b4e6a) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.965Z] 02:46:22     INFO - GECKO(1656) |     #14 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1983:12 (libxul.so+0x8860f06) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.966Z] 02:46:22     INFO - GECKO(1656) |     #15 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2011:12 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:22.967Z] 02:46:22     INFO - GECKO(1656) |     #16 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2153:14 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:22.967Z] 02:46:22     INFO - GECKO(1656) |     #17 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2184:10 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:22.968Z] 02:46:22     INFO - GECKO(1656) |     #18 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h (libxul.so+0x95a6ee9) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.969Z] 02:46:22     INFO - GECKO(1656) |     #19 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3119:12 (libxul.so+0x95a6ee9)
[task 2022-06-03T02:46:22.970Z] 02:46:22     INFO - GECKO(1656) |     #20 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:389:13 (libxul.so+0x959b967) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.970Z] 02:46:22     INFO - GECKO(1656) |     #21 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95b2e81) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.971Z] 02:46:22     INFO - GECKO(1656) |     #22 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95b3ddc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.972Z] 02:46:22     INFO - GECKO(1656) |     #23 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95b3ddc)
[task 2022-06-03T02:46:22.973Z] 02:46:22     INFO - GECKO(1656) |     #24 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x874e13e) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.974Z] 02:46:22     INFO - GECKO(1656) |     #25 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:981:17 (libxul.so+0x1fb722b) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.974Z] 02:46:22     INFO - GECKO(1656) |     #26 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x12084c7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.975Z] 02:46:22     INFO - GECKO(1656) |     #27 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x1207812) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.976Z] 02:46:22     INFO - GECKO(1656) |     #28 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:936:11 (libxul.so+0x850277d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.977Z] 02:46:22     INFO - GECKO(1656) |     #29 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5476:18 (libxul.so+0x84f0e7c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.978Z] 02:46:22     INFO - GECKO(1656) |     #30 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5927:8 (libxul.so+0x84f1fd2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.979Z] 02:46:22     INFO - GECKO(1656) |     #31 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5991:21 (libxul.so+0x84f2644) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.980Z] 02:46:22     INFO - GECKO(1656) |     #32 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84fe1e2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.980Z] 02:46:22     INFO - GECKO(1656) |     #33 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:22.981Z] 02:46:22     INFO - GECKO(1656) |     #34 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-06-03T02:46:22.982Z] 02:46:22     INFO - GECKO(1656) |   Thread T27 'Softwar~cThread' (tid=1722, running) created by main thread at:
[task 2022-06-03T02:46:22.983Z] 02:46:22     INFO - GECKO(1656) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox+0x5dfdd) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:22.983Z] 02:46:22     INFO - GECKO(1656) |     #1 CreateThread /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:123:14 (libxul.so+0x1d58b47) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.985Z] 02:46:22     INFO - GECKO(1656) |     #2 PlatformThread::Create(unsigned long, PlatformThread::Delegate*, unsigned long*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:134:10 (libxul.so+0x1d58b47)
[task 2022-06-03T02:46:22.986Z] 02:46:22     INFO - GECKO(1656) |     #3 base::Thread::StartWithOptions(base::Thread::Options const&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:93:8 (libxul.so+0x1d71721) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.987Z] 02:46:22     INFO - GECKO(1656) |     #4 base::Thread::Start() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:83:31 (libxul.so+0x1d71622) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.989Z] 02:46:22     INFO - GECKO(1656) |     #5 mozilla::gfx::SoftwareVsyncSource::SoftwareVsyncSource(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator> const&) /builds/worker/checkouts/gecko/gfx/thebes/SoftwareVsyncSource.cpp:20:3 (libxul.so+0x26c9a83) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.990Z] 02:46:22     INFO - GECKO(1656) |     #6 XrandrSoftwareVsyncSource /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformGtk.cpp:868:33 (libxul.so+0x26be34d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.992Z] 02:46:22     INFO - GECKO(1656) |     #7 gfxPlatformGtk::CreateGlobalHardwareVsyncSource() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatformGtk.cpp:1001:43 (libxul.so+0x26be34d)
[task 2022-06-03T02:46:22.993Z] 02:46:22     INFO - GECKO(1656) |     #8 GetGlobalHardwareVsyncSource /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:3002:34 (libxul.so+0x26af2f6) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:22.994Z] 02:46:22     INFO - GECKO(1656) |     #9 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:939:26 (libxul.so+0x26af2f6)
[task 2022-06-03T02:46:23.001Z] 02:46:23     INFO - GECKO(1656) |     #10 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:467:5 (libxul.so+0x26ae250) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.003Z] 02:46:23     INFO - GECKO(1656) |     #11 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1871:25 (libxul.so+0x5a411f7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.005Z] 02:46:23     INFO - GECKO(1656) |     #12 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x12074d5) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.006Z] 02:46:23     INFO - GECKO(1656) |     #13 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1470:12 (libxul.so+0x1fc151b) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.008Z] 02:46:23     INFO - GECKO(1656) |     #14 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:1003:10 (libxul.so+0x1fc151b)
[task 2022-06-03T02:46:23.009Z] 02:46:23     INFO - GECKO(1656) |     #15 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95b2cfa) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.010Z] 02:46:23     INFO - GECKO(1656) |     #16 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95b2cfa)
[task 2022-06-03T02:46:23.011Z] 02:46:23     INFO - GECKO(1656) |     #17 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95b3ddc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.011Z] 02:46:23     INFO - GECKO(1656) |     #18 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95b3ddc)
[task 2022-06-03T02:46:23.012Z] 02:46:23     INFO - GECKO(1656) |     #19 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:731:10 (libxul.so+0x95b4e6a) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.013Z] 02:46:23     INFO - GECKO(1656) |     #20 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1983:12 (libxul.so+0x8860f06) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.014Z] 02:46:23     INFO - GECKO(1656) |     #21 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2011:12 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:23.015Z] 02:46:23     INFO - GECKO(1656) |     #22 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2153:14 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:23.016Z] 02:46:23     INFO - GECKO(1656) |     #23 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2184:10 (libxul.so+0x8860f06)
[task 2022-06-03T02:46:23.017Z] 02:46:23     INFO - GECKO(1656) |     #24 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h (libxul.so+0x95a6ee9) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.017Z] 02:46:23     INFO - GECKO(1656) |     #25 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3119:12 (libxul.so+0x95a6ee9)
[task 2022-06-03T02:46:23.018Z] 02:46:23     INFO - GECKO(1656) |     #26 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:389:13 (libxul.so+0x959b967) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.019Z] 02:46:23     INFO - GECKO(1656) |     #27 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95b2e81) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.020Z] 02:46:23     INFO - GECKO(1656) |     #28 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95b3ddc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.021Z] 02:46:23     INFO - GECKO(1656) |     #29 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95b3ddc)
[task 2022-06-03T02:46:23.022Z] 02:46:23     INFO - GECKO(1656) |     #30 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x874e13e) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.023Z] 02:46:23     INFO - GECKO(1656) |     #31 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:981:17 (libxul.so+0x1fb722b) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.024Z] 02:46:23     INFO - GECKO(1656) |     #32 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0x12084c7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.025Z] 02:46:23     INFO - GECKO(1656) |     #33 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0x1207812) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.025Z] 02:46:23     INFO - GECKO(1656) |     #34 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:936:11 (libxul.so+0x850277d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.026Z] 02:46:23     INFO - GECKO(1656) |     #35 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5476:18 (libxul.so+0x84f0e7c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.027Z] 02:46:23     INFO - GECKO(1656) |     #36 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5927:8 (libxul.so+0x84f1fd2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.028Z] 02:46:23     INFO - GECKO(1656) |     #37 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5991:21 (libxul.so+0x84f2644) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.029Z] 02:46:23     INFO - GECKO(1656) |     #38 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84fe1e2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.030Z] 02:46:23     INFO - GECKO(1656) |     #39 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:23.030Z] 02:46:23     INFO - GECKO(1656) |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-06-03T02:46:23.031Z] 02:46:23     INFO - GECKO(1656) |   Thread T98 'Softwar~cThread' (tid=1967, running) created by main thread at:
[task 2022-06-03T02:46:23.032Z] 02:46:23     INFO - GECKO(1656) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1022:3 (firefox+0x5dfdd) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:23.033Z] 02:46:23     INFO - GECKO(1656) |     #1 CreateThread /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:123:14 (libxul.so+0x1d58b47) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.034Z] 02:46:23     INFO - GECKO(1656) |     #2 PlatformThread::Create(unsigned long, PlatformThread::Delegate*, unsigned long*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:134:10 (libxul.so+0x1d58b47)
[task 2022-06-03T02:46:23.036Z] 02:46:23     INFO - GECKO(1656) |     #3 base::Thread::StartWithOptions(base::Thread::Options const&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:93:8 (libxul.so+0x1d71721) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.037Z] 02:46:23     INFO - GECKO(1656) |     #4 base::Thread::Start() /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:83:31 (libxul.so+0x1d71622) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.038Z] 02:46:23     INFO - GECKO(1656) |     #5 mozilla::gfx::SoftwareVsyncSource::SoftwareVsyncSource(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator> const&) /builds/worker/checkouts/gecko/gfx/thebes/SoftwareVsyncSource.cpp:20:3 (libxul.so+0x26c9a83) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.039Z] 02:46:23     INFO - GECKO(1656) |     #6 gfxPlatform::GetSoftwareVsyncSource() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:3019:32 (libxul.so+0x26b0d1c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.040Z] 02:46:23     INFO - GECKO(1656) |     #7 gfxPlatform::ReInitFrameRate(char const*, void*) /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:3076:24 (libxul.so+0x26b10b7) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.041Z] 02:46:23     INFO - GECKO(1656) |     #8 NotifyCallbacks(nsTString<char> const&, PrefWrapper const*) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1772:9 (libxul.so+0x12450ad) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.042Z] 02:46:23     INFO - GECKO(1656) |     #9 NotifyCallbacks /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1527:3 (libxul.so+0x128b076) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.043Z] 02:46:23     INFO - GECKO(1656) |     #10 pref_SetPref(nsTString<char> const&, mozilla::PrefType, mozilla::PrefValueKind, PrefValue, bool, bool, bool) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:1730:5 (libxul.so+0x128b076)
[task 2022-06-03T02:46:23.044Z] 02:46:23     INFO - GECKO(1656) |     #11 mozilla::Preferences::SetBool(char const*, bool, mozilla::PrefValueKind) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:5006:10 (libxul.so+0x121eccc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.045Z] 02:46:23     INFO - GECKO(1656) |     #12 nsPrefBranch::SetBoolPref(char const*, bool) /builds/worker/checkouts/gecko/modules/libpref/Preferences.cpp:2169:10 (libxul.so+0x121ebcd) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.046Z] 02:46:23     INFO - GECKO(1656) |     #13 SetBoolPref /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h:102:3 (libxul.so+0x1292f2b) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.047Z] 02:46:23     INFO - GECKO(1656) |     #14 non-virtual thunk to mozilla::Preferences::SetBoolPref(char const*, bool) /builds/worker/workspace/obj-build/dist/include/mozilla/Preferences.h (libxul.so+0x1292f2b)
[task 2022-06-03T02:46:23.047Z] 02:46:23     INFO - GECKO(1656) |     #15 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0x12074d5) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.048Z] 02:46:23     INFO - GECKO(1656) |     #16 XPC_WN_CallMethod(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:963:10 (libxul.so+0x1fc10e6) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.049Z] 02:46:23     INFO - GECKO(1656) |     #17 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:420:13 (libxul.so+0x95b2cfa) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.050Z] 02:46:23     INFO - GECKO(1656) |     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:12 (libxul.so+0x95b2cfa)
[task 2022-06-03T02:46:23.051Z] 02:46:23     INFO - GECKO(1656) |     #19 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95a8886) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.053Z] 02:46:23     INFO - GECKO(1656) |     #20 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:578:10 (libxul.so+0x95a8886)
[task 2022-06-03T02:46:23.055Z] 02:46:23     INFO - GECKO(1656) |     #21 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3314:16 (libxul.so+0x95a8886)
[task 2022-06-03T02:46:23.056Z] 02:46:23     INFO - GECKO(1656) |     #22 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:389:13 (libxul.so+0x959b967) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.057Z] 02:46:23     INFO - GECKO(1656) |     #23 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:539:13 (libxul.so+0x95b2e81) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.058Z] 02:46:23     INFO - GECKO(1656) |     #24 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:574:10 (libxul.so+0x95b3ddc) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.060Z] 02:46:23     INFO - GECKO(1656) |     #25 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:605:8 (libxul.so+0x95b3ddc)
[task 2022-06-03T02:46:23.062Z] 02:46:23     INFO - GECKO(1656) |     #26 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x874f0c1) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.062Z] 02:46:23     INFO - GECKO(1656) |     #27 mozilla::dom::MessageListener::ReceiveMessage(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::ReceiveMessageArgument const&, JS::MutableHandle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/MessageManagerBinding.cpp:6083:8 (libxul.so+0x306c344) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.062Z] 02:46:23     INFO - GECKO(1656) |     #28 ReceiveMessage /builds/worker/workspace/obj-build/dist/include/mozilla/dom/MessageManagerBinding.h:673:12 (libxul.so+0x550fdb3) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.063Z] 02:46:23     INFO - GECKO(1656) |     #29 mozilla::dom::JSActor::CallReceiveMessage(JSContext*, mozilla::dom::JSActorMessageMeta const&, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActor.cpp:271:22 (libxul.so+0x550fdb3)
[task 2022-06-03T02:46:23.064Z] 02:46:23     INFO - GECKO(1656) |     #30 mozilla::dom::JSActor::ReceiveQuery(JSContext*, mozilla::dom::JSActorMessageMeta const&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActor.cpp:303:3 (libxul.so+0x551023d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.066Z] 02:46:23     INFO - GECKO(1656) |     #31 mozilla::dom::JSActorManager::ReceiveRawMessage(mozilla::dom::JSActorMessageMeta const&, mozilla::Maybe<mozilla::dom::ipc::StructuredCloneData>&&, mozilla::Maybe<mozilla::dom::ipc::StructuredCloneData>&&) /builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActorManager.cpp:199:14 (libxul.so+0x55129de) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.066Z] 02:46:23     INFO - GECKO(1656) |     #32 operator() /builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActor.cpp:358:22 (libxul.so+0x5522d67) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.066Z] 02:46:23     INFO - GECKO(1656) |     #33 mozilla::detail::RunnableFunction<mozilla::dom::JSActor::SendRawMessageInProcess(mozilla::dom::JSActorMessageMeta const&, mozilla::Maybe<mozilla::dom::ipc::StructuredCloneData>&&, mozilla::Maybe<mozilla::dom::ipc::StructuredCloneData>&&, std::function<already_AddRefed<mozilla::dom::JSActorManager> ()>&&)::$_0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:531:5 (libxul.so+0x5522d67)
[task 2022-06-03T02:46:23.067Z] 02:46:23     INFO - GECKO(1656) |     #34 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:475:16 (libxul.so+0x11e9447) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.068Z] 02:46:23     INFO - GECKO(1656) |     #35 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:788:26 (libxul.so+0x11c219d) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.072Z] 02:46:23     INFO - GECKO(1656) |     #36 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:620:15 (libxul.so+0x11c0636) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.072Z] 02:46:23     INFO - GECKO(1656) |     #37 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:398:36 (libxul.so+0x11c0914) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.072Z] 02:46:23     INFO - GECKO(1656) |     #38 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0x11ed107) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.072Z] 02:46:23     INFO - GECKO(1656) |     #39 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:531:5 (libxul.so+0x11ed107)
[task 2022-06-03T02:46:23.073Z] 02:46:23     INFO - GECKO(1656) |     #40 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1180:16 (libxul.so+0x11d66b2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.073Z] 02:46:23     INFO - GECKO(1656) |     #41 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:465:10 (libxul.so+0x11dcd85) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.073Z] 02:46:23     INFO - GECKO(1656) |     #42 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x1e2f8eb) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.073Z] 02:46:23     INFO - GECKO(1656) |     #43 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:380:10 (libxul.so+0x1d4f25c) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.076Z] 02:46:23     INFO - GECKO(1656) |     #44 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:373:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:23.077Z] 02:46:23     INFO - GECKO(1656) |     #45 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:355:3 (libxul.so+0x1d4f25c)
[task 2022-06-03T02:46:23.078Z] 02:46:23     INFO - GECKO(1656) |     #46 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x5a87216) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.079Z] 02:46:23     INFO - GECKO(1656) |     #47 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x83b2b63) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.079Z] 02:46:23     INFO - GECKO(1656) |     #48 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5733:22 (libxul.so+0x84f1517) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.080Z] 02:46:23     INFO - GECKO(1656) |     #49 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5927:8 (libxul.so+0x84f1fd2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.081Z] 02:46:23     INFO - GECKO(1656) |     #50 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5991:21 (libxul.so+0x84f2644) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.081Z] 02:46:23     INFO - GECKO(1656) |     #51 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x84fe1e2) (BuildId: a3f87ca21e8581b77a547fc922b7bbcea7eccf12)
[task 2022-06-03T02:46:23.082Z] 02:46:23     INFO - GECKO(1656) |     #52 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:227:22 (firefox+0xdf12f) (BuildId: b2c9eda6388dbbaa4a9fd3bc7e6e3e837b2a6754)
[task 2022-06-03T02:46:23.083Z] 02:46:23     INFO - GECKO(1656) |     #53 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:406:16 (firefox+0xdf12f)
[task 2022-06-03T02:46:23.083Z] 02:46:23     INFO - GECKO(1656) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/widget/VsyncDispatcher.cpp:129:7 in mozilla::VsyncDispatcher::NotifyVsync(mozilla::VsyncEvent const&)
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | ==================
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.085Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.086Z] 02:46:23     INFO - GECKO(1656) | Exiting due to channel error.
[task 2022-06-03T02:46:23.087Z] 02:46:23     INFO - GECKO(1656) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=21.9047) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=5.26522) Exiting due to channel error.
[task 2022-06-03T02:46:23.087Z] 02:46:23     INFO - GECKO(1656) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=29.0449) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=29.7903) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=3.30306) Exiting due to channel error.
[task 2022-06-03T02:46:24.036Z] 02:46:24     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2022-06-03T02:46:24.037Z] 02:46:24     INFO - Buffered messages logged at 02:46:06
[task 2022-06-03T02:46:24.038Z] 02:46:24     INFO - Entering test bound bound doTestNoInput
[task 2022-06-03T02:46:24.038Z] 02:46:24     INFO - Buffered messages logged at 02:46:07
[task 2022-06-03T02:46:24.039Z] 02:46:24     INFO - Console message: [JavaScript Warning: "This page is in Quirks Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”." {file: "https://example.com/" line: 0}]
[task 2022-06-03T02:46:24.041Z] 02:46:24     INFO - TEST-PASS | browser/base/content/test/permissions/browser_canvas_fingerprinting_resistance.js | privacy.resistFingerprinting = false, canvas data == placed data - "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAgElEQVR4Xu3XAREAMAgDMfAvGoR8JqE3muvO3U34rQD8ACegA8IdOEqQAhSgAAUoEE4AgxjEIAYxGEbAGMIgBjGIQQxiMJwABjGIQQxiMIyANYhBDGIQgxjEYDgBDGIQgxjEYBgBaxCDGMQgBjGIwXACGMQgBjGIwTAC1iAG6ww+gEm/gfQLwwkAAAAASUVORK5CYII=" == "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAAgElEQVR4Xu3XAREAMAgDMfAvGoR8JqE3muvO3U34rQD8ACegA8IdOEqQAhSgAAUoEE4AgxjEIAYxGEbAGMIgBjGIQQxiMJwABjGIQQxiMIyANYhBDGIQgxjEYDgBDGIQgxjEYBgBaxCDGMQgBjGIwXACGMQgBjGIwTAC1iAG6ww+gEm/gfQLwwkAAAAASUVORK5CYII=" - 
```

---

## Comment 1 by release-mgmt-account-bot@mozilla.tld
*2022-06-03T04:17:09Z*

:bas.schouten, since you are the author of the regressor, bug 1768662, could you take a look?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#needinfo_regression_author.py).

---

## Comment 2 by continuation@gmail.com
*2022-06-03T13:47:23Z*

It looks like this is a race on mVsyncSkipCounter. That value getting garbled doesn't seem like it could cause any real security issues.

---

## Comment 3 by mstange.moz@gmail.com
*2022-06-03T13:56:37Z*

Ok so we have two SoftwareVsyncSources, one of them created by `gfxPlatform::GetSoftwareVsyncSource()` and one of them created by `gfxPlatformGtk::CreateGlobalHardwareVsyncSource()`. Each of them has their own vsync thread.

The race is on a member of VsyncDispatcher. A VsyncDispatcher is only subscribed to one VsyncSource at a time. It can swap out its vsync source with a call to `SetVsyncSource`: https://searchfox.org/mozilla-central/rev/3a1b5e963e92d478b2b4c0f0ddbbefd23aacc05e/widget/VsyncDispatcher.cpp#103
However, it is possible that the unsubscription from the old VsyncSource takes a moment; the old vsync source needs to tell its vsync thread about the unsubscription, and in the meantime, that vsync thread can keep calling NotifyVsync on the VsyncDispatcher which just unregistered itself.

So yes, I think it is possible that VsyncDispatcher::NotifyVsync can be called in a racy way from two different threads, just after it switched out its vsync source.

---

## Comment 4 by mstange.moz@gmail.com
*2022-06-03T14:02:07Z*

I agree with Andrew; a bad value in mVsyncSkipCounter is completely harmless. This bug can be opened.

The pref `gfx.display.frame-rate-divisor` has a default value of 1, and the only place where `mVsyncSkipCounter` is read is in the condition `++mVsyncSkipCounter < StaticPrefs::gfx_display_frame_rate_divisor()`. Even with a data race this condition would still always evaluate to `false`.

But we should make mVsyncSkipCounter an atomic anyway, or move it into mState.

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2022-06-03T14:17:16Z*

The component has been changed since the backlog priority was decided, so we're resetting it.
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#prod_comp_changed_with_priority.py).

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2022-06-03T15:21:01Z*

Set release status flags based on info from the regressing bug 1768662

---

## Comment 7 by orangefactor@bots.tld
*2022-06-06T06:46:24Z*

2 failures in 2917 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-05-30&endday=2022-06-05&tree=all

---

## Comment 8 by mstange.moz@gmail.com
*2022-06-10T22:10:55Z*

Created attachment 9280761
Bug 1772463 - Move mVsyncSkipCounter into mState. r=Bas


VsyncDispatcher::NotifyVsync can be called from two different threads
at the same time, if it just swapped out its vsync source and the old
vsync source is still notifying it. So we need to protect mVsyncSkipCounter
behind a lock.

---

## Comment 9 by orangefactor@bots.tld
*2022-06-13T06:29:54Z*

1 failures in 3336 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-06-06&endday=2022-06-12&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2022-06-20T06:19:23Z*

6 failures in 3170 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 6
  * opt: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-06-13&endday=2022-06-19&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2022-06-27T06:36:00Z*

3 failures in 3075 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-06-20&endday=2022-06-26&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2022-07-04T06:20:59Z*

3 failures in 3312 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-06-27&endday=2022-07-03&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2022-07-11T06:04:36Z*

7 failures in 3072 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 3
* autoland: 4

Platform and build breakdown:
* linux1804-64-tsan-qr: 7
  * opt: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-07-04&endday=2022-07-10&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2022-07-18T06:03:28Z*

11 failures in 3341 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 2
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 11
  * opt: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-07-11&endday=2022-07-17&tree=all

---

## Comment 15 by pulsebot@bmo.tld
*2022-07-19T18:57:27Z*

Pushed by mstange@themasta.com:
https://hg.mozilla.org/integration/autoland/rev/a1d8fc4502f3
Move mVsyncSkipCounter into mState. r=bas

---

## Comment 16 by ncsoregi@mozilla.com
*2022-07-20T10:01:48Z*

https://hg.mozilla.org/mozilla-central/rev/a1d8fc4502f3

---

## Comment 17 by orangefactor@bots.tld
*2022-07-25T06:04:10Z*

2 failures in 3497 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1772463&startday=2022-07-18&endday=2022-07-24&tree=all

---
