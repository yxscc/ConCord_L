# Comments for MOZILLA-1836225

## Comment 0 by yjuglaret@mozilla.com
*2023-06-01T08:26:40Z*

(Note: This message was edited to clarify it, after learning that in work related to the Background Hang Reporter, we define a hang as "the eventloop didn't move forward in 128ms". I was assuming that a hang was defined with a much larger amount of time but this deadlock makes a lot more sense then. Thanks [:florian] for these details.)

Yesterday I experienced permanent unresponsiveness from the main process in Nightly (I have a dump at hand if that can help further investigation, feel free to ask for it). The main thread's stack was as follows after attaching to the main process:

```
   0  Id: 1f30.1f50 Suspend: 2 Teb: 000000e6`efbd1000 Unfrozen "0xdd100003"
 # Child-SP          RetAddr               Call Site
00 000000e6`f03f88f8 00007ffe`607428a2     ntdll!NtProtectVirtualMemory+0x14
01 000000e6`f03f8900 00007ffe`60742934     ntdll!LdrpChangeMrdataProtection+0x4e
02 000000e6`f03f8940 00007ffe`607836b4     ntdll!LdrProtectMrdata+0x74
03 000000e6`f03f8970 00007ffe`607835ed     ntdll!RtlxRemoveInvertedFunctionTable+0xb0
04 000000e6`f03f89a0 00007ffe`607835b3     ntdll!RtlRemoveInvertedFunctionTable+0x1d
05 000000e6`f03f89d0 00007ffe`60732119     ntdll!LdrpUnmapModule+0x27
06 000000e6`f03f8a00 00007ffe`6073ceb2     ntdll!LdrpDereferenceModule+0xad
07 000000e6`f03f8a30 00007ffe`5db7928e     ntdll!LdrUnloadDll+0x52
08 000000e6`f03f8a60 00007ffd`f9c7a287     KERNELBASE!FreeLibrary+0x1e
09 000000e6`f03f8a90 00007ffd`f9c8946b     libGLESv2!rx::Renderer11::release+0x3a7 [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libANGLE/renderer/d3d/d3d11/Renderer11.cpp @ 2281] 
0a (Inline Function) --------`--------     libGLESv2!rx::Renderer11::~Renderer11+0xf [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libANGLE/renderer/d3d/d3d11/Renderer11.cpp @ 541] 
0b 000000e6`f03f8ad0 00007ffd`f9c1a5a5     libGLESv2!rx::Renderer11::~Renderer11+0x1b [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libANGLE/renderer/d3d/d3d11/Renderer11.cpp @ 540] 
0c (Inline Function) --------`--------     libGLESv2!SafeDelete+0x1d [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/common/angleutils.h @ 258] 
0d 000000e6`f03f8b10 00007ffd`f9b5da1c     libGLESv2!rx::DisplayD3D::terminate+0x25 [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libANGLE/renderer/d3d/DisplayD3D.cpp @ 265] 
0e 000000e6`f03f8b40 00007ffd`f9d26255     libGLESv2!egl::Display::terminate+0x10fc [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libANGLE/Display.cpp @ 1220] 
0f 000000e6`f03f8c50 00007ffd`f9d276ee     libGLESv2!egl::Terminate+0x95 [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libGLESv2/egl_stubs.cpp @ 696] 
10 000000e6`f03f8cc0 00007ffd`e7d7cbea     libGLESv2!EGL_Terminate+0x6e [/builds/worker/checkouts/gecko/gfx/angle/checkout/src/libGLESv2/entry_points_egl_autogen.cpp @ 453] 
11 (Inline Function) --------`--------     xul!mozilla::gl::GLLibraryEGL::fTerminate+0xd [/builds/worker/checkouts/gecko/gfx/gl/GLLibraryEGL.h @ 254] 
12 (Inline Function) --------`--------     xul!mozilla::gl::EglDisplay::fTerminate+0x18 [/builds/worker/checkouts/gecko/gfx/gl/GLLibraryEGL.h @ 742] 
13 000000e6`f03f8d30 00007ffd`e7d78825     xul!mozilla::gl::EglDisplay::~EglDisplay+0x3a [/builds/worker/checkouts/gecko/gfx/gl/GLLibraryEGL.cpp @ 826] 
14 (Inline Function) --------`--------     xul!std::_Ref_count_base::_Decref+0x15 [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1106] 
15 (Inline Function) --------`--------     xul!std::_Ptr_base<mozilla::gl::EglDisplay>::_Decref+0x21 [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1331] 
16 (Inline Function) --------`--------     xul!std::shared_ptr<mozilla::gl::EglDisplay>::~shared_ptr+0x21 [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1614] 
17 000000e6`f03f8d70 00007ffd`e7d80600     xul!mozilla::gl::GLContextEGL::~GLContextEGL+0x45 [/builds/worker/checkouts/gecko/gfx/gl/GLContextProviderEGL.cpp @ 409] 
18 000000e6`f03f8dc0 00007ffd`e886619b     xul!mozilla::gl::GLContextEGL::~GLContextEGL+0x10 [/builds/worker/checkouts/gecko/gfx/gl/GLContextProviderEGL.cpp @ 392] 
19 000000e6`f03f8e00 00007ffd`e8865dc0     xul!mozilla::WebGLContext::~WebGLContext+0x1b [/builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp @ 163] 
1a 000000e6`f03f8e50 00007ffd`e882da16     xul!mozilla::WebGLContext::~WebGLContext+0x10 [/builds/worker/checkouts/gecko/dom/canvas/WebGLContext.cpp @ 163] 
1b (Inline Function) --------`--------     xul!mozilla::detail::RefCounted<mozilla::VRefCounted,1>::Release+0x17 [/builds/worker/workspace/obj-build/dist/include/mozilla/RefCounted.h @ 255] 
1c (Inline Function) --------`--------     xul!mozilla::RefPtrTraits<mozilla::WebGLContext>::Release+0x17 [/builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h @ 54] 
1d (Inline Function) --------`--------     xul!RefPtr<mozilla::WebGLContext>::ConstRemovingRefPtrTraits<mozilla::WebGLContext>::Release+0x17 [/builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h @ 420] 
1e (Inline Function) --------`--------     xul!RefPtr<mozilla::WebGLContext>::~RefPtr+0x20 [/builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h @ 85] 
1f 000000e6`f03f8e90 00007ffd`e87fe82b     xul!mozilla::HostWebGLContext::~HostWebGLContext+0x1d6 [/builds/worker/checkouts/gecko/dom/canvas/HostWebGLContext.cpp @ 74] 
20 (Inline Function) --------`--------     xul!mozilla::DefaultDelete<mozilla::HostWebGLContext>::operator()+0x8 [/builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h @ 459] 
21 (Inline Function) --------`--------     xul!mozilla::UniquePtr<mozilla::HostWebGLContext,mozilla::DefaultDelete<mozilla::HostWebGLContext> >::reset+0x97 [/builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h @ 301] 
22 (Inline Function) --------`--------     xul!mozilla::UniquePtr<mozilla::HostWebGLContext,mozilla::DefaultDelete<mozilla::HostWebGLContext> >::~UniquePtr+0x97 [/builds/worker/workspace/obj-build/dist/include/mozilla/UniquePtr.h @ 249] 
23 000000e6`f03f8ee0 00007ffd`e8800748     xul!mozilla::webgl::NotLostData::~NotLostData+0x2ab [/builds/worker/checkouts/gecko/dom/canvas/ClientWebGLContext.cpp @ 55] 
24 (Inline Function) --------`--------     xul!std::_Ref_count_base::_Decref+0x15 [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1106] 
25 (Inline Function) --------`--------     xul!std::_Ptr_base<mozilla::webgl::NotLostData>::_Decref+0x1f [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1331] 
26 (Inline Function) --------`--------     xul!std::shared_ptr<mozilla::webgl::NotLostData>::~shared_ptr+0x1f [/builds/worker/fetches/vs/VC/Tools/MSVC/14.29.30133/include/memory @ 1614] 
27 (Inline Function) --------`--------     xul!mozilla::ClientWebGLContext::FuncScope::~FuncScope+0x38 [/builds/worker/checkouts/gecko/dom/canvas/ClientWebGLContext.h @ 840] 
28 000000e6`f03f8f20 00007ffd`e851923c     xul!mozilla::ClientWebGLContext::EmulateLoseContext+0xb8 [/builds/worker/checkouts/gecko/dom/canvas/ClientWebGLContext.cpp @ 265] 
29 000000e6`f03f8fb0 00007ffd`e6e19f8d     xul!mozilla::dom::WEBGL_lose_context_Binding::loseContext+0x5c [/builds/worker/workspace/obj-build/dom/bindings/WebGLRenderingContextBinding.cpp @ 11814] 
2a 000000e6`f03f9010 00007ffd`e6b2dbee     xul!mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy,mozilla::dom::binding_detail::ThrowExceptions>+0x13d [/builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp @ 3335] 
2b (Inline Function) --------`--------     xul!CallJSNative+0x181 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 486] 
2c (Inline Function) --------`--------     xul!js::InternalCallOrConstruct+0x567 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 580] 
2d (Inline Function) --------`--------     xul!InternalCall+0x567 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 647] 
2e (Inline Function) --------`--------     xul!js::CallFromStack+0x567 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 652] 
2f 000000e6`f03f90c0 00007ffd`e745e4d7     xul!js::Interpret+0xc49e [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 3395] 
30 (Inline Function) --------`--------     xul!MaybeEnterInterpreterTrampoline+0x1a [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 400] 
31 (Inline Function) --------`--------     xul!js::RunScript+0x422 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 458] 
32 (Inline Function) --------`--------     xul!js::InternalCallOrConstruct+0x54c [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 612] 
33 (Inline Function) --------`--------     xul!InternalCall+0x54c [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 647] 
34 000000e6`f03f9590 00007ffd`e74c5020     xul!js::CallFromStack+0x577 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 652] 
35 000000e6`f03f96b0 000000fe`e5b93ba3     xul!js::jit::DoCallFallback+0x4e0 [/builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp @ 1591] 
36 000000e6`f03f99b0 000000fe`e5b997a6     0x000000fe`e5b93ba3
37 000000e6`f03f9a18 000000fe`e5b9b9dd     0x000000fe`e5b997a6
38 000000e6`f03f9a80 000000fe`e5b91540     0x000000fe`e5b9b9dd
39 000000e6`f03f9b40 00007ffd`e55bf8cc     0x000000fe`e5b91540
3a (Inline Function) --------`--------     xul!EnterBaseline+0xd6 [/builds/worker/checkouts/gecko/js/src/jit/BaselineJIT.cpp @ 143] 
3b 000000e6`f03f9c60 00007ffd`e6b2214f     xul!js::jit::EnterBaselineInterpreterAtBranch+0x22c [/builds/worker/checkouts/gecko/js/src/jit/BaselineJIT.cpp @ 199] 
3c 000000e6`f03f9e60 00007ffd`e745e4d7     xul!js::Interpret+0x9ff [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 2251] 
3d (Inline Function) --------`--------     xul!MaybeEnterInterpreterTrampoline+0x1a [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 400] 
3e (Inline Function) --------`--------     xul!js::RunScript+0x422 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 458] 
3f (Inline Function) --------`--------     xul!js::InternalCallOrConstruct+0x54c [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 612] 
40 (Inline Function) --------`--------     xul!InternalCall+0x54c [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 647] 
41 000000e6`f03fa330 00007ffd`e74c5020     xul!js::CallFromStack+0x577 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 652] 
42 000000e6`f03fa450 000000fe`e5b93ba3     xul!js::jit::DoCallFallback+0x4e0 [/builds/worker/checkouts/gecko/js/src/jit/BaselineIC.cpp @ 1591] 
43 000000e6`f03fa750 000000fe`e5b997a6     0x000000fe`e5b93ba3
44 000000e6`f03fa7b0 000000fe`e5b9b9dd     0x000000fe`e5b997a6
45 000000e6`f03fa808 000000fe`e5b91540     0x000000fe`e5b9b9dd
46 000000e6`f03fa8b0 00007ffd`e55bf8cc     0x000000fe`e5b91540
47 (Inline Function) --------`--------     xul!EnterBaseline+0xd6 [/builds/worker/checkouts/gecko/js/src/jit/BaselineJIT.cpp @ 143] 
48 000000e6`f03fa9d0 00007ffd`e6b2214f     xul!js::jit::EnterBaselineInterpreterAtBranch+0x22c [/builds/worker/checkouts/gecko/js/src/jit/BaselineJIT.cpp @ 199] 
49 000000e6`f03fabd0 00007ffd`e6e7b65b     xul!js::Interpret+0x9ff [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 2251] 
4a (Inline Function) --------`--------     xul!MaybeEnterInterpreterTrampoline+0x1a [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 400] 
4b (Inline Function) --------`--------     xul!js::RunScript+0x450 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 458] 
4c (Inline Function) --------`--------     xul!js::InternalCallOrConstruct+0x580 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 612] 
4d (Inline Function) --------`--------     xul!InternalCall+0x580 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 647] 
4e 000000e6`f03fb0a0 00007ffd`e56559ec     xul!js::Call+0x5eb [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 679] 
4f 000000e6`f03fb1d0 00007ffd`e690cae0     xul!js::PromiseObject::create+0x3cc [/builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp @ 2869] 
50 000000e6`f03fb370 00007ffd`e745f437     xul!PromiseConstructor+0x150 [/builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp @ 2780] 
51 (Inline Function) --------`--------     xul!CallJSNative+0x437 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 486] 
52 (Inline Function) --------`--------     xul!CallJSNativeConstructor+0x437 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 502] 
53 000000e6`f03fb460 00007ffd`e6b2e293     xul!InternalConstruct+0x4c7 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 708] 
54 (Inline Function) --------`--------     xul!js::ConstructFromStack+0x2b [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 755] 
55 000000e6`f03fb500 00007ffd`e6e7b65b     xul!js::Interpret+0xcb43 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 3380] 
56 (Inline Function) --------`--------     xul!MaybeEnterInterpreterTrampoline+0x1a [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 400] 
57 (Inline Function) --------`--------     xul!js::RunScript+0x450 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 458] 
58 (Inline Function) --------`--------     xul!js::InternalCallOrConstruct+0x580 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 612] 
59 (Inline Function) --------`--------     xul!InternalCall+0x580 [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 647] 
5a 000000e6`f03fb9d0 00007ffd`e6f0a416     xul!js::Call+0x5eb [/builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp @ 679] 
5b 000000e6`f03fbb00 00007ffd`e57df3bc     xul!JS::Call+0x2c6 [/builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp @ 117] 
5c 000000e6`f03fbc20 00007ffd`e644604b     xul!mozilla::dom::MessageListener::ReceiveMessage+0x21c [/builds/worker/workspace/obj-build/dom/bindings/MessageManagerBinding.cpp @ 6028] 
5d (Inline Function) --------`--------     xul!mozilla::dom::MessageListener::ReceiveMessage+0x6e [/builds/worker/workspace/obj-build/dist/include/mozilla/dom/MessageManagerBinding.h @ 654] 
5e 000000e6`f03fbd70 00007ffd`e57ddf76     xul!mozilla::dom::JSActor::CallReceiveMessage+0x27b [/builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActor.cpp @ 283] 
5f (Inline Function) --------`--------     xul!mozilla::dom::JSActor::ReceiveMessage+0xf0 [/builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActor.cpp @ 299] 
60 000000e6`f03fc080 00007ffd`e63e36fd     xul!mozilla::dom::JSActorManager::ReceiveRawMessage+0x376 [/builds/worker/checkouts/gecko/dom/ipc/jsactor/JSActorManager.cpp @ 204] 
61 000000e6`f03fc320 00007ffd`e56bc259     xul!mozilla::dom::WindowGlobalParent::RecvRawMessage+0x1bd [/builds/worker/checkouts/gecko/dom/ipc/WindowGlobalParent.cpp @ 525] 
62 000000e6`f03fc5a0 00007ffd`e7188047     xul!mozilla::dom::PWindowGlobalParent::OnMessageReceived+0x289 [/builds/worker/workspace/obj-build/ipc/ipdl/PWindowGlobalParent.cpp @ 864] 
63 000000e6`f03fca10 00007ffd`e7079250     xul!mozilla::dom::PContentParent::OnMessageReceived+0x77 [/builds/worker/workspace/obj-build/ipc/ipdl/PContentParent.cpp @ 6773] 
64 (Inline Function) --------`--------     xul!mozilla::ipc::MessageChannel::DispatchAsyncMessage+0x71 [/builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp @ 1811] 
65 (Inline Function) --------`--------     xul!mozilla::ipc::MessageChannel::DispatchMessage+0x33c [/builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp @ 1736] 
66 000000e6`f03fdc70 00007ffd`e7049269     xul!mozilla::ipc::MessageChannel::RunMessage+0x440 [/builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp @ 1536] 
67 (Inline Function) --------`--------     xul!mozilla::ipc::MessageChannel::MessageTask::Run+0x8c [/builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp @ 1634] 
68 (Inline Function) --------`--------     xul!mozilla::RunnableTask::Run+0x119 [/builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp @ 555] 
69 000000e6`f03fdfe0 00007ffd`e7048376     xul!mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal+0xb29 [/builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp @ 879] 
6a (Inline Function) --------`--------     xul!mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal+0xb [/builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp @ 702] 
6b 000000e6`f03fe7e0 00007ffd`e704bc32     xul!mozilla::TaskController::ProcessPendingMTTask+0x56 [/builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp @ 491] 
6c (Inline Function) --------`--------     xul!mozilla::TaskController::TaskController::<lambda_6>::operator()+0xe [/builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp @ 221] 
6d 000000e6`f03fe880 00007ffd`e6dc1bc8     xul!mozilla::detail::RunnableFunction<`lambda at /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:221:7'>::Run+0x12 [/builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h @ 549] 
6e 000000e6`f03fe8b0 00007ffd`e707aa96     xul!nsThread::ProcessNextEvent+0xec8 [/builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp @ 1244] 
6f (Inline Function) --------`--------     xul!NS_ProcessNextEvent+0x30 [/builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp @ 479] 
70 000000e6`f03fec50 00007ffd`e5f1b83f     xul!mozilla::ipc::MessagePump::Run+0x3b6 [/builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp @ 107] 
71 (Inline Function) --------`--------     xul!MessageLoop::RunInternal+0x16 [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 368] 
72 000000e6`f03feed0 00007ffd`e555f24e     xul!MessageLoop::RunHandler+0x2f [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 362] 
73 000000e6`f03fef20 00007ffd`e56ae068     xul!MessageLoop::Run+0x4e [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 344] 
74 000000e6`f03fef80 00007ffd`e56acf7a     xul!nsBaseAppShell::Run+0x28 [/builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp @ 150] 
75 000000e6`f03fefc0 00007ffd`ea03f251     xul!nsAppShell::Run+0x3a [/builds/worker/checkouts/gecko/widget/windows/nsAppShell.cpp @ 615] 
76 000000e6`f03ff140 00007ffd`ea0b9775     xul!nsAppStartup::Run+0x41 [/builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp @ 296] 
77 000000e6`f03ff190 00007ffd`ea0ba4f3     xul!XREMain::XRE_mainRun+0xc45 [/builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp @ 5659] 
78 000000e6`f03ff4b0 00007ffd`e7660f3b     xul!XREMain::XRE_main+0x303 [/builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp @ 5859] 
79 000000e6`f03ff560 00007ff7`d3a5fa69     xul!XRE_main+0x6b [/builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp @ 5915] 
7a (Inline Function) --------`--------     firefox!do_main+0xc6 [/builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp @ 227] 
7b (Inline Function) --------`--------     firefox!NS_internal_main+0x497 [/builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp @ 445] 
7c 000000e6`f03ff640 00007ff7`d3a71218     firefox!wmain+0x729 [/builds/worker/checkouts/gecko/toolkit/xre/nsWindowsWMain.cpp @ 167] 
7d (Inline Function) --------`--------     firefox!invoke_main+0x22 [D:\a\_work\1\s\src\vctools\crt\vcstartup\src\startup\exe_common.inl @ 90] 
7e 000000e6`f03ff870 00007ffe`5f4d26ad     firefox!__scrt_common_main_seh+0x10c [D:\a\_work\1\s\src\vctools\crt\vcstartup\src\startup\exe_common.inl @ 288] 
7f 000000e6`f03ff8b0 00007ffe`6076a9f8     KERNEL32!BaseThreadInitThunk+0x1d
80 000000e6`f03ff8e0 00000000`00000000     ntdll!RtlUserThreadStart+0x28
```

