# Comments for MOZILLA-1753612

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-02-04T10:58:44Z*

**Filed by:** abutkovits [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=366698345&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/TT2nwzPKRv2h-2PYfbm9sw/runs/1/artifacts/public/logs/live_backing.log

---
```
[task 2022-02-04T10:22:20.616Z] 10:22:20     INFO - TEST-START | gfx/layers/apz/test/mochitest/browser_test_animations_without_apz_sampler.js
[task 2022-02-04T10:22:23.443Z] 10:22:23     INFO - GECKO(5365) | waiting for paint...
[task 2022-02-04T10:22:25.883Z] 10:22:25     INFO - GECKO(5365) | ==================
[task 2022-02-04T10:22:25.884Z] 10:22:25     INFO - GECKO(5365) | WARNING: ThreadSanitizer: data race (pid=5365)
[task 2022-02-04T10:22:25.885Z] 10:22:25     INFO - GECKO(5365) |   Read of size 8 at 0x7b2c00068ca0 by thread T25:
[task 2022-02-04T10:22:25.889Z] 10:22:25     INFO - GECKO(5365) |     #0 mozilla::widget::WindowSurfaceProvider::CreateWindowSurface() /builds/worker/checkouts/gecko/widget/gtk/WindowSurfaceProvider.cpp:110:10 (libxul.so+0x51e5971)
[task 2022-02-04T10:22:25.890Z] 10:22:25     INFO - GECKO(5365) |     #1 mozilla::widget::WindowSurfaceProvider::StartRemoteDrawingInRegion(mozilla::gfx::IntRegionTyped<mozilla::LayoutDevicePixel> const&, mozilla::layers::BufferMode*) /builds/worker/checkouts/gecko/widget/gtk/WindowSurfaceProvider.cpp:145:22 (libxul.so+0x51e6142)
[task 2022-02-04T10:22:25.891Z] 10:22:25     INFO - GECKO(5365) |     #2 mozilla::widget::GtkCompositorWidget::StartRemoteDrawingInRegion(mozilla::gfx::IntRegionTyped<mozilla::LayoutDevicePixel> const&, mozilla::layers::BufferMode*) /builds/worker/checkouts/gecko/widget/gtk/GtkCompositorWidget.cpp:71:20 (libxul.so+0x51bf759)
[task 2022-02-04T10:22:25.891Z] 10:22:25     INFO - GECKO(5365) |     #3 mozilla::wr::RenderCompositorSWGL::AllocateMappedBuffer(mozilla::wr::Box2D<int, mozilla::wr::DevicePixel> const*, unsigned long) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderCompositorSWGL.cpp:73:18 (libxul.so+0x267f457)
[task 2022-02-04T10:22:25.892Z] 10:22:25     INFO - GECKO(5365) |     #4 mozilla::wr::RenderCompositorSWGL::StartCompositing(mozilla::wr::ColorF, mozilla::wr::Box2D<int, mozilla::wr::DevicePixel> const*, unsigned long, mozilla::wr::Box2D<int, mozilla::wr::DevicePixel> const*, unsigned long) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderCompositorSWGL.cpp:186:8 (libxul.so+0x268059e)
[task 2022-02-04T10:22:25.892Z] 10:22:25     INFO - GECKO(5365) |     #5 wr_compositor_start_compositing /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderCompositor.cpp:105:15 (libxul.so+0x26752d7)
[task 2022-02-04T10:22:25.893Z] 10:22:25     INFO - GECKO(5365) |     #6 _$LT$webrender_bindings..bindings..WrCompositor$u20$as$u20$webrender..composite..Compositor$GT$::start_compositing::h0b84dec5c7fc36d4 /builds/worker/checkouts/gecko/gfx/webrender_bindings/src/bindings.rs:1378:13 (libxul.so+0x92d7f75)
[task 2022-02-04T10:22:25.893Z] 10:22:25     INFO - GECKO(5365) |     #7 _$LT$webrender..compositor..sw_compositor..SwCompositor$u20$as$u20$webrender..composite..Compositor$GT$::start_compositing::h43304b84f7c2cbc9 /builds/worker/checkouts/gecko/gfx/wr/webrender/src/compositor/sw_compositor.rs:1414:9 (libxul.so+0x8f42d24)
[task 2022-02-04T10:22:25.894Z] 10:22:25     INFO - GECKO(5365) |     #8 webrender::renderer::_$LT$impl$u20$webrender..composite..CompositeState$GT$::composite_native::haba0036a2987a1a4 /builds/worker/checkouts/gecko/gfx/wr/webrender/src/renderer/mod.rs:6228:9 (libxul.so+0x926e44a)
[task 2022-02-04T10:22:25.894Z] 10:22:25     INFO - GECKO(5365) |     #9 webrender::renderer::Renderer::draw_frame::h66d39fe175f6ef19 /builds/worker/checkouts/gecko/gfx/wr/webrender/src/renderer/mod.rs:4623:17 (libxul.so+0x926e44a)
[task 2022-02-04T10:22:25.895Z] 10:22:25     INFO - GECKO(5365) |     #10 webrender::renderer::Renderer::render_impl::h82037440f435d333 /builds/worker/checkouts/gecko/gfx/wr/webrender/src/renderer/mod.rs:2002:17 (libxul.so+0x9252bd8)
[task 2022-02-04T10:22:25.895Z] 10:22:25     INFO - GECKO(5365) |     #11 webrender::renderer::Renderer::render::ha7c9e97629e8aa26 /builds/worker/checkouts/gecko/gfx/wr/webrender/src/renderer/mod.rs:1724:30 (libxul.so+0x92cedc3)
[task 2022-02-04T10:22:25.895Z] 10:22:25     INFO - GECKO(5365) |     #12 wr_renderer_render /builds/worker/checkouts/gecko/gfx/webrender_bindings/src/bindings.rs:625:11 (libxul.so+0x92cedc3)
[task 2022-02-04T10:22:25.896Z] 10:22:25     INFO - GECKO(5365) |     #13 mozilla::wr::RendererOGL::UpdateAndRender(mozilla::Maybe<mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> > const&, mozilla::Maybe<mozilla::wr::ImageFormat> const&, mozilla::Maybe<mozilla::Range<unsigned char> > const&, bool*, mozilla::wr::RendererStats*) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RendererOGL.cpp:185:8 (libxul.so+0x268a2ec)
[task 2022-02-04T10:22:25.897Z] 10:22:25     INFO - GECKO(5365) |     #14 mozilla::wr::RendererOGL::UpdateAndRender(mozilla::Maybe<mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> > const&, mozilla::Maybe<mozilla::wr::ImageFormat> const&, mozilla::Maybe<mozilla::Range<unsigned char> > const&, bool*, mozilla::wr::RendererStats*) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RendererOGL.cpp:185:8 (libxul.so+0x268a2ec)
[task 2022-02-04T10:22:25.898Z] 10:22:25     INFO - GECKO(5365) |     #15 mozilla::wr::RenderThread::UpdateAndRender(mozilla::wr::WrWindowId, mozilla::layers::BaseTransactionId<mozilla::VsyncIdType> const&, mozilla::TimeStamp const&, bool, mozilla::Maybe<mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> > const&, mozilla::Maybe<mozilla::wr::ImageFormat> const&, mozilla::Maybe<mozilla::Range<unsigned char> > const&, bool*) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderThread.cpp:530:31 (libxul.so+0x2689087)
[task 2022-02-04T10:22:25.898Z] 10:22:25     INFO - GECKO(5365) |     #16 mozilla::wr::RenderThread::HandleFrameOneDoc(mozilla::wr::WrWindowId, bool) /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderThread.cpp:382:3 (libxul.so+0x2688970)
[task 2022-02-04T10:22:25.899Z] 10:22:25     INFO - GECKO(5365) |     #17 applyImpl<mozilla::wr::RenderThread, void (mozilla::wr::RenderThread::*)(mozilla::wr::WrWindowId, bool), StoreCopyPassByConstLRef<mozilla::wr::WrWindowId>, StoreCopyPassByConstLRef<bool> , 0UL, 1UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1147:12 (libxul.so+0x26948da)
[task 2022-02-04T10:22:25.900Z] 10:22:25     INFO - GECKO(5365) |     #18 apply<mozilla::wr::RenderThread, void (mozilla::wr::RenderThread::*)(mozilla::wr::WrWindowId, bool)> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1153:12 (libxul.so+0x26948da)
[task 2022-02-04T10:22:25.900Z] 10:22:25     INFO - GECKO(5365) |     #19 mozilla::detail::RunnableMethodImpl<mozilla::wr::RenderThread*, void (mozilla::wr::RenderThread::*)(mozilla::wr::WrWindowId, bool), true, (mozilla::RunnableKind)0, mozilla::wr::WrWindowId, bool>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1200:13 (libxul.so+0x26948da)
[task 2022-02-04T10:22:25.901Z] 10:22:25     INFO - GECKO(5365) |     #20 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1189:16 (libxul.so+0xfadb23)
[task 2022-02-04T10:22:25.901Z] 10:22:25     INFO - GECKO(5365) |     #21 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb4542)
[task 2022-02-04T10:22:25.902Z] 10:22:25     INFO - GECKO(5365) |     #22 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:330:5 (libxul.so+0x1929f38)
[task 2022-02-04T10:22:25.903Z] 10:22:25     INFO - GECKO(5365) |     #23 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.903Z] 10:22:25     INFO - GECKO(5365) |     #24 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.904Z] 10:22:25     INFO - GECKO(5365) |     #25 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.904Z] 10:22:25     INFO - GECKO(5365) |     #26 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0xfa9c03)
[task 2022-02-04T10:22:25.905Z] 10:22:25     INFO - GECKO(5365) |     #27 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x44fad)
[task 2022-02-04T10:22:25.906Z] 10:22:25     INFO - GECKO(5365) |   Previous write of size 8 at 0x7b2c00068ca0 by main thread:
[task 2022-02-04T10:22:25.906Z] 10:22:25     INFO - GECKO(5365) |     #0 memset /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/../sanitizer_common/sanitizer_common_interceptors.inc:799:3 (firefox+0x62a8b)
[task 2022-02-04T10:22:25.907Z] 10:22:25     INFO - GECKO(5365) |     #1 mozilla::widget::WindowSurfaceProvider::CleanupResources() /builds/worker/checkouts/gecko/widget/gtk/WindowSurfaceProvider.cpp:87:11 (libxul.so+0x51e56b5)
[task 2022-02-04T10:22:25.908Z] 10:22:25     INFO - GECKO(5365) |     #2 DisableRendering /builds/worker/checkouts/gecko/widget/gtk/GtkCompositorWidget.cpp:159:13 (libxul.so+0x51bfcf9)
[task 2022-02-04T10:22:25.908Z] 10:22:25     INFO - GECKO(5365) |     #3 non-virtual thunk to mozilla::widget::GtkCompositorWidget::DisableRendering() /builds/worker/checkouts/gecko/widget/gtk/GtkCompositorWidget.cpp (libxul.so+0x51bfcf9)
[task 2022-02-04T10:22:25.910Z] 10:22:25     INFO - GECKO(5365) |     #4 nsWindow::DisableRenderingToWindow() /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:5251:32 (libxul.so+0x5177f62)
[task 2022-02-04T10:22:25.919Z] 10:22:25     INFO - GECKO(5365) |     #5 nsWindow::Destroy() /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:564:3 (libxul.so+0x5176fbd)
[task 2022-02-04T10:22:25.920Z] 10:22:25     INFO - GECKO(5365) |     #6 mozilla::AppWindow::Destroy() /builds/worker/checkouts/gecko/xpfe/appshell/AppWindow.cpp:653:14 (libxul.so+0x6c94fa1)
[task 2022-02-04T10:22:25.920Z] 10:22:25     INFO - GECKO(5365) |     #7 Destroy /builds/worker/checkouts/gecko/xpfe/appshell/nsChromeTreeOwner.cpp:255:22 (libxul.so+0x6caa404)
[task 2022-02-04T10:22:25.920Z] 10:22:25     INFO - GECKO(5365) |     #8 non-virtual thunk to nsChromeTreeOwner::Destroy() /builds/worker/checkouts/gecko/xpfe/appshell/nsChromeTreeOwner.cpp (libxul.so+0x6caa404)
[task 2022-02-04T10:22:25.921Z] 10:22:25     INFO - GECKO(5365) |     #9 nsGlobalWindowOuter::ReallyCloseWindow() /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowOuter.cpp:6340:19 (libxul.so+0x2882787)
[task 2022-02-04T10:22:25.921Z] 10:22:25     INFO - GECKO(5365) |     #10 nsCloseEvent::Run() /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowOuter.cpp:6141:16 (libxul.so+0x288814b)
[task 2022-02-04T10:22:25.922Z] 10:22:25     INFO - GECKO(5365) |     #11 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:467:16 (libxul.so+0xfbfad7)
[task 2022-02-04T10:22:25.922Z] 10:22:25     INFO - GECKO(5365) |     #12 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:770:26 (libxul.so+0xf9ae2d)
[task 2022-02-04T10:22:25.923Z] 10:22:25     INFO - GECKO(5365) |     #13 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:606:15 (libxul.so+0xf99506)
[task 2022-02-04T10:22:25.923Z] 10:22:25     INFO - GECKO(5365) |     #14 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:390:36 (libxul.so+0xf997e2)
[task 2022-02-04T10:22:25.923Z] 10:22:25     INFO - GECKO(5365) |     #15 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:124:37 (libxul.so+0xfc2ae7)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #16 mozilla::detail::RunnableFunction<mozilla::TaskController::InitializeInternal()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:531:5 (libxul.so+0xfc2ae7)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #17 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1195:16 (libxul.so+0xfad903)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #18 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb4542)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #19 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192932d)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #20 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.924Z] 10:22:25     INFO - GECKO(5365) |     #21 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.925Z] 10:22:25     INFO - GECKO(5365) |     #22 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:25.925Z] 10:22:25     INFO - GECKO(5365) |     #23 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x513b126)
[task 2022-02-04T10:22:25.925Z] 10:22:25     INFO - GECKO(5365) |     #24 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x709bb38)
[task 2022-02-04T10:22:25.926Z] 10:22:25     INFO - GECKO(5365) |     #25 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5719:22 (libxul.so+0x71b5918)
[task 2022-02-04T10:22:25.926Z] 10:22:25     INFO - GECKO(5365) |     #26 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5904:8 (libxul.so+0x71b6769)
[task 2022-02-04T10:22:25.927Z] 10:22:25     INFO - GECKO(5365) |     #27 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5963:21 (libxul.so+0x71b6d34)
[task 2022-02-04T10:22:25.927Z] 10:22:25     INFO - GECKO(5365) |     #28 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x71c16e2)
[task 2022-02-04T10:22:25.927Z] 10:22:25     INFO - GECKO(5365) |     #29 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf462)
[task 2022-02-04T10:22:25.928Z] 10:22:25     INFO - GECKO(5365) |     #30 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf462)
[task 2022-02-04T10:22:25.928Z] 10:22:25     INFO - GECKO(5365) |   Location is heap block of size 168 at 0x7b2c00068c20 allocated by main thread:
[task 2022-02-04T10:22:25.929Z] 10:22:25     INFO - GECKO(5365) |     #0 malloc /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:655:5 (firefox+0x57add)
[task 2022-02-04T10:22:25.929Z] 10:22:25     INFO - GECKO(5365) |     #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox+0xd12bb)
[task 2022-02-04T10:22:25.930Z] 10:22:25     INFO - GECKO(5365) |     #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x51cf3e8)
[task 2022-02-04T10:22:25.930Z] 10:22:25     INFO - GECKO(5365) |     #3 mozilla::widget::CompositorWidget::CreateLocal(mozilla::widget::CompositorWidgetInitData const&, mozilla::layers::CompositorOptions const&, nsIWidget*) /builds/worker/checkouts/gecko/widget/gtk/InProcessGtkCompositorWidget.cpp:26:12 (libxul.so+0x51cf3e8)
[task 2022-02-04T10:22:25.931Z] 10:22:25     INFO - GECKO(5365) |     #4 mozilla::layers::InProcessCompositorSession::Create(nsBaseWidget*, mozilla::layers::WebRenderLayerManager*, mozilla::layers::LayersId const&, mozilla::gfx::ScaleFactor<mozilla::CSSPixel, mozilla::LayoutDevicePixel>, mozilla::layers::CompositorOptions const&, bool, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&, unsigned int) /builds/worker/checkouts/gecko/gfx/ipc/InProcessCompositorSession.cpp:42:7 (libxul.so+0x26119a9)
[task 2022-02-04T10:22:25.931Z] 10:22:25     INFO - GECKO(5365) |     #5 mozilla::gfx::GPUProcessManager::CreateTopLevelCompositor(nsBaseWidget*, mozilla::layers::WebRenderLayerManager*, mozilla::gfx::ScaleFactor<mozilla::CSSPixel, mozilla::LayoutDevicePixel>, mozilla::layers::CompositorOptions const&, bool, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&, bool*) /builds/worker/checkouts/gecko/gfx/ipc/GPUProcessManager.cpp:874:15 (libxul.so+0x2610fce)
[task 2022-02-04T10:22:25.931Z] 10:22:25     INFO - GECKO(5365) |     #6 nsBaseWidget::CreateCompositorSession(int, int, mozilla::layers::CompositorOptions*) /builds/worker/checkouts/gecko/widget/nsBaseWidget.cpp:1245:31 (libxul.so+0x50ec79b)
[task 2022-02-04T10:22:25.932Z] 10:22:25     INFO - GECKO(5365) |     #7 nsBaseWidget::CreateCompositor(int, int) /builds/worker/checkouts/gecko/widget/nsBaseWidget.cpp:1304:7 (libxul.so+0x50ecac6)
[task 2022-02-04T10:22:25.932Z] 10:22:25     INFO - GECKO(5365) |     #8 nsBaseWidget::CreateCompositor() /builds/worker/checkouts/gecko/widget/nsBaseWidget.cpp:826:3 (libxul.so+0x50ea959)
[task 2022-02-04T10:22:25.933Z] 10:22:25     INFO - GECKO(5365) |     #9 nsBaseWidget::GetWindowRenderer() /builds/worker/checkouts/gecko/widget/nsBaseWidget.cpp:1370:7 (libxul.so+0x50ecfc2)
[task 2022-02-04T10:22:25.933Z] 10:22:25     INFO - GECKO(5365) |     #10 nsWindow::GetWindowRenderer() /builds/worker/checkouts/gecko/widget/gtk/nsWindow.cpp:8403:24 (libxul.so+0x51932da)
[task 2022-02-04T10:22:25.934Z] 10:22:25     INFO - GECKO(5365) |     #11 nsContentUtils::WindowRendererForContent(nsIContent const*) /builds/worker/checkouts/gecko/dom/base/nsContentUtils.cpp:6682:20 (libxul.so+0x27f5325)
[task 2022-02-04T10:22:25.934Z] 10:22:25     INFO - GECKO(5365) |     #12 mozilla::layers::AnimationInfo::EnumerateGenerationOnFrame(nsIFrame const*, nsIContent const*, mozilla::Array<DisplayItemType, 3ul> const&, mozilla::FunctionRef<bool (mozilla::Maybe<unsigned long> const&, DisplayItemType)>) /builds/worker/checkouts/gecko/gfx/layers/AnimationInfo.cpp:196:30 (libxul.so+0x2388430)
[task 2022-02-04T10:22:25.935Z] 10:22:25     INFO - GECKO(5365) |     #13 AddLayerChangesForAnimation /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:1890:3 (libxul.so+0x549d149)
[task 2022-02-04T10:22:25.935Z] 10:22:25     INFO - GECKO(5365) |     #14 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2843:5 (libxul.so+0x549d149)
[task 2022-02-04T10:22:25.936Z] 10:22:25     INFO - GECKO(5365) |     #15 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.936Z] 10:22:25     INFO - GECKO(5365) |     #16 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.937Z] 10:22:25     INFO - GECKO(5365) |     #17 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.938Z] 10:22:25     INFO - GECKO(5365) |     #18 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.939Z] 10:22:25     INFO - GECKO(5365) |     #19 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.939Z] 10:22:25     INFO - GECKO(5365) |     #20 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.940Z] 10:22:25     INFO - GECKO(5365) |     #21 mozilla::RestyleManager::ProcessPostTraversal(mozilla::dom::Element*, mozilla::ServoRestyleState&, mozilla::ServoPostTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:2863:32 (libxul.so+0x549d413)
[task 2022-02-04T10:22:25.941Z] 10:22:25     INFO - GECKO(5365) |     #22 mozilla::RestyleManager::DoProcessPendingRestyles(mozilla::ServoTraversalFlags) /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:3070:28 (libxul.so+0x549e44b)
[task 2022-02-04T10:22:25.942Z] 10:22:25     INFO - GECKO(5365) |     #23 ProcessPendingRestyles /builds/worker/checkouts/gecko/layout/base/RestyleManager.cpp:3177:3 (libxul.so+0x547eb0d)
[task 2022-02-04T10:22:25.942Z] 10:22:25     INFO - GECKO(5365) |     #24 mozilla::PresShell::DoFlushPendingNotifications(mozilla::ChangesToFlush) /builds/worker/checkouts/gecko/layout/base/PresShell.cpp:4258:39 (libxul.so+0x547eb0d)
[task 2022-02-04T10:22:25.943Z] 10:22:25     INFO - GECKO(5365) |     #25 FlushPendingNotifications /builds/worker/workspace/obj-build/dist/include/mozilla/PresShell.h:1448:5 (libxul.so+0x2965359)
[task 2022-02-04T10:22:25.943Z] 10:22:25     INFO - GECKO(5365) |     #26 mozilla::dom::Document::FlushPendingNotifications(mozilla::ChangesToFlush) /builds/worker/checkouts/gecko/dom/base/Document.cpp:10746:16 (libxul.so+0x2965359)
[task 2022-02-04T10:22:25.944Z] 10:22:25     INFO - GECKO(5365) |     #27 mozilla::dom::Document::FlushPendingNotifications(mozilla::FlushType) /builds/worker/checkouts/gecko/dom/base/Document.cpp:10667:3 (libxul.so+0x294af4c)
[task 2022-02-04T10:22:25.945Z] 10:22:25     INFO - GECKO(5365) |     #28 nsFrameLoader::TryRemoteBrowserInternal() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2594:10 (libxul.so+0x2ac6c8e)
[task 2022-02-04T10:22:25.945Z] 10:22:25     INFO - GECKO(5365) |     #29 TryRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2798:7 (libxul.so+0x2ab14a4)
[task 2022-02-04T10:22:25.946Z] 10:22:25     INFO - GECKO(5365) |     #30 EnsureRemoteBrowser /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:2560:28 (libxul.so+0x2ab14a4)
[task 2022-02-04T10:22:25.946Z] 10:22:25     INFO - GECKO(5365) |     #31 nsFrameLoader::GetBrowsingContext() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:3502:17 (libxul.so+0x2ab14a4)
[task 2022-02-04T10:22:25.947Z] 10:22:25     INFO - GECKO(5365) |     #32 nsFrameLoader::LoadContext() /builds/worker/checkouts/gecko/dom/base/nsFrameLoader.cpp:3496:20 (libxul.so+0x2acba75)
[task 2022-02-04T10:22:25.948Z] 10:22:25     INFO - GECKO(5365) |     #33 mozilla::dom::FrameLoader_Binding::get_loadContext(JSContext*, JS::Handle<JSObject*>, void*, JSJitGetterCallArgs) /builds/worker/workspace/obj-build/dom/bindings/FrameLoaderBinding.cpp:337:67 (libxul.so+0x38258de)
[task 2022-02-04T10:22:25.950Z] 10:22:25     INFO - GECKO(5365) |     #34 bool mozilla::dom::binding_detail::GenericGetter<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3188:13 (libxul.so+0x39d5363)
[task 2022-02-04T10:22:25.951Z] 10:22:25     INFO - GECKO(5365) |     #35 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:25.951Z] 10:22:25     INFO - GECKO(5365) |     #36 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:25.952Z] 10:22:25     INFO - GECKO(5365) |     #37 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:25.952Z] 10:22:25     INFO - GECKO(5365) |     #38 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:25.955Z] 10:22:25     INFO - GECKO(5365) |     #39 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:715:10 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:25.959Z] 10:22:25     INFO - GECKO(5365) |     #40 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1970:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.960Z] 10:22:25     INFO - GECKO(5365) |     #41 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1998:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.960Z] 10:22:25     INFO - GECKO(5365) |     #42 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2144:14 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.961Z] 10:22:25     INFO - GECKO(5365) |     #43 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2175:10 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.961Z] 10:22:25     INFO - GECKO(5365) |     #44 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:120:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.961Z] 10:22:25     INFO - GECKO(5365) |     #45 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:127:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.961Z] 10:22:25     INFO - GECKO(5365) |     #46 js::GetProperty(JSContext*, JS::Handle<JS::Value>, JS::Handle<js::PropertyName*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:4710:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.962Z] 10:22:25     INFO - GECKO(5365) |     #47 GetPropertyOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:208:10 (libxul.so+0x72e7d75)
[task 2022-02-04T10:22:25.962Z] 10:22:25     INFO - GECKO(5365) |     #48 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2973:12 (libxul.so+0x72e7d75)
[task 2022-02-04T10:22:25.962Z] 10:22:25     INFO - GECKO(5365) |     #49 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x72dee06)
[task 2022-02-04T10:22:25.962Z] 10:22:25     INFO - GECKO(5365) |     #50 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x72f5999)
[task 2022-02-04T10:22:25.963Z] 10:22:25     INFO - GECKO(5365) |     #51 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:25.963Z] 10:22:25     INFO - GECKO(5365) |     #52 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:25.963Z] 10:22:25     INFO - GECKO(5365) |     #53 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:715:10 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #54 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1970:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #55 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1998:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #56 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2144:14 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #57 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2175:10 (libxul.so+0x758be03)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #58 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:120:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #59 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:127:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #60 js::GetProperty(JSContext*, JS::Handle<JS::Value>, JS::Handle<js::PropertyName*>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:4710:10 (libxul.so+0x72fa40f)
[task 2022-02-04T10:22:25.964Z] 10:22:25     INFO - GECKO(5365) |     #61 GetPropertyOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:208:10 (libxul.so+0x72e7d75)
[task 2022-02-04T10:22:25.965Z] 10:22:25     INFO - GECKO(5365) |     #62 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:2973:12 (libxul.so+0x72e7d75)
[task 2022-02-04T10:22:25.965Z] 10:22:25     INFO - GECKO(5365) |     #63 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x72dee06)
[task 2022-02-04T10:22:25.965Z] 10:22:25     INFO - GECKO(5365) |     #64 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x72f5999)
[task 2022-02-04T10:22:25.966Z] 10:22:25     INFO - GECKO(5365) |     #65 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:25.966Z] 10:22:25     INFO - GECKO(5365) |     #66 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f692a)
[task 2022-02-04T10:22:25.966Z] 10:22:25     INFO - GECKO(5365) |     #67 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x7429658)
[task 2022-02-04T10:22:25.967Z] 10:22:25     INFO - GECKO(5365) |     #68 mozilla::dom::LifecycleConnectedCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/CustomElementRegistryBinding.cpp:503:8 (libxul.so+0x36399be)
[task 2022-02-04T10:22:25.967Z] 10:22:25     INFO - GECKO(5365) |     #69 void mozilla::dom::LifecycleConnectedCallback::Call<RefPtr<mozilla::dom::Element> >(RefPtr<mozilla::dom::Element> const&, mozilla::ErrorResult&, char const*, mozilla::dom::CallbackObject::ExceptionHandling, JS::Realm*) /builds/worker/workspace/obj-build/dist/include/mozilla/dom/CustomElementRegistryBinding.h:330:12 (libxul.so+0x28f5107)
[task 2022-02-04T10:22:25.968Z] 10:22:25     INFO - GECKO(5365) |     #70 Call<RefPtr<mozilla::dom::Element> > /builds/worker/workspace/obj-build/dist/include/mozilla/dom/CustomElementRegistryBinding.h:352:12 (libxul.so+0x28c6b03)
[task 2022-02-04T10:22:25.972Z] 10:22:25     INFO - GECKO(5365) |     #71 mozilla::dom::CustomElementCallback::Call() /builds/worker/checkouts/gecko/dom/base/CustomElementRegistry.cpp:203:13 (libxul.so+0x28c6b03)
[task 2022-02-04T10:22:25.972Z] 10:22:25     INFO - GECKO(5365) |     #72 mozilla::dom::CustomElementCallbackReaction::Invoke(mozilla::dom::Element*, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/base/CustomElementRegistry.cpp:114:29 (libxul.so+0x28e9c6f)
[task 2022-02-04T10:22:25.973Z] 10:22:25     INFO - GECKO(5365) |     #73 mozilla::dom::CustomElementReactionsStack::InvokeReactions(AutoTArray<RefPtr<mozilla::dom::Element>, 3ul>*, nsIGlobalObject*) /builds/worker/checkouts/gecko/dom/base/CustomElementRegistry.cpp:1521:19 (libxul.so+0x28ce776)
[task 2022-02-04T10:22:25.973Z] 10:22:25     INFO - GECKO(5365) |     #74 mozilla::dom::CustomElementReactionsStack::PopAndInvokeElementQueue() /builds/worker/checkouts/gecko/dom/base/CustomElementRegistry.cpp:1413:5 (libxul.so+0x28ce35e)
[task 2022-02-04T10:22:25.973Z] 10:22:25     INFO - GECKO(5365) |     #75 LeaveCEReactions /builds/worker/workspace/obj-build/dist/include/mozilla/dom/CustomElementRegistry.h:286:7 (libxul.so+0x221898c)
[task 2022-02-04T10:22:25.973Z] 10:22:25     INFO - GECKO(5365) |     #76 mozilla::dom::AutoCEReaction::~AutoCEReaction() /builds/worker/workspace/obj-build/dist/include/mozilla/dom/CustomElementRegistry.h:578:22 (libxul.so+0x221898c)
[task 2022-02-04T10:22:25.973Z] 10:22:25     INFO - GECKO(5365) |     #77 ~MaybeStorage /builds/worker/workspace/obj-build/dist/include/mozilla/Maybe.h:268:25 (libxul.so+0x2eac5aa)
[task 2022-02-04T10:22:25.974Z] 10:22:25     INFO - GECKO(5365) |     #78 mozilla::dom::Node_Binding::appendChild(JSContext*, JS::Handle<JSObject*>, void*, JSJitMethodCallArgs const&) /builds/worker/workspace/obj-build/dom/bindings/NodeBinding.cpp:1006:1 (libxul.so+0x2eac5aa)
[task 2022-02-04T10:22:25.974Z] 10:22:25     INFO - GECKO(5365) |     #79 bool mozilla::dom::binding_detail::GenericMethod<mozilla::dom::binding_detail::NormalThisPolicy, mozilla::dom::binding_detail::ThrowExceptions>(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:3306:13 (libxul.so+0x39d913e)
[task 2022-02-04T10:22:25.974Z] 10:22:25     INFO - GECKO(5365) |     #80 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:25.974Z] 10:22:25     INFO - GECKO(5365) |     #81 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:25.974Z] 10:22:25     INFO - GECKO(5365) |     #82 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:25.975Z] 10:22:25     INFO - GECKO(5365) |     #83 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:576:10 (libxul.so+0x72eb703)
[task 2022-02-04T10:22:25.975Z] 10:22:25     INFO - GECKO(5365) |     #84 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3309:16 (libxul.so+0x72eb703)
[task 2022-02-04T10:22:25.975Z] 10:22:25     INFO - GECKO(5365) |     #85 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x72dee06)
[task 2022-02-04T10:22:25.975Z] 10:22:25     INFO - GECKO(5365) |     #86 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x72f5999)
[task 2022-02-04T10:22:25.976Z] 10:22:25     INFO - GECKO(5365) |     #87 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:25.976Z] 10:22:25     INFO - GECKO(5365) |     #88 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f692a)
[task 2022-02-04T10:22:25.983Z] 10:22:25     INFO - GECKO(5365) |     #89 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x7429658)
[task 2022-02-04T10:22:25.983Z] 10:22:25     INFO - GECKO(5365) |     #90 mozilla::dom::EventListener::HandleEvent(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::Event&, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/EventListenerBinding.cpp:62:8 (libxul.so+0x378be91)
[task 2022-02-04T10:22:25.983Z] 10:22:25     INFO - GECKO(5365) |     #91 HandleEvent<mozilla::dom::EventTarget *> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/EventListenerBinding.h:65:12 (libxul.so+0x3e83ac9)
[task 2022-02-04T10:22:25.984Z] 10:22:25     INFO - GECKO(5365) |     #92 mozilla::EventListenerManager::HandleEventSubType(mozilla::EventListenerManager::Listener*, mozilla::dom::Event*, mozilla::dom::EventTarget*) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1308:43 (libxul.so+0x3e83ac9)
[task 2022-02-04T10:22:25.984Z] 10:22:25     INFO - GECKO(5365) |     #93 mozilla::EventListenerManager::HandleEventInternal(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1505:17 (libxul.so+0x3e845e7)
[task 2022-02-04T10:22:25.984Z] 10:22:25     INFO - GECKO(5365) |     #94 HandleEvent /builds/worker/checkouts/gecko/dom/events/EventListenerManager.h:395:5 (libxul.so+0x3e7a68e)
[task 2022-02-04T10:22:25.984Z] 10:22:25     INFO - GECKO(5365) |     #95 mozilla::EventTargetChainItem::HandleEvent(mozilla::EventChainPostVisitor&, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:348:17 (libxul.so+0x3e7a68e)
[task 2022-02-04T10:22:25.985Z] 10:22:25     INFO - GECKO(5365) |     #96 mozilla::EventTargetChainItem::HandleEventTargetChain(nsTArray<mozilla::EventTargetChainItem>&, mozilla::EventChainPostVisitor&, mozilla::EventDispatchingCallback*, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:586:14 (libxul.so+0x3e79cc3)
[task 2022-02-04T10:22:25.986Z] 10:22:25     INFO - GECKO(5365) |     #97 mozilla::EventDispatcher::Dispatch(nsISupports*, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsEventStatus*, mozilla::EventDispatchingCallback*, nsTArray<mozilla::dom::EventTarget*>*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:1085:11 (libxul.so+0x3e7c7d5)
[task 2022-02-04T10:22:25.987Z] 10:22:25     INFO - GECKO(5365) |     #98 mozilla::EventDispatcher::DispatchDOMEvent(nsISupports*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsPresContext*, nsEventStatus*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp (libxul.so+0x3e7f260)
[task 2022-02-04T10:22:25.988Z] 10:22:25     INFO - GECKO(5365) |     #99 nsINode::DispatchEvent(mozilla::dom::Event&, mozilla::dom::CallerType, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/base/nsINode.cpp:1355:17 (libxul.so+0x2ae6188)
[task 2022-02-04T10:22:25.988Z] 10:22:25     INFO - GECKO(5365) |     #100 nsContentUtils::DispatchEvent(mozilla::dom::Document*, nsISupports*, nsTSubstring<char16_t> const&, mozilla::CanBubble, mozilla::Cancelable, mozilla::Composed, mozilla::Trusted, bool*, mozilla::ChromeOnlyDispatch) /builds/worker/checkouts/gecko/dom/base/nsContentUtils.cpp:4314:28 (libxul.so+0x27eafe5)
[task 2022-02-04T10:22:25.989Z] 10:22:25     INFO - GECKO(5365) |     #101 nsContentUtils::DispatchTrustedEvent(mozilla::dom::Document*, nsISupports*, nsTSubstring<char16_t> const&, mozilla::CanBubble, mozilla::Cancelable, mozilla::Composed, bool*) /builds/worker/checkouts/gecko/dom/base/nsContentUtils.cpp:4284:10 (libxul.so+0x27eaedc)
[task 2022-02-04T10:22:25.990Z] 10:22:25     INFO - GECKO(5365) |     #102 mozilla::dom::Document::DispatchContentLoadedEvents() /builds/worker/checkouts/gecko/dom/base/Document.cpp:7891:3 (libxul.so+0x29579da)
[task 2022-02-04T10:22:25.990Z] 10:22:25     INFO - GECKO(5365) |     #103 mozilla::dom::Document::UnblockDOMContentLoaded() /builds/worker/checkouts/gecko/dom/base/Document.cpp:8096:5 (libxul.so+0x295886c)
[task 2022-02-04T10:22:25.991Z] 10:22:25     INFO - GECKO(5365) |     #104 mozilla::dom::Document::EndLoad() /builds/worker/checkouts/gecko/dom/base/Document.cpp:8049:3 (libxul.so+0x2958591)
[task 2022-02-04T10:22:25.992Z] 10:22:25     INFO - GECKO(5365) |     #105 mozilla::dom::PrototypeDocumentContentSink::DoneWalking() /builds/worker/checkouts/gecko/dom/prototype/PrototypeDocumentContentSink.cpp:688:14 (libxul.so+0x4aedc33)
[task 2022-02-04T10:22:25.993Z] 10:22:25     INFO - GECKO(5365) |     #106 MaybeDoneWalking /builds/worker/checkouts/gecko/dom/prototype/PrototypeDocumentContentSink.cpp:645:10 (libxul.so+0x4aeda48)
[task 2022-02-04T10:22:25.993Z] 10:22:25     INFO - GECKO(5365) |     #107 InitialTranslationCompleted /builds/worker/checkouts/gecko/dom/prototype/PrototypeDocumentContentSink.cpp:632:3 (libxul.so+0x4aeda48)
[task 2022-02-04T10:22:25.994Z] 10:22:25     INFO - GECKO(5365) |     #108 non-virtual thunk to mozilla::dom::PrototypeDocumentContentSink::InitialTranslationCompleted() /builds/worker/checkouts/gecko/dom/prototype/PrototypeDocumentContentSink.cpp (libxul.so+0x4aeda48)
[task 2022-02-04T10:22:25.996Z] 10:22:25     INFO - GECKO(5365) |     #109 mozilla::dom::DocumentL10n::InitialTranslationCompleted(bool) /builds/worker/checkouts/gecko/dom/l10n/DocumentL10n.cpp:323:19 (libxul.so+0x50d0ec3)
[task 2022-02-04T10:22:25.996Z] 10:22:25     INFO - GECKO(5365) |     #110 L10nReadyHandler::ResolvedCallback(JSContext*, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/l10n/DocumentL10n.cpp:74:20 (libxul.so+0x50d6e64)
[task 2022-02-04T10:22:25.997Z] 10:22:25     INFO - GECKO(5365) |     #111 mozilla::dom::(anonymous namespace)::PromiseNativeHandlerShim::ResolvedCallback(JSContext*, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/promise/Promise.cpp:387:12 (libxul.so+0x4db52bd)
[task 2022-02-04T10:22:25.998Z] 10:22:25     INFO - GECKO(5365) |     #112 mozilla::dom::NativeHandlerCallback(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/promise/Promise.cpp (libxul.so+0x4db57d3)
[task 2022-02-04T10:22:25.998Z] 10:22:25     INFO - GECKO(5365) |     #113 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:25.999Z] 10:22:25     INFO - GECKO(5365) |     #114 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:26.000Z] 10:22:26     INFO - GECKO(5365) |     #115 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:26.001Z] 10:22:26     INFO - GECKO(5365) |     #116 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f692a)
[task 2022-02-04T10:22:26.001Z] 10:22:26     INFO - GECKO(5365) |     #117 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.h:106:10 (libxul.so+0x75053a7)
[task 2022-02-04T10:22:26.002Z] 10:22:26     INFO - GECKO(5365) |     #118 PromiseReactionJob(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/builtin/Promise.cpp:2067:10 (libxul.so+0x75053a7)
[task 2022-02-04T10:22:26.002Z] 10:22:26     INFO - GECKO(5365) |     #119 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:26.003Z] 10:22:26     INFO - GECKO(5365) |     #120 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:26.003Z] 10:22:26     INFO - GECKO(5365) |     #121 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:26.004Z] 10:22:26     INFO - GECKO(5365) |     #122 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f692a)
[task 2022-02-04T10:22:26.004Z] 10:22:26     INFO - GECKO(5365) |     #123 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:117:10 (libxul.so+0x7429658)
[task 2022-02-04T10:22:26.005Z] 10:22:26     INFO - GECKO(5365) |     #124 mozilla::dom::PromiseJobCallback::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/PromiseBinding.cpp:35:8 (libxul.so+0x2f7b2ee)
[task 2022-02-04T10:22:26.005Z] 10:22:26     INFO - GECKO(5365) |     #125 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:89:12 (libxul.so+0xeaaf0e)
[task 2022-02-04T10:22:26.006Z] 10:22:26     INFO - GECKO(5365) |     #126 Call /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PromiseBinding.h:102:12 (libxul.so+0xeaaf0e)
[task 2022-02-04T10:22:26.006Z] 10:22:26     INFO - GECKO(5365) |     #127 mozilla::PromiseJobRunnable::Run(mozilla::AutoSlowOperation&) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:213:18 (libxul.so+0xeaaf0e)
[task 2022-02-04T10:22:26.007Z] 10:22:26     INFO - GECKO(5365) |     #128 mozilla::CycleCollectedJSContext::PerformMicroTaskCheckPoint(bool) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:674:17 (libxul.so+0xe987f4)
[task 2022-02-04T10:22:26.007Z] 10:22:26     INFO - GECKO(5365) |     #129 mozilla::CycleCollectedJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:463:3 (libxul.so+0xe99187)
[task 2022-02-04T10:22:26.008Z] 10:22:26     INFO - GECKO(5365) |     #130 XPCJSContext::AfterProcessTask(unsigned int) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1486:28 (libxul.so+0x1f881bf)
[task 2022-02-04T10:22:26.008Z] 10:22:26     INFO - GECKO(5365) |     #131 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1232:24 (libxul.so+0xfade2a)
[task 2022-02-04T10:22:26.009Z] 10:22:26     INFO - GECKO(5365) |     #132 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:467:10 (libxul.so+0xfb4542)
[task 2022-02-04T10:22:26.010Z] 10:22:26     INFO - GECKO(5365) |     #133 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x192932d)
[task 2022-02-04T10:22:26.010Z] 10:22:26     INFO - GECKO(5365) |     #134 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:331:10 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:26.011Z] 10:22:26     INFO - GECKO(5365) |     #135 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:324:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:26.011Z] 10:22:26     INFO - GECKO(5365) |     #136 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:306:3 (libxul.so+0x18a703c)
[task 2022-02-04T10:22:26.012Z] 10:22:26     INFO - GECKO(5365) |     #137 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x513b126)
[task 2022-02-04T10:22:26.012Z] 10:22:26     INFO - GECKO(5365) |     #138 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:295:30 (libxul.so+0x709bb38)
[task 2022-02-04T10:22:26.013Z] 10:22:26     INFO - GECKO(5365) |     #139 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5719:22 (libxul.so+0x71b5918)
[task 2022-02-04T10:22:26.013Z] 10:22:26     INFO - GECKO(5365) |     #140 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5904:8 (libxul.so+0x71b6769)
[task 2022-02-04T10:22:26.014Z] 10:22:26     INFO - GECKO(5365) |     #141 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5963:21 (libxul.so+0x71b6d34)
[task 2022-02-04T10:22:26.014Z] 10:22:26     INFO - GECKO(5365) |     #142 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x71c16e2)
[task 2022-02-04T10:22:26.015Z] 10:22:26     INFO - GECKO(5365) |     #143 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf462)
[task 2022-02-04T10:22:26.015Z] 10:22:26     INFO - GECKO(5365) |     #144 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf462)
[task 2022-02-04T10:22:26.016Z] 10:22:26     INFO - GECKO(5365) |   Thread T25 'Renderer' (tid=5405, running) created by main thread at:
[task 2022-02-04T10:22:26.016Z] 10:22:26     INFO - GECKO(5365) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:977:3 (firefox+0x5916d)
[task 2022-02-04T10:22:26.017Z] 10:22:26     INFO - GECKO(5365) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c1a5)
[task 2022-02-04T10:22:26.017Z] 10:22:26     INFO - GECKO(5365) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30cf5)
[task 2022-02-04T10:22:26.018Z] 10:22:26     INFO - GECKO(5365) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:627:18 (libxul.so+0xfab265)
[task 2022-02-04T10:22:26.018Z] 10:22:26     INFO - GECKO(5365) |     #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, unsigned int, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:581:12 (libxul.so+0xfb36b8)
[task 2022-02-04T10:22:26.019Z] 10:22:26     INFO - GECKO(5365) |     #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:163:57 (libxul.so+0xfbb474)
[task 2022-02-04T10:22:26.020Z] 10:22:26     INFO - GECKO(5365) |     #6 NS_NewNamedThread<9UL> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:74:10 (libxul.so+0x26857d8)
[task 2022-02-04T10:22:26.020Z] 10:22:26     INFO - GECKO(5365) |     #7 mozilla::wr::RenderThread::Start() /builds/worker/checkouts/gecko/gfx/webrender_bindings/RenderThread.cpp:93:17 (libxul.so+0x26857d8)
[task 2022-02-04T10:22:26.021Z] 10:22:26     INFO - GECKO(5365) |     #8 InitLayersIPC /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:1290:7 (libxul.so+0x25556d8)
[task 2022-02-04T10:22:26.021Z] 10:22:26     INFO - GECKO(5365) |     #9 gfxPlatform::Init() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:959:3 (libxul.so+0x25556d8)
[task 2022-02-04T10:22:26.022Z] 10:22:26     INFO - GECKO(5365) |     #10 gfxPlatform::GetPlatform() /builds/worker/checkouts/gecko/gfx/thebes/gfxPlatform.cpp:465:5 (libxul.so+0x25545d0)
[task 2022-02-04T10:22:26.022Z] 10:22:26     INFO - GECKO(5365) |     #11 mozilla::widget::GfxInfoBase::GetContentBackend(nsTSubstring<char16_t>&) /builds/worker/checkouts/gecko/widget/GfxInfoBase.cpp:1822:25 (libxul.so+0x510af57)
[task 2022-02-04T10:22:26.023Z] 10:22:26     INFO - GECKO(5365) |     #12 NS_InvokeByIndex /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:101 (libxul.so+0xfdb765)
[task 2022-02-04T10:22:26.023Z] 10:22:26     INFO - GECKO(5365) |     #13 GetAttribute /builds/worker/checkouts/gecko/js/xpconnect/src/xpcprivate.h:1476:12 (libxul.so+0x1fc08db)
[task 2022-02-04T10:22:26.024Z] 10:22:26     INFO - GECKO(5365) |     #14 XPC_WN_GetterSetter(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedNativeJSOps.cpp:963:10 (libxul.so+0x1fc08db)
[task 2022-02-04T10:22:26.024Z] 10:22:26     INFO - GECKO(5365) |     #15 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:425:13 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:26.025Z] 10:22:26     INFO - GECKO(5365) |     #16 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:512:12 (libxul.so+0x72f5812)
[task 2022-02-04T10:22:26.025Z] 10:22:26     INFO - GECKO(5365) |     #17 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:26.026Z] 10:22:26     INFO - GECKO(5365) |     #18 Call /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:26.026Z] 10:22:26     INFO - GECKO(5365) |     #19 js::CallGetter(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:715:10 (libxul.so+0x72f7915)
[task 2022-02-04T10:22:26.027Z] 10:22:26     INFO - GECKO(5365) |     #20 CallGetter /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1970:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:26.028Z] 10:22:26     INFO - GECKO(5365) |     #21 GetExistingProperty<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:1998:12 (libxul.so+0x758be03)
[task 2022-02-04T10:22:26.029Z] 10:22:26     INFO - GECKO(5365) |     #22 NativeGetPropertyInline<js::CanGC> /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2144:14 (libxul.so+0x758be03)
[task 2022-02-04T10:22:26.029Z] 10:22:26     INFO - GECKO(5365) |     #23 js::NativeGetProperty(JSContext*, JS::Handle<js::NativeObject*>, JS::Handle<JS::Value>, JS::Handle<JS::PropertyKey>, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/NativeObject.cpp:2175:10 (libxul.so+0x758be03)
[task 2022-02-04T10:22:26.029Z] 10:22:26     INFO - GECKO(5365) |     #24 GetProperty /builds/worker/checkouts/gecko/js/src/vm/ObjectOperations-inl.h:120:10 (libxul.so+0x72e9ffc)
[task 2022-02-04T10:22:26.030Z] 10:22:26     INFO - GECKO(5365) |     #25 GetObjectElementOperation /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:416:10 (libxul.so+0x72e9ffc)
[task 2022-02-04T10:22:26.030Z] 10:22:26     INFO - GECKO(5365) |     #26 GetElementOperationWithStackIndex /builds/worker/checkouts/gecko/js/src/vm/Interpreter-inl.h:513:10 (libxul.so+0x72e9ffc)
[task 2022-02-04T10:22:26.031Z] 10:22:26     INFO - GECKO(5365) |     #27 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3108:12 (libxul.so+0x72e9ffc)
[task 2022-02-04T10:22:26.031Z] 10:22:26     INFO - GECKO(5365) |     #28 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:394:13 (libxul.so+0x72dee06)
[task 2022-02-04T10:22:26.032Z] 10:22:26     INFO - GECKO(5365) |     #29 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:544:13 (libxul.so+0x72f5999)
[task 2022-02-04T10:22:26.032Z] 10:22:26     INFO - GECKO(5365) |     #30 InternalCall(JSContext*, js::AnyInvokeArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:572:10 (libxul.so+0x72f684e)
[task 2022-02-04T10:22:26.033Z] 10:22:26     INFO - GECKO(5365) |     #31 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:589:8 (libxul.so+0x72f692a)
[task 2022-02-04T10:22:26.033Z] 10:22:26     INFO - GECKO(5365) |     #32 JS_CallFunctionValue(JSContext*, JS::Handle<JSObject*>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:53:10 (libxul.so+0x7428b71)
[task 2022-02-04T10:22:26.034Z] 10:22:26     INFO - GECKO(5365) |     #33 nsXPCWrappedJS::CallMethod(unsigned short, nsXPTMethodInfo const*, nsXPTCMiniVariant*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCWrappedJSClass.cpp:973:17 (libxul.so+0x1fb731a)
[task 2022-02-04T10:22:26.034Z] 10:22:26     INFO - GECKO(5365) |     #34 PrepareAndDispatch /builds/worker/checkouts/gecko/xpcom/reflect/xptcall/md/unix/xptcstubs_x86_64_linux.cpp:115:37 (libxul.so+0xfdc763)
[task 2022-02-04T10:22:26.035Z] 10:22:26     INFO - GECKO(5365) |     #35 SharedStub xptcstubs_x86_64_linux.cpp (libxul.so+0xfdbaa2)
[task 2022-02-04T10:22:26.035Z] 10:22:26     INFO - GECKO(5365) |     #36 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:973:11 (libxul.so+0x71c71be)
[task 2022-02-04T10:22:26.036Z] 10:22:26     INFO - GECKO(5365) |     #37 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5454:18 (libxul.so+0x71b5219)
[task 2022-02-04T10:22:26.036Z] 10:22:26     INFO - GECKO(5365) |     #38 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5904:8 (libxul.so+0x71b6769)
[task 2022-02-04T10:22:26.037Z] 10:22:26     INFO - GECKO(5365) |     #39 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5963:21 (libxul.so+0x71b6d34)
[task 2022-02-04T10:22:26.037Z] 10:22:26     INFO - GECKO(5365) |     #40 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x71c16e2)
[task 2022-02-04T10:22:26.038Z] 10:22:26     INFO - GECKO(5365) |     #41 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:225:22 (firefox+0xcf462)
[task 2022-02-04T10:22:26.038Z] 10:22:26     INFO - GECKO(5365) |     #42 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:395:16 (firefox+0xcf462)
[task 2022-02-04T10:22:26.039Z] 10:22:26     INFO - GECKO(5365) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/widget/gtk/WindowSurfaceProvider.cpp:110:10 in mozilla::widget::WindowSurfaceProvider::CreateWindowSurface()
[task 2022-02-04T10:22:26.039Z] 10:22:26     INFO - GECKO(5365) | ==================
[task 2022-02-04T10:22:26.040Z] 10:22:26     INFO - GECKO(5365) | Exiting due to channel error.
[task 2022-02-04T10:22:26.040Z] 10:22:26     INFO - GECKO(5365) | Exiting due to channel error.
[task 2022-02-04T10:22:26.041Z] 10:22:26     INFO - GECKO(5365) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=8.95997) Exiting due to channel error.
[task 2022-02-04T10:22:26.041Z] 10:22:26     INFO - GECKO(5365) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=11.6482) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=3.81942) Exiting due to channel error.
[task 2022-02-04T10:22:26.042Z] 10:22:26     INFO - GECKO(5365) | Exiting due to channel error.
[task 2022-02-04T10:22:26.042Z] 10:22:26     INFO - GECKO(5365) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=20.2432) Exiting due to channel error.
[task 2022-02-04T10:22:26.043Z] 10:22:26     INFO - GECKO(5365) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=19.3455) Exiting due to channel error.
[task 2022-02-04T10:22:27.003Z] 10:22:27     INFO - GECKO(5365) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=6.63889) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=9.05007)
[task 2022-02-04T10:22:27.004Z] 10:22:27     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2022-02-04T10:22:27.004Z] 10:22:27     INFO - Buffered messages logged at 10:22:20
[task 2022-02-04T10:22:27.005Z] 10:22:27     INFO - Entering test bound 
[task 2022-02-04T10:22:27.005Z] 10:22:27     INFO - Extension loaded
[task 2022-02-04T10:22:27.006Z] 10:22:27     INFO - Buffered messages logged at 10:22:22
[task 2022-02-04T10:22:27.007Z] 10:22:27     INFO - TEST-PASS | gfx/layers/apz/test/mochitest/browser_test_animations_without_apz_sampler.js | Expect widget not to be overflowed - true == true - 
[task 2022-02-04T10:22:27.007Z] 10:22:27     INFO - Buffered messages logged at 10:22:23
[task 2022-02-04T10:22:27.008Z] 10:22:27     INFO - Console message: [JavaScript Warning: "This page is in Quirks Mode. Page layout may be impacted. For Standards Mode use “<!DOCTYPE html>”." {file: "moz-extension://dcf4c410-b5e4-4a79-919d-041054cb767b/popup.html" line: 0}]
[task 2022-02-04T10:22:27.008Z] 10:22:27     INFO - TEST-PASS | gfx/layers/apz/test/mochitest/browser_test_animations_without_apz_sampler.js | browserAction popup has been closed - 
[task 2022-02-04T10:22:27.009Z] 10:22:27     INFO - Buffered messages finished
[task 2022-02-04T10:22:27.009Z] 10:22:27    ERROR - TEST-UNEXPECTED-FAIL | gfx/layers/apz/test/mochitest/browser_test_animations_without_apz_sampler.js | application terminated with exit code -6
[task 2022-02-04T10:22:27.010Z] 10:22:27     INFO - runtests.py | Application ran for: 0:00:28.983009
[task 2022-02-04T10:22:27.010Z] 10:22:27     INFO - zombiecheck | Reading PID log: /tmp/tmpafaaspk9pidlog
[task 2022-02-04T10:22:27.010Z] 10:22:27     INFO - ==> process 5365 launched child process 5381
[task 2022-02-04T10:22:27.011Z] 10:22:27     INFO - ==> process 5365 launched child process 5439
[task 2022-02-04T10:22:27.011Z] 10:22:27     INFO - ==> process 5365 launched child process 5458
[task 2022-02-04T10:22:27.012Z] 10:22:27     INFO - ==> process 5365 launched child process 5514
[task 2022-02-04T10:22:27.012Z] 10:22:27     INFO - ==> process 5365 launched child process 5536
[task 2022-02-04T10:22:27.012Z] 10:22:27     INFO - ==> process 5365 launched child process 5540
[task 2022-02-04T10:22:27.013Z] 10:22:27     INFO - ==> process 5365 launched child process 5584
[task 2022-02-04T10:22:27.013Z] 10:22:27     INFO - ==> process 5365 launched child process 5613
[task 2022-02-04T10:22:27.014Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5536
[task 2022-02-04T10:22:27.014Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5540
[task 2022-02-04T10:22:27.014Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5381
[task 2022-02-04T10:22:27.015Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5514
[task 2022-02-04T10:22:27.015Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5613
[task 2022-02-04T10:22:27.015Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5584
[task 2022-02-04T10:22:27.016Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5458
[task 2022-02-04T10:22:27.016Z] 10:22:27     INFO - zombiecheck | Checking for orphan process with PID: 5439
[task 2022-02-04T10:22:27.017Z] 10:22:27     INFO - Stopping web server
[task 2022-02-04T10:22:27.030Z] 10:22:27     INFO - Server shut down.
[task 2022-02-04T10:22:27.051Z] 10:22:27     INFO - Web server killed.
```

---

## Comment 1 by botond@mozilla.com
*2022-02-04T19:04:29Z*

The race is in GTK widget code: the field `WindowSurfaceProvider::mXWindow` is being read by the WebRender renderer thread in `WindowSurfaceProvider::CreateWindowSurface()`, and written (cleared) by the main thread in `WindowSurfaceProvider::CleanupResources()`.

---

## Comment 2 by stransky@redhat.com
*2022-02-04T19:17:48Z*

Will look at it.

---

## Comment 3 by stransky@redhat.com
*2022-02-14T20:02:40Z*

Okay, looks like we need to use the mutex after all.

---

## Comment 4 by stransky@redhat.com
*2022-02-14T20:19:25Z*

Created attachment 9263819
Bug 1753612 [Linux] Sychronize access to WindowSurfaceProvider r?lsalzman

---

## Comment 5 by stransky@redhat.com
*2022-02-14T20:22:48Z*

try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=775100735883396bf279ba9108a20ce610758dee

---

## Comment 6 by stransky@redhat.com
*2022-02-14T21:31:38Z*

try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=3d9fe4790c012ad904f4a2e39e410669dca5cf06

---

## Comment 7 by stransky@redhat.com
*2022-02-15T08:49:02Z*

Comment on attachment 9263819
Bug 1753612 [Linux] Sychronize access to WindowSurfaceProvider r?lsalzman

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: hardly, it's not easily exploitable.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: 
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: 
* **How likely is this patch to cause regressions; how much testing does it need?**: Added mutex may introduce regression in SW-RW rendering when a window is closed (the bug happens when we're rendering to a window which is hiding).

---

## Comment 8 by tom@mozilla.com
*2022-02-15T21:30:15Z*

Comment on attachment 9263819
Bug 1753612 [Linux] Sychronize access to WindowSurfaceProvider r?lsalzman

Approved to land and request uplift

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2022-02-18T09:11:53Z*

[Linux] Sychronize access to WindowSurfaceProvider r=lsalzman
https://hg.mozilla.org/integration/autoland/rev/3eec0fc28bd504d3c44f803222bff5acb4118eda
https://hg.mozilla.org/mozilla-central/rev/3eec0fc28bd5

---

## Comment 10 by ryanvm@gmail.com
*2022-02-22T20:09:57Z*

Please nominate this for Beta approval when you get a chance. That said, how affected is ESR91 here? The patch doesn't graft cleanly at all.

---

## Comment 11 by stransky@redhat.com
*2022-02-23T06:49:36Z*

ESR91 is not affected.

---

## Comment 12 by stransky@redhat.com
*2022-02-23T06:51:53Z*

Comment on attachment 9263819
Bug 1753612 [Linux] Sychronize access to WindowSurfaceProvider r?lsalzman

### Beta/Release Uplift Approval Request
* **User impact if declined**: Potential race conditions when we paint to hidden window. That means we can crash when we paint to a window which is closed.
* **Is this code covered by automated tests?**: No
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Medium
* **Why is the change risky/not risky? (and alternatives if risky)**: Adding lock to painting code may have some side effects.
* **String changes made/needed**:

---

## Comment 13 by pascalc@gmail.com
*2022-02-23T07:23:31Z*

Comment on attachment 9263819
Bug 1753612 [Linux] Sychronize access to WindowSurfaceProvider r?lsalzman

Approved for 98 beta 9, last beta, thanks.

---

## Comment 14 by pascalc@gmail.com
*2022-02-23T07:25:26Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/2383ea8a4bd0

---
