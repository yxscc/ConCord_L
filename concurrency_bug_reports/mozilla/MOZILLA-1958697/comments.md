# Comments for MOZILLA-1958697

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-04-06T12:25:15Z*

**Filed by:** sstanca [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=502602187&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/evjolTLUSwunrZFxj69afw/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2025-04-06T11:34:49.310Z] 11:34:49     INFO - TEST-OK | accessible/tests/browser/e10s/browser_caching_relations.js | took 50830ms
[task 2025-04-06T11:34:49.402Z] 11:34:49     INFO - checking window state
[task 2025-04-06T11:34:49.475Z] 11:34:49     INFO - TEST-START | accessible/tests/browser/e10s/browser_caching_relations_002.js
[task 2025-04-06T11:34:49.946Z] 11:34:49     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:50.765Z] 11:34:50     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:51.890Z] 11:34:51     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:53.147Z] 11:34:53     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:54.273Z] 11:34:54     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:55.072Z] 11:34:55     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:56.307Z] 11:34:56     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:57.656Z] 11:34:57     INFO - GECKO(1968) | must wait for focus in content
[task 2025-04-06T11:34:59.507Z] 11:34:59     INFO - GECKO(1968) | ==================
[task 2025-04-06T11:34:59.508Z] 11:34:59     INFO - GECKO(1968) | WARNING: ThreadSanitizer: data race (pid=2103)
[task 2025-04-06T11:34:59.508Z] 11:34:59     INFO - GECKO(1968) |   Read of size 4 at 0x00af5b100028 by thread T18 (mutexes: write M0):
[task 2025-04-06T11:34:59.509Z] 11:34:59     INFO - GECKO(1968) |     #0 isFull /builds/worker/checkouts/gecko/js/src/gc/Heap.h:526:37 (libxul.so+0xa282b0e) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.510Z] 11:34:59     INFO - GECKO(1968) |     #1 hasAvailableArenas /builds/worker/checkouts/gecko/js/src/gc/Heap.h:525:45 (libxul.so+0xa282b0e)
[task 2025-04-06T11:34:59.510Z] 11:34:59     INFO - GECKO(1968) |     #2 js::gc::GCRuntime::decommitFreeArenas(bool const&, js::AutoLockGC&) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:2208:17 (libxul.so+0xa282b0e)
[task 2025-04-06T11:34:59.511Z] 11:34:59     INFO - GECKO(1968) |     #3 js::gc::BackgroundDecommitTask::run(js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:2138:13 (libxul.so+0xa2824f4) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.512Z] 11:34:59     INFO - GECKO(1968) |     #4 js::GCParallelTask::runTask(JS::GCContext*, js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:218:3 (libxul.so+0xa297857) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.512Z] 11:34:59     INFO - GECKO(1968) |     #5 js::GCParallelTask::runHelperThreadTask(js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:200:3 (libxul.so+0xa297b37) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.512Z] 11:34:59     INFO - GECKO(1968) |     #6 js::GlobalHelperThreadState::runTaskLocked(JS::HelperThreadTask*, js::AutoLockHelperThreadState&) /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:668:11 (libxul.so+0x9cec608) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.512Z] 11:34:59     INFO - GECKO(1968) |     #7 runOneTask /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:624:3 (libxul.so+0x9cec4ca) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #8 JS::RunHelperThreadTask(JS::HelperThreadTask*) /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:613:23 (libxul.so+0x9cec4ca)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #9 HelperThreadTaskHandler::Run() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1129:5 (libxul.so+0x42ce35f) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #10 RunTask /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:228:71 (libxul.so+0x36836c9) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #11 mozilla::TaskController::RunPoolThread(mozilla::PoolThread*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:433:23 (libxul.so+0x36836c9)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #12 mozilla::ThreadFuncPoolThread(void*) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:319:26 (libxul.so+0x3683488) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #13 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:191:3 (libnspr4.so+0x4b0c8) (BuildId: 20a724f4467e9ba83963766671bab7e99efeac9e)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |   Previous write of size 8 at 0x00af5b100028 by main thread:
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #0 js::gc::ArenaChunk::updateCurrentChunkAfterAlloc(js::gc::GCRuntime*) /builds/worker/checkouts/gecko/js/src/gc/Heap.cpp:464:21 (libxul.so+0xa299585) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #1 js::gc::ArenaChunk::allocateArena(js::gc::GCRuntime*, JS::Zone*, js::gc::AllocKind) /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:518:3 (libxul.so+0xa25b65b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #2 allocateArena /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:486:25 (libxul.so+0xa25ab6e) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #3 js::gc::ArenaLists::refillFreeListAndAllocate(js::gc::AllocKind, js::gc::ShouldCheckThresholds, js::gc::StallAndRetry) /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:415:15 (libxul.so+0xa25ab6e)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #4 refillFreeList /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:349:23 (libxul.so+0xa25a436) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #5 AllocTenuredCellUnchecked<(js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:193:11 (libxul.so+0xa25a436)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #6 void* js::gc::CellAllocator::AllocTenuredCell<(js::AllowGC)1>(JSContext*, js::gc::AllocKind) /builds/worker/checkouts/gecko/js/src/gc/Allocator.cpp:144:10 (libxul.so+0xa25a436)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #7 AllocNurseryOrTenuredCell<(JS::TraceKind)0, (js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/gc/Allocator-inl.h:203:10 (libxul.so+0x9d2ca19) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #8 NewObject<js::NativeObject, (js::AllowGC)1> /builds/worker/checkouts/gecko/js/src/gc/Allocator-inl.h:94:16 (libxul.so+0x9d2ca19)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #9 NewCell<js::NativeObject, (js::AllowGC)1, js::gc::AllocKind &, js::gc::Heap &, const JSClass *&> /builds/worker/checkouts/gecko/js/src/gc/Allocator-inl.h:35:12 (libxul.so+0x9d2ca19)
[task 2025-04-06T11:34:59.521Z] 11:34:59     INFO - GECKO(1968) |     #10 newCell<js::NativeObject, (js::AllowGC)1, js::gc::AllocKind &, js::gc::Heap &, const JSClass *&> /builds/worker/checkouts/gecko/js/src/vm/JSContext-inl.h:359:10 (libxul.so+0x9d2ca19)
[task 2025-04-06T11:34:59.522Z] 11:34:59     INFO - GECKO(1968) |     #11 JSFunction::create(JSContext*, js::gc::AllocKind, js::gc::Heap, JS::Handle<js::SharedShape*>) /builds/worker/checkouts/gecko/js/src/vm/JSFunction-inl.h:63:28 (libxul.so+0x9d2ca19)
[task 2025-04-06T11:34:59.524Z] 11:34:59     INFO - GECKO(1968) |     #12 js::NewFunctionWithProto(JSContext*, bool (*)(JSContext*, unsigned int, JS::Value*), unsigned int, js::FunctionFlags, JS::Handle<JSObject*>, JS::Handle<JSAtom*>, JS::Handle<JSObject*>, js::gc::AllocKind, js::NewObjectKind) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:1799:21 (libxul.so+0x9d2c6d3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.524Z] 11:34:59     INFO - GECKO(1968) |     #13 JS::NewFunctionFromSpec(JSContext*, JSFunctionSpec const*, JS::Handle<JS::PropertyKey>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp (libxul.so+0x9feae8d) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.524Z] 11:34:59     INFO - GECKO(1968) |     #14 DefineFunctionFromSpec /builds/worker/checkouts/gecko/js/src/vm/JSObject.cpp:2277:21 (libxul.so+0x9d61413) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.524Z] 11:34:59     INFO - GECKO(1968) |     #15 js::DefineFunctions(JSContext*, JS::Handle<JSObject*>, JSFunctionSpec const*) /builds/worker/checkouts/gecko/js/src/vm/JSObject.cpp:2289:10 (libxul.so+0x9d61413)
[task 2025-04-06T11:34:59.525Z] 11:34:59     INFO - GECKO(1968) |     #16 JS_DefineFunctions(JSContext*, JS::Handle<JSObject*>, JSFunctionSpec const*) /builds/worker/checkouts/gecko/js/src/vm/PropertyAndElement.cpp:954:10 (libxul.so+0x9df6eca) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.526Z] 11:34:59     INFO - GECKO(1968) |     #17 Define /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:720:10 (libxul.so+0x66adc4a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.526Z] 11:34:59     INFO - GECKO(1968) |     #18 DefinePrefable<const JSFunctionSpec> /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:739:12 (libxul.so+0x66adc4a)
[task 2025-04-06T11:34:59.526Z] 11:34:59     INFO - GECKO(1968) |     #19 mozilla::dom::DefineProperties(JSContext*, JS::Handle<JSObject*>, mozilla::dom::NativePropertiesN<7> const*, mozilla::dom::NativePropertiesN<7> const*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:1069:10 (libxul.so+0x66adc4a)
[task 2025-04-06T11:34:59.526Z] 11:34:59     INFO - GECKO(1968) |     #20 CreateInterfacePrototypeObject /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:1030:9 (libxul.so+0x66ae33d) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.529Z] 11:34:59     INFO - GECKO(1968) |     #21 mozilla::dom::binding_detail::CreateInterfaceObjects(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSObject*>, mozilla::dom::DOMIfaceAndProtoJSClass const*, JS::Heap<JSObject*>*, JS::Handle<JSObject*>, mozilla::dom::DOMInterfaceInfo const*, unsigned int, bool, mozilla::Span<mozilla::dom::LegacyFactoryFunction const, 18446744073709551615ul> const&, JS::Heap<JSObject*>*, mozilla::dom::NativePropertiesN<7> const*, mozilla::dom::NativePropertiesN<7> const*, char const*, bool, char const* const*, bool, char const* const*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:1151:13 (libxul.so+0x66ae33d)
[task 2025-04-06T11:34:59.529Z] 11:34:59     INFO - GECKO(1968) |     #22 CreateInterfaceObjects<0UL> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/BindingUtils.h:819:10 (libxul.so+0x5ac54d2) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.529Z] 11:34:59     INFO - GECKO(1968) |     #23 mozilla::dom::EventCounts_Binding::CreateInterfaceObjects(JSContext*, JS::Handle<JSObject*>, mozilla::dom::ProtoAndIfaceCache&, mozilla::dom::DefineInterfaceProperty) /builds/worker/workspace/obj-build/dom/bindings/./PerformanceEventTimingBinding.cpp:969:3 (libxul.so+0x5ac54d2)
[task 2025-04-06T11:34:59.529Z] 11:34:59     INFO - GECKO(1968) |     #24 mozilla::dom::GetPerInterfaceObjectHandle(JSContext*, unsigned long, void (*)(JSContext*, JS::Handle<JSObject*>, mozilla::dom::ProtoAndIfaceCache&, mozilla::dom::DefineInterfaceProperty), mozilla::dom::DefineInterfaceProperty) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:4251:5 (libxul.so+0x66b83d5) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.529Z] 11:34:59     INFO - GECKO(1968) |     #25 GetProtoObjectHandle /builds/worker/workspace/obj-build/dom/bindings/./PerformanceEventTimingBinding.cpp:1016:10 (libxul.so+0x5ac4b18) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.531Z] 11:34:59     INFO - GECKO(1968) |     #26 mozilla::dom::EventCounts_Binding::Wrap(JSContext*, mozilla::dom::EventCounts*, nsWrapperCache*, JS::Handle<JSObject*>, JS::MutableHandle<JSObject*>) /builds/worker/workspace/obj-build/dom/bindings/./PerformanceEventTimingBinding.cpp:910:42 (libxul.so+0x5ac4b18)
[task 2025-04-06T11:34:59.531Z] 11:34:59     INFO - GECKO(1968) |     #27 Wrap<mozilla::dom::EventCounts> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/PerformanceEventTimingBinding.h:53:12 (libxul.so+0x872c4f6) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.531Z] 11:34:59     INFO - GECKO(1968) |     #28 mozilla::dom::EventCounts::WrapObject(JSContext*, JS::Handle<JSObject*>) /builds/worker/checkouts/gecko/dom/performance/EventCounts.cpp:77:10 (libxul.so+0x872c4f6)
[task 2025-04-06T11:34:59.531Z] 11:34:59     INFO - GECKO(1968) |     #29 DoGetOrCreateDOMReflector<mozilla::dom::EventCounts, (mozilla::dom::binding_detail::GetOrCreateReflectorWrapBehavior)0> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/BindingUtils.h:1314:18 (libxul.so+0x5ac3f14) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.533Z] 11:34:59     INFO - GECKO(1968) |     #30 GetOrCreateDOMReflector<mozilla::dom::EventCounts> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/BindingUtils.h:1380:10 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.533Z] 11:34:59     INFO - GECKO(1968) |     #31 GetOrCreate /builds/worker/workspace/obj-build/dist/include/mozilla/dom/BindingUtils.h:1989:12 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.534Z] 11:34:59     INFO - GECKO(1968) |     #32 GetOrCreateDOMReflector<mozilla::dom::EventCounts> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/BindingUtils.h:1997:10 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.534Z] 11:34:59     INFO - GECKO(1968) |     #33 ToJSValue<mozilla::dom::EventCounts> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/ToJSValue.h:143:10 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.534Z] 11:34:59     INFO - GECKO(1968) |     #34 ToJSValue<mozilla::dom::EventCounts *> /builds/worker/workspace/obj-build/dist/include/mozilla/dom/ToJSValue.h:352:10 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.534Z] 11:34:59     INFO - GECKO(1968) |     #35 mozilla::dom::EventCounts_Binding::MaplikeHelpers::Set(mozilla::dom::EventCounts*, nsTSubstring<char16_t> const&, unsigned long, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/./PerformanceEventTimingBinding.cpp:212:7 (libxul.so+0x5ac3f14)
[task 2025-04-06T11:34:59.534Z] 11:34:59     INFO - GECKO(1968) |     #36 mozilla::dom::EventCounts::EventCounts(nsISupports*) /builds/worker/checkouts/gecko/dom/performance/EventCounts.cpp:60:5 (libxul.so+0x872c3de) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.536Z] 11:34:59     INFO - GECKO(1968) |     #37 mozilla::dom::PerformanceMainThread::PerformanceMainThread(nsPIDOMWindowInner*, nsDOMNavigationTiming*, nsITimedChannel*) /builds/worker/checkouts/gecko/dom/performance/PerformanceMainThread.cpp:110:24 (libxul.so+0x873bb31) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.537Z] 11:34:59     INFO - GECKO(1968) |     #38 mozilla::dom::Performance::CreateForMainThread(nsPIDOMWindowInner*, nsIPrincipal*, nsDOMNavigationTiming*, nsITimedChannel*) /builds/worker/checkouts/gecko/dom/performance/Performance.cpp:76:11 (libxul.so+0x8730178) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.537Z] 11:34:59     INFO - GECKO(1968) |     #39 nsPIDOMWindowInner::CreatePerformanceObjectIfNeeded() /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:2502:20 (libxul.so+0x536dd87) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.537Z] 11:34:59     INFO - GECKO(1968) |     #40 nsPIDOMWindowInner::GetPerformance() /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:2484:3 (libxul.so+0x5361325) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.537Z] 11:34:59     INFO - GECKO(1968) |     #41 mozilla::dom::Window_Binding::get_performance(JSContext*, JS::Handle<JSObject*>, void*, JSJitGetterCallArgs) /builds/worker/workspace/obj-build/dom/bindings/./WindowBinding.cpp:5314:78 (libxul.so+0x612249b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.537Z] 11:34:59     INFO - GECKO(1968) |     #42 mozilla::dom::Window_Binding::ClearCachedPerformanceValue(JSContext*, nsGlobalWindowInner*) /builds/worker/workspace/obj-build/dom/bindings/./WindowBinding.cpp:21942:8 (libxul.so+0x6122225) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.538Z] 11:34:59     INFO - GECKO(1968) |     #43 ClearDocumentDependentSlots /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:7350:8 (libxul.so+0x536aeea) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.540Z] 11:34:59     INFO - GECKO(1968) |     #44 nsGlobalWindowInner::InitDocumentDependentState(JSContext*) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowInner.cpp:1843:3 (libxul.so+0x536aeea)
[task 2025-04-06T11:34:59.540Z] 11:34:59     INFO - GECKO(1968) |     #45 nsGlobalWindowOuter::SetNewDocument(mozilla::dom::Document*, nsISupports*, bool, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowOuter.cpp:2442:23 (libxul.so+0x5397a29) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.540Z] 11:34:59     INFO - GECKO(1968) |     #46 non-virtual thunk to nsGlobalWindowOuter::SetNewDocument(mozilla::dom::Document*, nsISupports*, bool, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/dom/base/nsGlobalWindowOuter.cpp (libxul.so+0x5398a66) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.540Z] 11:34:59     INFO - GECKO(1968) |     #47 nsDocumentViewer::InitInternal(nsIWidget*, nsISupports*, mozilla::dom::WindowGlobalChild*, mozilla::gfx::IntRectTyped<mozilla::LayoutDevicePixel> const&, bool, bool, bool) /builds/worker/checkouts/gecko/layout/base/nsDocumentViewer.cpp:899:22 (libxul.so+0x8ec2c19) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.540Z] 11:34:59     INFO - GECKO(1968) |     #48 nsDocumentViewer::Init(nsIWidget*, mozilla::gfx::IntRectTyped<mozilla::LayoutDevicePixel> const&, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/layout/base/nsDocumentViewer.cpp:680:10 (libxul.so+0x8ec275a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.541Z] 11:34:59     INFO - GECKO(1968) |     #49 nsDocShell::SetupNewViewer(nsIDocumentViewer*, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:7994:7 (libxul.so+0x9355d3c) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.543Z] 11:34:59     INFO - GECKO(1968) |     #50 nsDocShell::Embed(nsIDocumentViewer*, mozilla::dom::WindowGlobalChild*, bool, bool, nsIRequest*, nsIURI*) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:5500:17 (libxul.so+0x93551ad) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.543Z] 11:34:59     INFO - GECKO(1968) |     #51 nsDocShell::CreateAboutBlankDocumentViewer(nsIPrincipal*, nsIPrincipal*, nsIContentSecurityPolicy*, nsIURI*, bool, mozilla::Maybe<nsILoadInfo::CrossOriginEmbedderPolicy> const&, bool, bool, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:6592:14 (libxul.so+0x935abde) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.543Z] 11:34:59     INFO - GECKO(1968) |     #52 nsDocShell::CreateDocumentViewerForActor(mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:6638:17 (libxul.so+0x935b47f) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.543Z] 11:34:59     INFO - GECKO(1968) |     #53 nsWebBrowser::Create(nsIWebBrowserChrome*, nsIWidget*, mozilla::dom::BrowsingContext*, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/toolkit/components/browser/nsWebBrowser.cpp:159:15 (libxul.so+0x970e06b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.543Z] 11:34:59     INFO - GECKO(1968) |     #54 mozilla::dom::BrowserChild::Init(mozIDOMWindowProxy*, mozilla::dom::WindowGlobalChild*) /builds/worker/checkouts/gecko/dom/ipc/BrowserChild.cpp:399:17 (libxul.so+0x82b73f1) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.544Z] 11:34:59     INFO - GECKO(1968) |     #55 mozilla::dom::ContentChild::RecvConstructBrowser(mozilla::ipc::ManagedEndpoint<mozilla::dom::PBrowserChild>&&, mozilla::ipc::ManagedEndpoint<mozilla::dom::PWindowGlobalChild>&&, mozilla::dom::IdType<mozilla::dom::BrowserParent> const&, mozilla::dom::IPCTabContext const&, mozilla::dom::WindowGlobalInit const&, unsigned int const&, mozilla::dom::IdType<mozilla::dom::ContentParent> const&, bool const&, bool const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:1873:7 (libxul.so+0x82969f1) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.544Z] 11:34:59     INFO - GECKO(1968) |     #56 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:8954:80 (libxul.so+0x83edd10) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.545Z] 11:34:59     INFO - GECKO(1968) |     #57 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1789:25 (libxul.so+0x41a40ed) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.546Z] 11:34:59     INFO - GECKO(1968) |     #58 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1716:9 (libxul.so+0x41a2bcd) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.546Z] 11:34:59     INFO - GECKO(1968) |     #59 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1507:3 (libxul.so+0x41a31d3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.546Z] 11:34:59     INFO - GECKO(1968) |     #60 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1607:14 (libxul.so+0x41a38e7) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.546Z] 11:34:59     INFO - GECKO(1968) |     #61 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:703:16 (libxul.so+0x368c6a2) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.547Z] 11:34:59     INFO - GECKO(1968) |     #62 RunTask /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:228:71 (libxul.so+0x3686697) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.548Z] 11:34:59     INFO - GECKO(1968) |     #63 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1252:20 (libxul.so+0x3686697)
[task 2025-04-06T11:34:59.548Z] 11:34:59     INFO - GECKO(1968) |     #64 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1075:15 (libxul.so+0x3685276) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.549Z] 11:34:59     INFO - GECKO(1968) |     #65 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:639:36 (libxul.so+0x36855af) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.549Z] 11:34:59     INFO - GECKO(1968) |     #66 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:336:37 (libxul.so+0x368efc7) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.549Z] 11:34:59     INFO - GECKO(1968) |     #67 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x368efc7)
[task 2025-04-06T11:34:59.551Z] 11:34:59     INFO - GECKO(1968) |     #68 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0x36a1cc3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.551Z] 11:34:59     INFO - GECKO(1968) |     #69 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x36a7f14) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.551Z] 11:34:59     INFO - GECKO(1968) |     #70 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x41a85f3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.551Z] 11:34:59     INFO - GECKO(1968) |     #71 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:267:30 (libxul.so+0x41a8ceb) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.551Z] 11:34:59     INFO - GECKO(1968) |     #72 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4129d38) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.552Z] 11:34:59     INFO - GECKO(1968) |     #73 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.552Z] 11:34:59     INFO - GECKO(1968) |     #74 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.553Z] 11:34:59     INFO - GECKO(1968) |     #75 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8a059f3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.553Z] 11:34:59     INFO - GECKO(1968) |     #76 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:539:33 (libxul.so+0x8b1114a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.554Z] 11:34:59     INFO - GECKO(1968) |     #77 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:646:20 (libxul.so+0x9a4cd5f) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.554Z] 11:34:59     INFO - GECKO(1968) |     #78 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x41a8c9a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.555Z] 11:34:59     INFO - GECKO(1968) |     #79 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4129d38) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.555Z] 11:34:59     INFO - GECKO(1968) |     #80 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.556Z] 11:34:59     INFO - GECKO(1968) |     #81 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.556Z] 11:34:59     INFO - GECKO(1968) |     #82 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:584:34 (libxul.so+0x9a4bea8) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.557Z] 11:34:59     INFO - GECKO(1968) |     #83 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:64:12 (libxul.so+0x9a566b2) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.558Z] 11:34:59     INFO - GECKO(1968) |     #84 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:397:22 (firefox-bin+0x14d07d) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.558Z] 11:34:59     INFO - GECKO(1968) |   Mutex M0 (0x72b40000ba90) created at:
[task 2025-04-06T11:34:59.559Z] 11:34:59     INFO - GECKO(1968) |     #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1327:3 (firefox-bin+0xcb433) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.559Z] 11:34:59     INFO - GECKO(1968) |     #1 mozilla::detail::MutexImpl::MutexImpl() /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:76:3 (firefox-bin+0x1cb3f2) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.566Z] 11:34:59     INFO - GECKO(1968) |     #2 MutexImpl /builds/worker/checkouts/gecko/js/src/threading/Mutex.h:39:3 (libxul.so+0xa27b08b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.566Z] 11:34:59     INFO - GECKO(1968) |     #3 Mutex /builds/worker/checkouts/gecko/js/src/threading/Mutex.h:75:12 (libxul.so+0xa27b08b)
[task 2025-04-06T11:34:59.567Z] 11:34:59     INFO - GECKO(1968) |     #4 js::gc::GCRuntime::GCRuntime(JSRuntime*) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:491:7 (libxul.so+0xa27b08b)
[task 2025-04-06T11:34:59.568Z] 11:34:59     INFO - GECKO(1968) |     #5 JSRuntime::JSRuntime(JSRuntime*) /builds/worker/checkouts/gecko/js/src/vm/Runtime.cpp:125:7 (libxul.so+0x9e0a345) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.569Z] 11:34:59     INFO - GECKO(1968) |     #6 js_new<JSRuntime, JSRuntime *&> /builds/worker/workspace/obj-build/dist/include/js/Utility.h:546:1 (libxul.so+0x9d22128) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.569Z] 11:34:59     INFO - GECKO(1968) |     #7 js::NewContext(unsigned int, JSRuntime*) /builds/worker/checkouts/gecko/js/src/vm/JSContext.cpp:172:24 (libxul.so+0x9d22128)
[task 2025-04-06T11:34:59.570Z] 11:34:59     INFO - GECKO(1968) |     #8 JS_NewContext(unsigned int, JSRuntime*) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:407:10 (libxul.so+0x9fe3b63) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.570Z] 11:34:59     INFO - GECKO(1968) |     #9 mozilla::CycleCollectedJSContext::Initialize(JSRuntime*, unsigned int) /builds/worker/checkouts/gecko/xpcom/base/CycleCollectedJSContext.cpp:128:16 (libxul.so+0x358b84b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.571Z] 11:34:59     INFO - GECKO(1968) |     #10 XPCJSContext::Initialize() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1213:32 (libxul.so+0x42b479c) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.571Z] 11:34:59     INFO - GECKO(1968) |     #11 XPCJSContext::NewXPCJSContext() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1436:23 (libxul.so+0x42b5967) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.572Z] 11:34:59     INFO - GECKO(1968) |     #12 InitJSContext /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:93:25 (libxul.so+0x42f9943) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.572Z] 11:34:59     INFO - GECKO(1968) |     #13 xpc::InitializeJSContext() /builds/worker/checkouts/gecko/js/xpconnect/src/nsXPConnect.cpp:108:35 (libxul.so+0x42f9943)
[task 2025-04-06T11:34:59.573Z] 11:34:59     INFO - GECKO(1968) |     #14 NS_InitXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:520:5 (libxul.so+0x36d9043) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.573Z] 11:34:59     INFO - GECKO(1968) |     #15 mozilla::dom::ContentProcess::InfallibleInit(int, char**) /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:159:8 (libxul.so+0x8311b04) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.574Z] 11:34:59     INFO - GECKO(1968) |     #16 mozilla::dom::ContentProcess::Init(int, char**) /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:66:3 (libxul.so+0x8311232) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.575Z] 11:34:59     INFO - GECKO(1968) |     #17 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:555:21 (libxul.so+0x9a4be8d) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.575Z] 11:34:59     INFO - GECKO(1968) |     #18 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:64:12 (libxul.so+0x9a566b2) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.576Z] 11:34:59     INFO - GECKO(1968) |     #19 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:397:22 (firefox-bin+0x14d07d) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.576Z] 11:34:59     INFO - GECKO(1968) |   Thread T18 'TaskCon~ller #0' (tid=2246, running) created by main thread at:
[task 2025-04-06T11:34:59.577Z] 11:34:59     INFO - GECKO(1968) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc9a61) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.577Z] 11:34:59     INFO - GECKO(1968) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:429:10 (libnspr4.so+0x423ce) (BuildId: 20a724f4467e9ba83963766671bab7e99efeac9e)
[task 2025-04-06T11:34:59.578Z] 11:34:59     INFO - GECKO(1968) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:496:10 (libnspr4.so+0x376d4) (BuildId: 20a724f4467e9ba83963766671bab7e99efeac9e)
[task 2025-04-06T11:34:59.578Z] 11:34:59     INFO - GECKO(1968) |     #3 mozilla::TaskController::InitializeThreadPool() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:348:9 (libxul.so+0x3684113) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.579Z] 11:34:59     INFO - GECKO(1968) |     #4 mozilla::TaskController::AddTask(already_AddRefed<mozilla::Task>&&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:489:7 (libxul.so+0x36848ee) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.579Z] 11:34:59     INFO - GECKO(1968) |     #5 DispatchOffThreadTask(JS::HelperThreadTask*) /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSContext.cpp:1146:26 (libxul.so+0x42b54bc) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.580Z] 11:34:59     INFO - GECKO(1968) |     #6 js::AutoHelperTaskQueue::dispatchQueuedTasks() /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.cpp:695:5 (libxul.so+0x9cec8ff) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.581Z] 11:34:59     INFO - GECKO(1968) |     #7 ~AutoHelperTaskQueue /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.h:78:28 (libxul.so+0xa2877d5) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.581Z] 11:34:59     INFO - GECKO(1968) |     #8 ~AutoLockHelperThreadState /builds/worker/checkouts/gecko/js/src/vm/HelperThreads.h:92:16 (libxul.so+0xa2877d5)
[task 2025-04-06T11:34:59.582Z] 11:34:59     INFO - GECKO(1968) |     #9 start /builds/worker/checkouts/gecko/js/src/gc/GCParallelTask.cpp:67:1 (libxul.so+0xa2877d5)
[task 2025-04-06T11:34:59.582Z] 11:34:59     INFO - GECKO(1968) |     #10 js::gc::GCRuntime::beginPreparePhase(JS::GCReason, js::gc::AutoGCSession&) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:2840:16 (libxul.so+0xa2877d5)
[task 2025-04-06T11:34:59.583Z] 11:34:59     INFO - GECKO(1968) |     #11 js::gc::GCRuntime::incrementalSlice(JS::SliceBudget&, JS::GCReason, bool) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:3891:12 (libxul.so+0xa28edac) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.583Z] 11:34:59     INFO - GECKO(1968) |     #12 js::gc::GCRuntime::gcCycle(bool, JS::SliceBudget const&, JS::GCReason) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4545:3 (libxul.so+0xa29177f) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.584Z] 11:34:59     INFO - GECKO(1968) |     #13 js::gc::GCRuntime::collect(bool, JS::SliceBudget const&, JS::GCReason) /builds/worker/checkouts/gecko/js/src/gc/GC.cpp:4734:9 (libxul.so+0xa292504) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.584Z] 11:34:59     INFO - GECKO(1968) |     #14 startGC /builds/worker/checkouts/gecko/js/src/gc/GC.cpp (libxul.so+0xa294d5b) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.585Z] 11:34:59     INFO - GECKO(1968) |     #15 JS::StartIncrementalGC(JSContext*, JS::GCOptions, JS::GCReason, JS::SliceBudget const&) /builds/worker/checkouts/gecko/js/src/gc/GCAPI.cpp:310:21 (libxul.so+0xa294d5b)
[task 2025-04-06T11:34:59.585Z] 11:34:59     INFO - GECKO(1968) |     #16 GarbageCollectImpl(JS::GCReason, nsJSContext::IsShrinking, JS::SliceBudget const&) /builds/worker/checkouts/gecko/dom/base/nsJSEnvironment.cpp:921:5 (libxul.so+0x5660ce8) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.586Z] 11:34:59     INFO - GECKO(1968) |     #17 nsJSContext::RunIncrementalGCSlice(JS::GCReason, nsJSContext::IsShrinking, JS::SliceBudget&) /builds/worker/checkouts/gecko/dom/base/nsJSEnvironment.cpp:938:3 (libxul.so+0x5660ea3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.586Z] 11:34:59     INFO - GECKO(1968) |     #18 mozilla::CCGCScheduler::GCRunnerFiredDoGC(mozilla::TimeStamp, mozilla::GCRunnerStep const&) /builds/worker/checkouts/gecko/dom/base/CCGCScheduler.cpp:371:3 (libxul.so+0x53d278d) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.587Z] 11:34:59     INFO - GECKO(1968) |     #19 mozilla::CCGCScheduler::GCRunnerFired(mozilla::TimeStamp) /builds/worker/checkouts/gecko/dom/base/CCGCScheduler.cpp:330:10 (libxul.so+0x53d231a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.587Z] 11:34:59     INFO - GECKO(1968) |     #20 operator() /builds/worker/checkouts/gecko/dom/base/CCGCScheduler.cpp:583:44 (libxul.so+0x53dd1a1) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.588Z] 11:34:59     INFO - GECKO(1968) |     #21 std::_Function_handler<bool (mozilla::TimeStamp), mozilla::CCGCScheduler::EnsureGCRunner(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator>)::$_0>::_M_invoke(std::_Any_data const&, mozilla::TimeStamp&&) /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:282:9 (libxul.so+0x53dd1a1)
[task 2025-04-06T11:34:59.589Z] 11:34:59     INFO - GECKO(1968) |     #22 operator() /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/std_function.h:687:14 (libxul.so+0x367cbe3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.589Z] 11:34:59     INFO - GECKO(1968) |     #23 mozilla::IdleTaskRunner::Run() /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:124:14 (libxul.so+0x367cbe3)
[task 2025-04-06T11:34:59.590Z] 11:34:59     INFO - GECKO(1968) |     #24 mozilla::IdleTaskRunnerTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/IdleTaskRunner.cpp:45:15 (libxul.so+0x367d6c6) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.590Z] 11:34:59     INFO - GECKO(1968) |     #25 RunTask /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:228:71 (libxul.so+0x3686697) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.590Z] 11:34:59     INFO - GECKO(1968) |     #26 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1252:20 (libxul.so+0x3686697)
[task 2025-04-06T11:34:59.591Z] 11:34:59     INFO - GECKO(1968) |     #27 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:1117:15 (libxul.so+0x3685436) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.591Z] 11:34:59     INFO - GECKO(1968) |     #28 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:639:36 (libxul.so+0x36855af) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.592Z] 11:34:59     INFO - GECKO(1968) |     #29 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:333:37 (libxul.so+0x368ef94) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.592Z] 11:34:59     INFO - GECKO(1968) |     #30 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x368ef94)
[task 2025-04-06T11:34:59.593Z] 11:34:59     INFO - GECKO(1968) |     #31 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1159:16 (libxul.so+0x36a1cc3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.593Z] 11:34:59     INFO - GECKO(1968) |     #32 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x36a7f14) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.594Z] 11:34:59     INFO - GECKO(1968) |     #33 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x41a854c) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.594Z] 11:34:59     INFO - GECKO(1968) |     #34 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:267:30 (libxul.so+0x41a8ceb) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.595Z] 11:34:59     INFO - GECKO(1968) |     #35 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4129d38) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.595Z] 11:34:59     INFO - GECKO(1968) |     #36 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.596Z] 11:34:59     INFO - GECKO(1968) |     #37 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.596Z] 11:34:59     INFO - GECKO(1968) |     #38 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x8a059f3) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.597Z] 11:34:59     INFO - GECKO(1968) |     #39 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:539:33 (libxul.so+0x8b1114a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.597Z] 11:34:59     INFO - GECKO(1968) |     #40 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:646:20 (libxul.so+0x9a4cd5f) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.598Z] 11:34:59     INFO - GECKO(1968) |     #41 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x41a8c9a) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.598Z] 11:34:59     INFO - GECKO(1968) |     #42 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:369:10 (libxul.so+0x4129d38) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.598Z] 11:34:59     INFO - GECKO(1968) |     #43 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:362:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.599Z] 11:34:59     INFO - GECKO(1968) |     #44 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:344:3 (libxul.so+0x4129d38)
[task 2025-04-06T11:34:59.599Z] 11:34:59     INFO - GECKO(1968) |     #45 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:584:34 (libxul.so+0x9a4bea8) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.600Z] 11:34:59     INFO - GECKO(1968) |     #46 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:64:12 (libxul.so+0x9a566b2) (BuildId: b2e613c17986f54d67284297e7c51f5dd3bb23da)
[task 2025-04-06T11:34:59.600Z] 11:34:59     INFO - GECKO(1968) |     #47 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:397:22 (firefox-bin+0x14d07d) (BuildId: 22b09fb5db629802961af24f3606cad9c4aa3e07)
[task 2025-04-06T11:34:59.601Z] 11:34:59     INFO - GECKO(1968) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/js/src/gc/Heap.h:526:37 in isFull
[task 2025-04-06T11:34:59.601Z] 11:34:59     INFO - GECKO(1968) | ==================
[task 2025-04-06T11:34:59.602Z] 11:34:59     INFO - GECKO(1968) | console.error:
[task 2025-04-06T11:34:59.602Z] 11:34:59     INFO - GECKO(1968) |   remote browser crashed while on
[task 2025-04-06T11:34:59.603Z] 11:34:59     INFO - GECKO(1968) |   about:blank
[task 2025-04-06T11:34:59.679Z] 11:34:59     INFO - GECKO(1968) | [Parent 1968, IPC I/O Parent] WARNING: process 2103 exited on signal 6: file /builds/worker/checkouts/gecko/ipc/chromium/src/chrome/common/process_watcher_posix_sigchld.cc:132
[task 2025-04-06T11:38:53.647Z] 11:38:53     INFO - TEST-INFO | started process screentopng
[task 2025-04-06T11:38:53.887Z] 11:38:53     INFO - TEST-INFO | screentopng: exit 0
[task 2025-04-06T11:38:53.889Z] 11:38:53     INFO - <snipped 202 output lines - if you need more context, please use SimpleTest.requestCompleteLog() in your test>
[task 2025-04-06T11:38:53.890Z] 11:38:53     INFO - Buffered messages logged at 11:34:54
[task 2025-04-06T11:38:53.890Z] 11:38:53     INFO - Testing  relation of 'member of' type for '[DOM node id: r2, role: radiobutton, name: 'hello', address: [xpconnect wrapped nsIAccessible]]'.
[task 2025-04-06T11:38:53.890Z] 11:38:53     INFO - Fetched 1 relations from cache, looking for 1
[task 2025-04-06T11:38:53.890Z] 11:38:53     INFO - TEST-PASS | accessible/tests/browser/e10s/browser_caching_relations_002.js | Found correct number of expected relations - 
```

---

## Comment 1 by mgaudet@mozilla.com
*2025-04-08T16:35:55Z*

Jon: Any thoughts here?

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2025-04-08T16:42:36Z*

Set release status flags based on info from the regressing bug 1957074

:jonco, since you are the author of the regressor, bug 1957074, could you take a look?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#needinfo_regression_author.py).

---

## Comment 3 by jcoppeard@mozilla.com
*2025-04-08T16:52:07Z*

Created attachment 9477813
Bug 1958697 - Don't access chunk when decommitting until we're sure it's not the current chunk r?sfink


The main thread has exclusive access to the current chunk so we have to check
this first.

---

## Comment 4 by pulsebot@bmo.tld
*2025-04-08T20:37:05Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/be2ccb4a1c85
Don't access chunk when decommitting until we're sure it's not the current chunk r=sfink

---

## Comment 5 by ryanvm@gmail.com
*2025-04-09T04:20:22Z*

https://hg.mozilla.org/mozilla-central/rev/be2ccb4a1c85

---