Interestingly, `Suspend: 2` provides evidence that the main thread was suspended (the suspend count was incremented to 2 by the debugger, but the thread was already suspended before that with a suspend count of 1). The kernel stack for this thread is as follows:

```
ntoskrnl!KiSwapContext+0x76
ntoskrnl!KiSwapThread+0xae5
ntoskrnl!KiCommitThreadWait+0x134
ntoskrnl!KeWaitForSingleObject+0x256
ntoskrnl!KiSchedulerApc+0x23e
ntoskrnl!KiDeliverApc+0x2f6
ntoskrnl!KiCheckForKernelApcDelivery+0x2b
ntoskrnl!MiUnlockAndDereferenceVad+0xae
ntoskrnl!MmProtectVirtualMemory+0x32c
ntoskrnl!NtProtectVirtualMemory+0x1d2
ntoskrnl!KiSystemServiceStart+0x195
```

As far as I can tell, the call to `NtProtectVirtualMemory` does not *cause* the lack of responsiveness. Rather, the thread was busy doing some work, it then somehow got suspended, and the system used the call to `NtProtectVirtualMemory` as *an opportunity* to honor the thread's non-zero suspend count and prevent this thread from going any further until the suspend count would be back to zero. To support this idea, I tried suspending a thread that calls into `VirtualProtect` repeatedly in a custom executable, and I got the exact same kernel stack. Here is the code I used for this experiment:

