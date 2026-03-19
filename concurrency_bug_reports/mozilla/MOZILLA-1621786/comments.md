# Comments for MOZILLA-1621786

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-03-11T21:37:04Z*

**Filed by:** malexandru [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=292733539&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/OX3CgmZ6SPi5fjhIQcfhDA/runs/0/artifacts/public/logs/live_backing.log

---

```
[task 2020-03-11T21:04:00.502Z] 21:04:00     INFO - GECKO(3404) |   Thread T28 'Compositor' (tid=3442, running) created by main thread at:
[task 2020-03-11T21:04:00.502Z] 21:04:00     INFO - GECKO(3404) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (firefox+0x571ab)
[task 2020-03-11T21:04:00.502Z] 21:04:00     INFO - GECKO(3404) |     #1 CreateThread /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:123:14 (libxul.so+0x1261947)
[task 2020-03-11T21:04:00.504Z] 21:04:00     INFO - GECKO(3404) |     #2 PlatformThread::Create(unsigned long, PlatformThread::Delegate*, unsigned long*) /builds/worker/checkouts/gecko/ipc/chromium/src/base/platform_thread_posix.cc:134:10 (libxul.so+0x1261947)
[task 2020-03-11T21:04:00.504Z] 21:04:00     INFO - GECKO(3404) |     #3 base::Thread::StartWithOptions(base::Thread::Options const&) /builds/worker/checkouts/gecko/ipc/chromium/src/base/thread.cc:97:8 (libxul.so+0x1269f46)
[task 2020-03-11T21:04:00.504Z] 21:04:00     INFO - GECKO(3404) |     #4 CreateCompositorThread /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:86:26 (libxul.so+0x202307c)
[task 2020-03-11T21:04:00.504Z] 21:04:00     INFO - GECKO(3404) |     #5 mozilla::layers::CompositorThreadHolder::CompositorThreadHolder() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:38:25 (libxul.so+0x202307c)
[task 2020-03-11T21:04:00.506Z] 21:04:00     INFO - GECKO(3404) |     #6 mozilla::layers::CompositorThreadHolder::Start() /builds/worker/checkouts/gecko/gfx/layers/ipc/CompositorThread.cpp:107:33 (libxul.so+0x202326e)
[task 2020-03-11T21:04:00.506Z] 21:04:00     INFO - GECKO(3404) |     #7 gfxPlatform::InitLayersIPC() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1404:5 (libxul.so+0x2089f6a)
[task 2020-03-11T21:04:00.507Z] 21:04:00     INFO - GECKO(3404) |     #8 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1044:3 (libxul.so+0x2087f0e)
[task 2020-03-11T21:04:00.507Z] 21:04:00     INFO - GECKO(3404) |     #9 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:502:5 (libxul.so+0x2086d40)
[task 2020-03-11T21:04:00.508Z] 21:04:00     INFO - GECKO(3404) |     #10 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1729:25 (libxul.so+0x46f22f7)
[task 2020-03-11T21:04:00.509Z] 21:04:00     INFO - GECKO(3404) |     #11 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:106 (libxul.so+0xa94655)
[task 2020-03-11T21:04:00.509Z] 21:04:00     INFO - GECKO(3404) |     #12 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1443:12 (libxul.so+0x188cb57)
[task 2020-03-11T21:04:00.510Z] 21:04:00     INFO - GECKO(3404) |     #13 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:987:10 (libxul.so+0x188cb57)
[task 2020-03-11T21:04:00.510Z] 21:04:00     INFO - GECKO(3404) |     #14 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:476:13 (libxul.so+0x6497dfe)
[task 2020-03-11T21:04:00.512Z] 21:04:00     INFO - GECKO(3404) |     #15 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:568:12 (libxul.so+0x6497dfe)
[task 2020-03-11T21:04:00.512Z] 21:04:00     INFO - GECKO(3404) |     #16 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:631:10 (libxul.so+0x649a3a3)
[task 2020-03-11T21:04:00.512Z] 21:04:00     INFO - GECKO(3404) |     #17 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:648:8 (libxul.so+0x649a3a3)
[task 2020-03-11T21:04:00.512Z] 21:04:00     INFO - GECKO(3404) |     #18 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:772:10 (libxul.so+0x649a3a3)
[task 2020-03-11T21:04:00.512Z] 21:04:00     INFO - GECKO(3404) |     #19 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2252:12 (libxul.so+0x677b9bd)
[task 2020-03-11T21:04:00.514Z] 21:04:00     INFO - GECKO(3404) |     #20 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2303:12 (libxul.so+0x677b9bd)
[task 2020-03-11T21:04:00.514Z] 21:04:00     INFO - GECKO(3404) |     #21 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2443:14 (libxul.so+0x677b9bd)
[task 2020-03-11T21:04:00.514Z] 21:04:00     INFO - GECKO(3404) |     #22 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2480:10 (libxul.so+0x677b9bd)
[task 2020-03-11T21:04:00.515Z] 21:04:00     INFO - GECKO(3404) |     #23 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:117:10 (libxul.so+0x6488dce)
[task 2020-03-11T21:04:00.516Z] 21:04:00     INFO - GECKO(3404) |     #24 GetObjectElementOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:457:10 (libxul.so+0x6488dce)
[task 2020-03-11T21:04:00.516Z] 21:04:00     INFO - GECKO(3404) |     #25 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:571:10 (libxul.so+0x6488dce)
[task 2020-03-11T21:04:00.516Z] 21:04:00     INFO - GECKO(3404) |     #26 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2847:14 (libxul.so+0x6488dce)
[task 2020-03-11T21:04:00.517Z] 21:04:00     INFO - GECKO(3404) |     #27 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:448:10 (libxul.so+0x647acf9)
[task 2020-03-11T21:04:00.518Z] 21:04:00     INFO - GECKO(3404) |     #28 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:603:13 (libxul.so+0x6498529)
[task 2020-03-11T21:04:00.518Z] 21:04:00     INFO - GECKO(3404) |     #29 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:631:10 (libxul.so+0x64991fe)
[task 2020-03-11T21:04:00.519Z] 21:04:00     INFO - GECKO(3404) |     #30 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:648:8 (libxul.so+0x64991fe)
[task 2020-03-11T21:04:00.520Z] 21:04:00     INFO - GECKO(3404) |     #31 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:2726:10 (libxul.so+0x654e01d)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #32 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:959:17 (libxul.so+0x1883965)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #33 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:125:37 (libxul.so+0xa956a4)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #34 SharedStub <null> (libxul.so+0xa94952)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #35 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:966:11 (libxul.so+0x63765c8)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #36 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4348:16 (libxul.so+0x6366f82)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #37 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4690:8 (libxul.so+0x63681b3)
[task 2020-03-11T21:04:00.521Z] 21:04:00     INFO - GECKO(3404) |     #38 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4741:21 (libxul.so+0x6368504)
[task 2020-03-11T21:04:00.523Z] 21:04:00     INFO - GECKO(3404) |     #39 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6373012)
[task 2020-03-11T21:04:00.523Z] 21:04:00     INFO - GECKO(3404) |     #40 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xc8a33)
[task 2020-03-11T21:04:00.523Z] 21:04:00     INFO - GECKO(3404) |     #41 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xc8a33)
[task 2020-03-11T21:04:00.525Z] 21:04:00     INFO - GECKO(3404) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/gfx/skia/skia/src/core/SkBlitter_Sprite.cpp:89:13 in SkSpriteBlitter_Memcpy::blitRect(int, int, int, int)
[task 2020-03-11T21:04:00.525Z] 21:04:00     INFO - GECKO(3404) | ==================
[task 2020-03-11T21:04:00.561Z] 21:04:00     INFO - GECKO(3404) | Exiting due to channel error.
[task 2020-03-11T21:04:00.562Z] 21:04:00     INFO - GECKO(3404) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=20.1529) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=23.0519) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-03-11T21:04:00.562Z] 21:04:00     INFO - GECKO(3404) | Exiting due to channel error.
[task 2020-03-11T21:04:00.563Z] 21:04:00     INFO - GECKO(3404) | Exiting due to channel error.
[task 2020-03-11T21:04:01.644Z] 21:04:01     INFO - GECKO(3404) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=35.8269)
[task 2020-03-11T21:04:01.683Z] 21:04:01     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2020-03-11T21:04:01.684Z] 21:04:01     INFO - Buffered messages logged at 21:03:58
[task 2020-03-11T21:04:01.684Z] 21:04:01     INFO - add_task | Entering test 
[task 2020-03-11T21:04:01.684Z] 21:04:01     INFO - Buffered messages finished
[task 2020-03-11T21:04:01.685Z] 21:04:01    ERROR - TEST-UNEXPECTED-FAIL | toolkit/components/windowwatcher/test/test_named_window.html | application terminated with exit code -6
[task 2020-03-11T21:04:01.685Z] 21:04:01     INFO - runtests.py | Application ran for: 0:00:52.740523
[task 2020-03-11T21:04:01.686Z] 21:04:01     INFO - zombiecheck | Reading PID log: /tmp/tmpsvrgaUpidlog
[task 2020-03-11T21:04:01.686Z] 21:04:01     INFO - ==> process 3404 launched child process 3421
[task 2020-03-11T21:04:01.686Z] 21:04:01     INFO - ==> process 3404 launched child process 3459
[task 2020-03-11T21:04:01.687Z] 21:04:01     INFO - ==> process 3404 launched child process 3494
[task 2020-03-11T21:04:01.687Z] 21:04:01     INFO - ==> process 3404 launched child process 3545
[task 2020-03-11T21:04:01.687Z] 21:04:01     INFO - ==> process 3404 launched child process 3566
[task 2020-03-11T21:04:01.688Z] 21:04:01     INFO - zombiecheck | Checking for orphan process with PID: 3545
[task 2020-03-11T21:04:01.689Z] 21:04:01     INFO - zombiecheck | Checking for orphan process with PID: 3459
[task 2020-03-11T21:04:01.689Z] 21:04:01     INFO - zombiecheck | Checking for orphan process with PID: 3421
[task 2020-03-11T21:04:01.689Z] 21:04:01     INFO - zombiecheck | Checking for orphan process with PID: 3494
[task 2020-03-11T21:04:01.689Z] 21:04:01     INFO - zombiecheck | Checking for orphan process with PID: 3566
[task 2020-03-11T21:04:01.689Z] 21:04:01     INFO - Stopping web server
[task 2020-03-11T21:04:01.704Z] 21:04:01     INFO - Stopping web socket server
[task 2020-03-11T21:04:01.728Z] 21:04:01     INFO - Stopping ssltunnel
[task 2020-03-11T21:04:01.748Z] 21:04:01  WARNING - leakcheck | refcount logging is off, so leaks can't be detected!
```

---

## Comment 1 by orangefactor@bots.tld
*2020-03-16T06:31:33Z*

1 failures in 5336 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-03-09&endday=2020-03-15&tree=all

---

## Comment 2 by orangefactor@bots.tld
*2020-03-23T06:21:23Z*

1 failures in 4955 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-03-16&endday=2020-03-22&tree=all

---

## Comment 3 by orangefactor@bots.tld
*2020-03-30T06:14:45Z*

8 failures in 4773 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* mozilla-central: 2
* try: 2

Platform breakdown:
* linux64-tsan: 3
* linux1804-64-tsan: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-03-23&endday=2020-03-29&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2020-04-06T06:15:16Z*

11 failures in 5015 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* try: 2
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-03-30&endday=2020-04-05&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2020-04-13T06:10:32Z*

8 failures in 4823 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-04-06&endday=2020-04-12&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2020-04-20T06:28:50Z*

17 failures in 4528 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 13
* try: 3
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-04-13&endday=2020-04-19&tree=all

---

## Comment 7 by orangefactor@bots.tld
*2020-04-27T06:20:53Z*

11 failures in 5582 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 2
* autoland: 7
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-04-20&endday=2020-04-26&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2020-05-04T06:02:30Z*

21 failures in 5423 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 14
* mozilla-release: 2
* mozilla-central: 5

Platform breakdown:
* linux1804-64-tsan: 21

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-04-27&endday=2020-05-03&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2020-05-11T06:08:00Z*

17 failures in 5276 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2
* autoland: 10
* mozilla-beta: 1
* mozilla-central: 4

Platform breakdown:
* linux1804-64-tsan: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-05-04&endday=2020-05-10&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2020-05-18T06:04:29Z*

8 failures in 5488 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* try: 1
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-05-11&endday=2020-05-17&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2020-05-25T06:07:14Z*

11 failures in 4727 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 2
* autoland: 9

Platform breakdown:
* linux1804-64-tsan: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-05-18&endday=2020-05-24&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2020-06-01T06:04:45Z*

12 failures in 5458 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-central: 2
* mozilla-release: 2

Platform breakdown:
* linux1804-64-tsan: 12

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-05-25&endday=2020-05-31&tree=all

---

## Comment 13 by orangefactor@bots.tld
*2020-06-08T06:01:54Z*

12 failures in 4949 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 8
* mozilla-beta: 2
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 12

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-06-01&endday=2020-06-07&tree=all

---

## Comment 14 by orangefactor@bots.tld
*2020-06-15T06:06:29Z*

9 failures in 5211 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 1
* mozilla-beta: 1
* try: 1

Platform breakdown:
* linux1804-64-tsan: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-06-08&endday=2020-06-14&tree=all

---

## Comment 15 by orangefactor@bots.tld
*2020-06-22T06:03:41Z*

12 failures in 4035 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 10
* mozilla-central: 2

Platform breakdown:
* linux1804-64-tsan: 12

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-06-15&endday=2020-06-21&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2020-06-29T06:01:38Z*

16 failures in 5252 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 2
* try: 2
* autoland: 9
* mozilla-central: 3

Platform breakdown:
* linux1804-64-tsan: 16

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-06-22&endday=2020-06-28&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2020-07-06T06:08:12Z*

22 failures in 4516 pushes (0.005 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 3
* mozilla-release: 1
* mozilla-beta: 1
* mozilla-esr78: 2
* autoland: 11
* mozilla-central: 4

Platform breakdown:
* linux1804-64-tsan: 22

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-06-29&endday=2020-07-05&tree=all

---

## Comment 18 by orangefactor@bots.tld
*2020-07-13T06:25:25Z*

10 failures in 5265 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1
* mozilla-central: 2
* mozilla-release: 1
* autoland: 6

Platform breakdown:
* linux1804-64-tsan: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-07-06&endday=2020-07-12&tree=all

---

## Comment 19 by orangefactor@bots.tld
*2020-07-20T06:08:14Z*

11 failures in 4014 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-central: 2
* mozilla-beta: 1
* try: 1

Platform breakdown:
* linux1804-64-tsan: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-07-13&endday=2020-07-19&tree=all

---

## Comment 20 by orangefactor@bots.tld
*2020-07-27T06:11:54Z*

11 failures in 4310 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* try: 2

Platform breakdown:
* linux1804-64-tsan: 11

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-07-20&endday=2020-07-26&tree=all

---

## Comment 21 by orangefactor@bots.tld
*2020-08-03T06:04:26Z*

16 failures in 4289 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 5
* autoland: 8
* try: 2
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 16

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-07-27&endday=2020-08-02&tree=all

---

## Comment 22 by orangefactor@bots.tld
*2020-08-10T06:02:26Z*

15 failures in 4618 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 13
* mozilla-central: 1
* try: 1

Platform breakdown:
* linux1804-64-tsan: 15

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-08-03&endday=2020-08-09&tree=all

---

## Comment 23 by orangefactor@bots.tld
*2020-08-17T06:06:41Z*

13 failures in 3601 pushes (0.004 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* mozilla-central: 2
* mozilla-beta: 1
* try: 1

Platform breakdown:
* linux1804-64-tsan: 13

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-08-10&endday=2020-08-16&tree=all

---

## Comment 24 by choller@mozilla.com
*2020-08-20T12:53:20Z*

Created attachment 9171189
Bug 1621786 - Fix an incomplete skia suppression. r?mattwoodrow

---

## Comment 25 by pulsebot@bmo.tld
*2020-08-23T09:45:40Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e09bbfd9cc0d
Fix an incomplete skia suppression. r=mattwoodrow

---

## Comment 26 by aryx.bugmail@gmx-topmail.de
*2020-08-23T23:41:33Z*

https://hg.mozilla.org/mozilla-central/rev/e09bbfd9cc0d

---

## Comment 27 by orangefactor@bots.tld
*2020-08-24T06:14:47Z*

7 failures in 4100 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* try: 2
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 7

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-08-17&endday=2020-08-23&tree=all

---

## Comment 28 by orangefactor@bots.tld
*2020-09-07T06:09:13Z*

1 failures in 2984 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-08-31&endday=2020-09-06&tree=all

---

## Comment 29 by orangefactor@bots.tld
*2020-09-14T06:23:37Z*

1 failures in 3410 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-09-07&endday=2020-09-13&tree=all

---

## Comment 30 by orangefactor@bots.tld
*2020-10-26T06:09:11Z*

1 failures in 4230 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-10-19&endday=2020-10-25&tree=all

---

## Comment 31 by orangefactor@bots.tld
*2020-11-02T06:35:01Z*

1 failures in 4275 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1621786&startday=2020-10-26&endday=2020-11-01&tree=all

---

## Comment 32 by orangefactor@bots.tld
*2020-11-30T06:21:04Z*

1 failures in 1479 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1621786&startday=2020-11-23&endday=2020-11-29&tree=all

---

## Comment 33 by orangefactor@bots.tld
*2020-12-07T06:16:10Z*

1 failures in 3712 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1621786&startday=2020-11-30&endday=2020-12-06&tree=all

---

## Comment 34 by orangefactor@bots.tld
*2020-12-14T06:41:32Z*

1 failures in 4060 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1621786&startday=2020-12-07&endday=2020-12-13&tree=all

---

## Comment 35 by orangefactor@bots.tld
*2021-01-11T06:08:48Z*

1 failures in 2956 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1621786&startday=2021-01-04&endday=2021-01-10&tree=all

---

## Comment 36 by orangefactor@bots.tld
*2021-02-01T06:10:53Z*

1 failures in 3891 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1621786&startday=2021-01-25&endday=2021-01-31&tree=all

---