```c++
#include <windows.h>

DWORD __stdcall SuspenderThread(LPVOID aArg) {
	auto thread = reinterpret_cast<HANDLE>(aArg);
	SuspendThread(thread);
	return 0;
}

int main() {
	LPVOID page = VirtualAlloc(nullptr, 0x1000, MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE);
	HANDLE thread = OpenThread(THREAD_SUSPEND_RESUME, FALSE, GetCurrentThreadId());
	CreateThread(nullptr, 0, SuspenderThread, reinterpret_cast<LPVOID>(thread), 0, nullptr);
	DWORD flags = 0;
	for (;;) {
		VirtualProtect(page, 0x1000, PAGE_READWRITE, &flags);
	}
	return 0;
}
```

Back to the original hang, the *BHMgr Monitor* thread has the following stack in the dump, which suggests that this thread is the culprit for the suspension of the main thread:

```
 # Child-SP          RetAddr               Call Site
00 000000e6`f17b9918 00007ffe`60736978     ntdll!NtWaitForAlertByThreadId+0x14
01 000000e6`f17b9920 00007ffe`60730692     ntdll!RtlAcquireSRWLockShared+0x148
02 000000e6`f17b9990 00007ffe`60730319     ntdll!RtlpxLookupFunctionTable+0x42
03 000000e6`f17b99c0 00007ffe`20c23b6c     ntdll!RtlLookupFunctionEntry+0x49
04 000000e6`f17b9a10 00007ffe`20c003a3     mozglue!DoMozStackWalkThread+0x1cc [/builds/worker/checkouts/gecko/mozglue/misc/StackWalk.cpp @ 375] 
05 000000e6`f17b9f90 00007ffd`e67f31c1     mozglue!MozStackWalkThread+0x23 [/builds/worker/checkouts/gecko/mozglue/misc/StackWalk.cpp @ 426] 
06 000000e6`f17b9fd0 00007ffd`e67f3831     xul!DoMozStackWalkBacktrace+0xc1 [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 2184] 
07 (Inline Function) --------`--------     xul!profiler_suspend_and_sample_thread::<lambda_120>::operator()+0x77 [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 6973] 
08 (Inline Function) --------`--------     xul!Sampler::SuspendAndSampleAndResumeThread+0xfe [/builds/worker/checkouts/gecko/tools/profiler/core/platform-win32.cpp @ 285] 
09 000000e6`f17ba520 00007ffd`e67efaa0     xul!profiler_suspend_and_sample_thread+0x1e1 [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 7004] 
0a (Inline Function) --------`--------     xul!profiler_suspend_and_sample_thread::<lambda_19>::operator()::<lambda_1>::operator()+0x20 [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 7058] 
0b (Inline Function) --------`--------     xul!mozilla::profiler::ThreadRegistry::OffThreadRef::WithLockedRWFromAnyThread+0x4f [/builds/worker/workspace/obj-build/dist/include/mozilla/ProfilerThreadRegistry.h @ 188] 
0c (Inline Function) --------`--------     xul!profiler_suspend_and_sample_thread::<lambda_19>::operator()+0x4f [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 7054] 
0d (Inline Function) --------`--------     xul!mozilla::profiler::ThreadRegistry::WithOffThreadRef+0xf7 [/builds/worker/workspace/obj-build/dist/include/mozilla/ProfilerThreadRegistry.h @ 259] 
0e 000000e6`f17bee00 00007ffd`e6821471     xul!profiler_suspend_and_sample_thread+0x160 [/builds/worker/checkouts/gecko/tools/profiler/core/platform.cpp @ 7052] 
0f (Inline Function) --------`--------     xul!mozilla::ThreadStackHelper::GetStack+0x110 [/builds/worker/checkouts/gecko/toolkit/components/backgroundhangmonitor/ThreadStackHelper.cpp @ 146] 
10 000000e6`f17bee90 00007ffd`e5d7276b     xul!mozilla::BackgroundHangThread::Notify+0x291 [/builds/worker/checkouts/gecko/toolkit/components/backgroundhangmonitor/BackgroundHangMonitor.cpp @ 505] 
11 (Inline Function) --------`--------     xul!nsTimerImpl::Fire::<lambda_2>::operator()+0x18 [/builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp @ 675] 
12 (Inline Function) --------`--------     xul!mozilla::detail::VariantImplementation<unsigned char,1,nsCOMPtr<nsITimerCallback>,nsCOMPtr<nsIObserver>,nsTimerImpl::FuncCallback,nsTimerImpl::ClosureCallback>::matchN+0x162 [/builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h @ 309] 
13 (Inline Function) --------`--------     xul!mozilla::detail::VariantImplementation<unsigned char,0,nsTimerImpl::UnknownCallback,nsCOMPtr<nsITimerCallback>,nsCOMPtr<nsIObserver>,nsTimerImpl::FuncCallback,nsTimerImpl::ClosureCallback>::matchN+0x173 [/builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h @ 318] 
14 (Inline Function) --------`--------     xul!mozilla::Variant<nsTimerImpl::UnknownCallback,nsCOMPtr<nsITimerCallback>,nsCOMPtr<nsIObserver>,nsTimerImpl::FuncCallback,nsTimerImpl::ClosureCallback>::matchN+0x173 [/builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h @ 902] 
15 (Inline Function) --------`--------     xul!mozilla::Variant<nsTimerImpl::UnknownCallback,nsCOMPtr<nsITimerCallback>,nsCOMPtr<nsIObserver>,nsTimerImpl::FuncCallback,nsTimerImpl::ClosureCallback>::match+0x173 [/builds/worker/workspace/obj-build/dist/include/mozilla/Variant.h @ 857] 
16 000000e6`f17bf360 00007ffd`e5d63be3     xul!nsTimerImpl::Fire+0x30b [/builds/worker/checkouts/gecko/xpcom/threads/nsTimerImpl.cpp @ 673] 
17 000000e6`f17bf4f0 00007ffd`e6dc1e11     xul!nsTimerEvent::Run+0x63 [/builds/worker/checkouts/gecko/xpcom/threads/TimerThread.cpp @ 483] 
18 000000e6`f17bf6d0 00007ffd`e6dc09f5     xul!nsThread::ProcessNextEvent+0x1111 [/builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp @ 1235] 
19 (Inline Function) --------`--------     xul!NS_ProcessNextEvent+0x29 [/builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp @ 479] 
1a 000000e6`f17bfa70 00007ffd`e5f1b83f     xul!mozilla::ipc::MessagePumpForNonMainThreads::Run+0x1e5 [/builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp @ 330] 
1b (Inline Function) --------`--------     xul!MessageLoop::RunInternal+0x16 [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 368] 
1c 000000e6`f17bfb20 00007ffd`e555f24e     xul!MessageLoop::RunHandler+0x2f [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 362] 
1d 000000e6`f17bfb70 00007ffd`e5d660a2     xul!MessageLoop::Run+0x4e [/builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc @ 344] 
1e 000000e6`f17bfbd0 00007ffd`fa045ded     xul!nsThread::ThreadFunc+0xe2 [/builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp @ 393] 
1f 000000e6`f17bfda0 00007ffd`fa0ca4c1     nss3!_PR_NativeRunThread+0x13d [/builds/worker/checkouts/gecko/nsprpub/pr/src/threads/combined/pruthr.c @ 421] 
20 000000e6`f17bfe10 00007ffe`5e269363     nss3!pr_root+0x11 [/builds/worker/checkouts/gecko/nsprpub/pr/src/md/windows/w95thred.c @ 140] 
21 000000e6`f17bfe40 00007ffe`5f4d26ad     ucrtbase!thread_start<unsigned int (__cdecl*)(void *),1>+0x93
22 000000e6`f17bfe70 00007ffe`20c79428     kernel32!BaseThreadInitThunk+0x1d
23 (Inline Function) --------`--------     mozglue!mozilla::interceptor::FuncHook<mozilla::interceptor::WindowsDllInterceptor<mozilla::interceptor::VMSharingPolicyShared>,void (*)(int, void *, void *)>::operator()+0x15 [/builds/worker/checkouts/gecko/toolkit/xre/dllservices/mozglue/nsWindowsDllInterceptor.h @ 150] 
24 000000e6`f17bfea0 00007ffe`6076a9f8     mozglue!patched_BaseThreadInitThunk+0x28 [/builds/worker/checkouts/gecko/toolkit/xre/dllservices/mozglue/WindowsDllBlocklist.cpp @ 616] 
25 000000e6`f17bff10 00000000`00000000     ntdll!RtlUserThreadStart+0x28
```

In `ntdll!RtlpxLookupFunctionTable`, the *BHMgr Monitor* thread is currently trying to acquire `LdrpInvertedFunctionTableSRWLock`. This lock must be acquired in order to do stack walking, which, here, we want to do on the main thread's stack. But this lock was acquired by the main thread itself in `RtlRemoveInvertedFunctionTable`. So, now that the main thread has been suspended by *BHMgr Monitor*, we have reached a deadlock situation.

The `LdrpInvertedFunctionTableSRWLock` lock is a well known problem for the Firefox Profiler. However, I am not sure that the variant for the Background Hang Reporter problem has already been identified, hence this bug report. Luckily, the Background Hang Reporter is only active in Nightly builds, so this issue does not affect Beta and Release channels.

For the profiler, this issue has been addressed there by forbidding stack walking of the stacks of threads that entered a portion of code which *may* end up acquiring this lock exclusively. As a result, the profiler successfully avoids the deadlock, but is missing some profiling data. We can read the [following details](https://searchfox.org/mozilla-central/source/mozglue/misc/StackWalk.cpp#112-115):

```
// Because various Win64 APIs acquire function-table locks, we need a way of
// preventing stack walking while those APIs are being called. Otherwise, the
// stack walker may suspend a thread holding such a lock, and deadlock when the
// stack unwind code attempts to wait for that lock.
```

Similarly, we could prevent the Background Hang Reporter from trying to stackwalk threads that are currently on paths which *may* end up acquiring this lock exclusively. But, maybe this is in fact already implemented, and the problem is that the path in the stack from above is not yet marked as susceptible to acquire the lock exclusively?

Also, I wonder if we could implement some kind of "lock stealing" here: if the Background Hang Reporter (or, in fact, the profiler) was able to identify that it suspended the thread which currently holds this lock exclusively, then there would be no risk in using the resource that is guarded by the lock. In practice, though, this idea is hard to implement because this lock is internal to `ntdll` and not exposed: it is hard to identify which thread holds it, and hard to e.g. prevent `RtlLookupFunctionEntry` from trying to acquire it. Doing something like this may require potentially risky low-level tricks, but it could be worth exploring this idea, considering that this could improve profiling accuracy and prevent this kind of deadlocks at the same time.

---

## Comment 1 by dpawlak007@gmail.com
*2023-06-02T08:27:11Z*

https://rankmax.pl/

---

## Comment 2 by yjuglaret@mozilla.com
*2023-06-14T14:01:37Z*

I will propose a patch to fix the following problems, which I identified while working on this bug:

- The background hang monitor does not call [`InitializeWin64ProfilerHooks`](https://searchfox.org/mozilla-central/source/mozglue/baseprofiler/core/platform-win32.cpp#328-344). This explains why `LdrUnloadDll` and `LdrResolveDelayLoadedAPI` can lead to deadlocks in Nightly, like the one I experienced in comment 1 where `LdrUnloadDll` is in the call stack. I suggest we move the `InitializeWin64ProfilerHooks` code out of the profiler and call it during background hang monitor initialization.
- `InitializeWin64ProfilerHooks` is also not called by [`mozilla::baseprofiler::locked_profiler_start`](https://searchfox.org/mozilla-central/source/mozglue/baseprofiler/core/platform.cpp#3120-3122) and [`locked_profiler_start`](https://searchfox.org/mozilla-central/source/tools/profiler/core/platform.cpp#5769-5771) in Windows aarch64 builds. Since [stack walking relies on `RtlLookupFunctionEntry` in aarch64 builds](https://searchfox.org/mozilla-central/source/mozglue/misc/StackWalk.cpp#348-393) (see bug 1513088), this could result in deadlocks when using the Firefox Profiler on aarch64, including in Release channel versions. I suggest we call this function in aarch64 builds.

(Edit: The extra work listed below has been moved to another bug.)

In addition to that, the patch adds a more satisfying solution to the deadlock issue. We collect a pointer to the relevant `ntdll` internal SRW lock, namely `LdrpInvertedFunctionTableSRWLock` (according to PDB symbols), and that lets us use [`AcquireSRWLockShared`](https://learn.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-acquiresrwlockshared) and [`TryAcquireSRWLockShared`](https://learn.microsoft.com/en-us/windows/win32/api/synchapi/nf-synchapi-tryacquiresrwlockshared) on this lock. Consequently, we can force satisfying behavior based on the use case, as discussed with [:florian]:

- we can ensure no waiting for the lock (+ no deadlock) in the profiler: we call `TryAcquireSRWLockShared` before walking the stack (and give up on stack walking if that call fails), which means we can walk the stack without deadlock if it works, since `RtlLookupFunctionEntry` is guaranteed to be able to acquire the same SRW lock as shared;
- we can ensure the ability to collect a stack (+ no deadlock) in background hang monitor: we call `AcquireSRWLockShared` before suspending the thread, which guarantees that `RtlLookupFunctionEntry` will be able to acquire the same SRW lock as shared after suspension.

We will keep [stack walk suppressions](https://searchfox.org/mozilla-central/source/mozglue/misc/StackWalk.cpp#112-139) as a fallback coarse-grained solution, which can help e.g. if we have trouble/doubt when collecting the address for `LdrpInvertedFunctionTableSRWLock`.

As an example of the impact of this change, here are two profiles for diagnosing the same issue (bug 1823412, which involved a lot of DLL loading):
- old profile: https://share.firefox.dev/463QwtN , flame graph shows ~10000 samples without stack (`NtClose`, `NtCreateSection`, ...);
- new profile: https://share.firefox.dev/3N9xFVL , flame graph shows that these leaf nodes now have a stack that includes a call to `LdrLoadDll` (which has stack walking suppression hence why they don't have a stack in the previous profile).

Note: This solution does not implement "lock stealing", because it didn't seem necessary here. The current solution looks good enough. If the suspended thread is holding the lock, the profiler will simply not collect a stack (and this is a rather unlikely event). We could technically implement lock stealing e.g. by hooking `RtlAcquireSRWLockExclusive` to keep track of the thread that is holding the lock exclusively, but that would be more complexity for little gain as far as I can tell.

---

## Comment 3 by mstange.moz@gmail.com
*2023-06-14T14:59:14Z*

(In reply to Yannis Juglaret [:yannis] from comment #2)
> We collect a pointer to the relevant `ntdll` internal SRW lock, namely `LdrpInvertedFunctionTableSRWLock` (according to PDB symbols),

What happens if Windows changes its implementation?

---

## Comment 4 by yjuglaret@mozilla.com
*2023-06-14T15:48:57Z*

(In reply to Markus Stange [:mstange] from comment #3)
> What happens if Windows changes its implementation?

The current proposal identifies `LdrpInvertedFunctionTableSRWLock` by hooking `RtlAcquireSRWLockShared` and then calling into `RtlLookupFunctionEntry`. We assume that the first argument that our hooked function will receive from the thread doing the call is the address for `LdrpInvertedFunctionTableSRWLock`. This solution relies on the following assumption: if calling `RtlLookupFunctionEntry` tries to acquire one (and only one) SRW lock as shared, then we are in a known ground and we can do what is described in comment 2. If Windows changes its implementation such that calling `RtlLookupFunctionEntry` acquires zero or two (or more) SRW locks as shared, we would fallback to the current solution; namely, stack walk suppressions (until we adapt our code to the new implementation).

Note that the stack walk suppression strategy also relies on assumptions that could break over time: it assumes that we have added stack walk suppressions to *all* calls that could ultimately lead to acquiring `LdrpInvertedFunctionTableSRWLock` as exclusive. If Windows adds a new path that does that, we could start experiencing deadlocks until we adapt our code to add stack walk suppressions on that path. The proposed solution, however, would not be impacted by such changes, as it would just detect that the lock is taken when it is.

---

## Comment 5 by mstange.moz@gmail.com
*2023-06-14T16:09:49Z*

Sounds great! Thank you for working on this.

Would we have similar problems if we did our own stack walking manually? I suppose we would still need to list the loaded images to find the right unwind information for a given address - is that possible without grabbing a lock?

---

## Comment 6 by yjuglaret@mozilla.com
*2023-06-15T15:57:02Z*

(Edit: The issue mentioned below would be related to bug 1687510 which I'll have to read in more detail.)

(Edit 2: More details about this issue in bug 1687510 comment 10. It is incorrect to say, like below, that the launcher process blocklist does not have stack walk suppressions, but there are issues with them during profiler startup.)

I think I identified an additional issue that could lead to a deadlock situation when using the Firefox Profiler, including in Release channel, when loading DLLs. We have two different code paths that hook `LdrLoadDll`: [the launcher process blocklist](https://searchfox.org/mozilla-central/source/browser/app/winlauncher/DllBlocklistInit.cpp#67-68), and [the fallback mozglue blocklist](https://searchfox.org/mozilla-central/source/toolkit/xre/dllservices/mozglue/WindowsDllBlocklist.cpp#720-721). The fallback mozglue blocklist is only rarely used (in code this is managed through [`eDllBlocklistInitFlagWasBootstrapped`](https://searchfox.org/mozilla-central/source/toolkit/xre/dllservices/mozglue/WindowsDllBlocklist.cpp#685)); mostly in the following cases:
- [ASAN or ARM64 builds](https://searchfox.org/mozilla-central/source/browser/app/winlauncher/DllBlocklistInit.cpp#28-46);
- launcher process failures, leading to starting without a launcher process;
- launcher process disabled through prefs.

Only [the fallback mozglue blocklist currently has stack walk suppressions when calling `LdrLoadDll`](https://searchfox.org/mozilla-central/source/toolkit/xre/dllservices/mozglue/WindowsDllBlocklist.cpp#563-568); [the launcher process blocklist does not](https://searchfox.org/mozilla-central/source/browser/app/winlauncher/freestanding/DllBlocklist.cpp#371-379). As explained by comment 4, this problem is an example of a failure of the assumption we have about our stack walk suppression strategy (we assume that we have guarded all paths, yet here this one is not guarded). It would not cause a deadlock if using the proposed lock-based strategy. I will fix this issue together with the proposed patch.

(I will address comment 5 in a future comment.)

---

## Comment 7 by yjuglaret@mozilla.com
*2023-06-20T06:58:22Z*

Created attachment 9339949
Bug 1836225 - Prevent stack walking deadlock on Windows aarch64. r=handyman,florian


On Windows aarch64 and x64 builds, stack walking relies on
RtlLookupFunctionEntry. This can lead to deadlock, which we avoid in x64
builds by adding stack walking suppressions. We must do the same in
aarch64 builds to avoid the same deadlock situation, but we are
missing some stack walk suppression paths. Let's fix that.

---

## Comment 8 by yjuglaret@mozilla.com
*2023-06-20T07:00:22Z*

Created attachment 9339950
Bug 1836225 - Prevent stack walking deadlock with background hang monitor. r=handyman,florian


InitializeWin64ProfilerHooks is called by the profiler to avoid deadlock
situations that can occur during stack walking. Actually, this is needed
not only for the profiler, but for any code that relies on stack
walking; and in particular the background hang monitor. So, let's move
this part outside of profiler code, and call it from the background
hang monitor.

Depends on D181435

---

## Comment 9 by yjuglaret@mozilla.com
*2023-06-20T07:00:26Z*

Created attachment 9339951
Bug 1836225 - Prevent stack walking deadlock with MOZ_PROFILER_STARTUP=1. r=handyman,florian


We currently fail to guarantee that OnEndDllLoad is called on the same
gLoaderObserver as OnBeginDllLoad. To ensure that, the
gLoaderObserverLock must be held before OnBeginDllLoad but released
only after OnEndDllLoad and no sooner. This prevents a race condition
where a call to LoaderPrivateAPIImp::SetObserver would come in between
the two and change gLoaderObserver.

This led to issues when using MOZ_PROFILER_STARTUP=1 where we would
have sStackWalkSuppressions reach (size_t)-1 instead of 0, later
resulting in deadlock or missing stacks. See bug 1687510 comment 10.

Depends on D181436

---

## Comment 10 by yjuglaret@mozilla.com
*2023-06-20T07:38:28Z*

I filed a separate bug 1839299 for the proposal for a new strategy to not mix it with bug fixing for the current strategy.

---

## Comment 11 by release-mgmt-account-bot@mozilla.tld
*2023-06-27T12:07:19Z*

The severity field is not set for this bug.
:gsvelto, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity.py).

---

## Comment 12 by pulsebot@bmo.tld
*2023-09-13T15:16:38Z*

Pushed by yjuglaret@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4516763913c8
Prevent stack walking deadlock on Windows aarch64. r=handyman,florian
https://hg.mozilla.org/integration/autoland/rev/eff9302b33da
Prevent stack walking deadlock with background hang monitor. r=handyman,florian
https://hg.mozilla.org/integration/autoland/rev/542d0e834a2e
Prevent stack walking deadlock with MOZ_PROFILER_STARTUP=1. r=handyman

---

## Comment 13 by csabou@mozilla.com
*2023-09-13T21:07:28Z*

https://hg.mozilla.org/mozilla-central/rev/4516763913c8
https://hg.mozilla.org/mozilla-central/rev/eff9302b33da
https://hg.mozilla.org/mozilla-central/rev/542d0e834a2e

---

## Comment 14 by yjuglaret@mozilla.com
*2023-09-14T08:04:37Z*

*** Bug 1788859 has been marked as a duplicate of this bug. ***

---
