# Comments for MOZILLA-1910021

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2024-07-26T02:49:58Z*

**Filed by:** nfay [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=468016186&repo=mozilla-beta
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/I8pKjTHfRvSzYBCB-9-aFg/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2024-07-26T02:07:53.186Z] 02:07:53     INFO - GECKO(3649) |   Thread T122 'DOM Worker' (tid=3795, running) created by main thread at:
[task 2024-07-26T02:07:53.187Z] 02:07:53     INFO - GECKO(3649) |     #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1023:3 (firefox-bin+0xc5b5b) (BuildId: a11a043bc40a79f5ddbfd980d727d46d251b4ff8)
[task 2024-07-26T02:07:53.187Z] 02:07:53     INFO - GECKO(3649) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x4219e) (BuildId: 807010c6e8c486ae1c8c21b63a7fbf6f04c3afb7)
[task 2024-07-26T02:07:53.188Z] 02:07:53     INFO - GECKO(3649) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x374a4) (BuildId: 807010c6e8c486ae1c8c21b63a7fbf6f04c3afb7)
[task 2024-07-26T02:07:53.188Z] 02:07:53     INFO - GECKO(3649) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:625:20 (libxul.so+0x32aa857) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.189Z] 02:07:53     INFO - GECKO(3649) |     #4 mozilla::dom::WorkerThread::Create(mozilla::dom::WorkerThreadFriendKey const&) /builds/worker/checkouts/gecko/dom/workers/WorkerThread.cpp:109:7 (libxul.so+0x7b45c6b) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.189Z] 02:07:53     INFO - GECKO(3649) |     #5 mozilla::dom::workerinternals::RuntimeService::ScheduleWorker(mozilla::dom::WorkerPrivate&) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1325:37 (libxul.so+0x7afe1a3) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.190Z] 02:07:53     INFO - GECKO(3649) |     #6 mozilla::dom::workerinternals::RuntimeService::RegisterWorker(mozilla::dom::WorkerPrivate&) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1207:19 (libxul.so+0x7afd5f8) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.191Z] 02:07:53     INFO - GECKO(3649) |     #7 mozilla::dom::WorkerPrivate::Constructor(JSContext*, nsTSubstring<char16_t> const&, bool, mozilla::dom::WorkerKind, mozilla::dom::RequestCredentials, mozilla::dom::WorkerType, nsTSubstring<char16_t> const&, nsTSubstring<char> const&, mozilla::dom::WorkerLoadInfo*, mozilla::ErrorResult&, nsTString<char16_t>, std::function<void (bool)>&&, std::function<void ()>&&) /builds/worker/checkouts/gecko/dom/workers/WorkerPrivate.cpp:2782:24 (libxul.so+0x7b2908e) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.191Z] 02:07:53     INFO - GECKO(3649) |     #8 mozilla::dom::Worker::Constructor(mozilla::dom::GlobalObject const&, nsTSubstring<char16_t> const&, mozilla::dom::WorkerOptions const&, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/workers/Worker.cpp:48:41 (libxul.so+0x7b0b4f2) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.192Z] 02:07:53     INFO - GECKO(3649) |     #9 mozilla::dom::Worker_Binding::_constructor(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/./WorkerBinding.cpp:1140:52 (libxul.so+0x5b8a204) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.192Z] 02:07:53     INFO - GECKO(3649) |     #10 mozilla::dom::InterfaceObjectJSNative(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/dom/bindings/BindingUtils.cpp:763:10 (libxul.so+0x5fe9d55) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.193Z] 02:07:53     INFO - GECKO(3649) |     #11 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:491:13 (libxul.so+0x909c0e9) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.193Z] 02:07:53     INFO - GECKO(3649) |     #12 CallJSNativeConstructor /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:507:8 (libxul.so+0x909c0e9)
[task 2024-07-26T02:07:53.194Z] 02:07:53     INFO - GECKO(3649) |     #13 InternalConstruct(JSContext*, js::AnyConstructArgs const&, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:713:14 (libxul.so+0x909c0e9)
[task 2024-07-26T02:07:53.194Z] 02:07:53     INFO - GECKO(3649) |     #14 ConstructFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:760:10 (libxul.so+0x90ab4db) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.195Z] 02:07:53     INFO - GECKO(3649) |     #15 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3379:16 (libxul.so+0x90ab4db)
[task 2024-07-26T02:07:53.195Z] 02:07:53     INFO - GECKO(3649) |     #16 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:405:10 (libxul.so+0x909a989) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.201Z] 02:07:53     INFO - GECKO(3649) |     #17 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:463:13 (libxul.so+0x909a989)
[task 2024-07-26T02:07:53.202Z] 02:07:53     INFO - GECKO(3649) |     #18 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:617:13 (libxul.so+0x909b16c) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.202Z] 02:07:53     INFO - GECKO(3649) |     #19 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0x909bc47) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.202Z] 02:07:53     INFO - GECKO(3649) |     #20 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:684:8 (libxul.so+0x909bc47)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #21 js::fun_apply(JSContext*, unsigned int, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/JSFunction.cpp:1105:10 (libxul.so+0x91f5d99) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #22 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:491:13 (libxul.so+0x909af32) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #23 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:585:12 (libxul.so+0x909af32)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #24 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0x90ab51b) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #25 CallFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:657:10 (libxul.so+0x90ab51b)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #26 js::Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3394:16 (libxul.so+0x90ab51b)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #27 MaybeEnterInterpreterTrampoline /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:405:10 (libxul.so+0x909a989) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #28 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:463:13 (libxul.so+0x909a989)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #29 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:617:13 (libxul.so+0x909b16c) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #30 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:652:10 (libxul.so+0x909bc47) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #31 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:684:8 (libxul.so+0x909bc47)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #32 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/vm/CallAndConstruct.cpp:119:10 (libxul.so+0x9158f52) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #33 mozilla::dom::EventHandlerNonNull::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::Event&, JS::MutableHandle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/./EventHandlerBinding.cpp:65:37 (libxul.so+0x5d47751) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #34 Call<nsCOMPtr<mozilla::dom::EventTarget> > /builds/worker/workspace/obj-build/dist/include/mozilla/dom/EventHandlerBinding.h:82:12 (libxul.so+0x655e8a7) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #35 mozilla::JSEventHandler::HandleEvent(mozilla::dom::Event*) /builds/worker/checkouts/gecko/dom/events/JSEventHandler.cpp:199:12 (libxul.so+0x655e8a7)
[task 2024-07-26T02:07:53.203Z] 02:07:53     INFO - GECKO(3649) |     #36 mozilla::EventListenerManager::HandleEventSingleListener(mozilla::EventListenerManager::Listener*, nsAtom*, mozilla::WidgetEvent*, mozilla::dom::Event*, mozilla::dom::EventTarget*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1345:22 (libxul.so+0x653377a) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.204Z] 02:07:53     INFO - GECKO(3649) |     #37 mozilla::EventListenerManager::HandleEventWithListenerArray(mozilla::EventListenerManager::ListenerArray*, nsAtom*, mozilla::EventMessage, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1662:12 (libxul.so+0x6534a0f) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.205Z] 02:07:53     INFO - GECKO(3649) |     #38 mozilla::EventListenerManager::HandleEventInternal(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1559:35 (libxul.so+0x6533ded) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.205Z] 02:07:53     INFO - GECKO(3649) |     #39 mozilla::EventListenerManager::HandleEvent(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /builds/worker/workspace/obj-build/dist/include/mozilla/EventListenerManager.h:466:5 (libxul.so+0x656475f) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.206Z] 02:07:53     INFO - GECKO(3649) |     #40 mozilla::EventTargetChainItem::HandleEvent(mozilla::EventChainPostVisitor&, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:365:17 (libxul.so+0x6527361) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.206Z] 02:07:53     INFO - GECKO(3649) |     #41 mozilla::EventTargetChainItem::HandleEventTargetChain(nsTArray<mozilla::EventTargetChainItem>&, mozilla::EventChainPostVisitor&, mozilla::EventDispatchingCallback*, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:606:16 (libxul.so+0x6526188) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.207Z] 02:07:53     INFO - GECKO(3649) |     #42 mozilla::EventDispatcher::Dispatch(mozilla::dom::EventTarget*, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsEventStatus*, mozilla::EventDispatchingCallback*, nsTArray<mozilla::dom::EventTarget*>*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:1221:11 (libxul.so+0x652a3ba) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.211Z] 02:07:53     INFO - GECKO(3649) |     #43 nsDocumentViewer::LoadComplete(nsresult) /builds/worker/checkouts/gecko/layout/base/nsDocumentViewer.cpp:1031:7 (libxul.so+0x8436578) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.211Z] 02:07:53     INFO - GECKO(3649) |     #44 nsDocShell::EndPageLoad(nsIWebProgress*, nsIChannel*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:6268:13 (libxul.so+0x88a91c9) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.212Z] 02:07:53     INFO - GECKO(3649) |     #45 nsDocShell::OnStateChange(nsIWebProgress*, nsIRequest*, unsigned int, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:5648:7 (libxul.so+0x88a8a59) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.212Z] 02:07:53     INFO - GECKO(3649) |     #46 non-virtual thunk to nsDocShell::OnStateChange(nsIWebProgress*, nsIRequest*, unsigned int, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp (libxul.so+0x88a9a89) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.212Z] 02:07:53     INFO - GECKO(3649) |     #47 nsDocLoader::DoFireOnStateChange(nsIWebProgress*, nsIRequest*, int&, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:1356:3 (libxul.so+0x3f56d59) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.212Z] 02:07:53     INFO - GECKO(3649) |     #48 nsDocLoader::doStopDocumentLoad(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:962:14 (libxul.so+0x3f5641f) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.213Z] 02:07:53     INFO - GECKO(3649) |     #49 nsDocLoader::DocLoaderIsEmpty(bool, mozilla::Maybe<nsresult> const&) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:784:9 (libxul.so+0x3f547d4) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.213Z] 02:07:53     INFO - GECKO(3649) |     #50 nsDocLoader::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/uriloader/base/nsDocLoader.cpp:667:5 (libxul.so+0x3f559e3) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.213Z] 02:07:53     INFO - GECKO(3649) |     #51 nsDocShell::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp:13781:23 (libxul.so+0x88c6dde) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.213Z] 02:07:53     INFO - GECKO(3649) |     #52 non-virtual thunk to nsDocShell::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/docshell/base/nsDocShell.cpp (libxul.so+0x88c7017) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #53 mozilla::net::nsLoadGroup::NotifyRemovalObservers(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsLoadGroup.cpp:632:22 (libxul.so+0x347054e) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #54 mozilla::net::nsLoadGroup::RemoveRequest(nsIRequest*, nsISupports*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsLoadGroup.cpp:536:10 (libxul.so+0x34718f9) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #55 nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp:829:31 (libxul.so+0x34443b1) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #56 non-virtual thunk to nsBaseChannel::OnStopRequest(nsIRequest*, nsresult) /builds/worker/checkouts/gecko/netwerk/base/nsBaseChannel.cpp (libxul.so+0x3444483) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #57 nsInputStreamPump::OnStateStop() /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:704:15 (libxul.so+0x346e38c) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #58 nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp:416:21 (libxul.so+0x346d4bc) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #59 non-virtual thunk to nsInputStreamPump::OnInputStreamReady(nsIAsyncInputStream*) /builds/worker/checkouts/gecko/netwerk/base/nsInputStreamPump.cpp (libxul.so+0x346e6d9) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.214Z] 02:07:53     INFO - GECKO(3649) |     #60 operator() /builds/worker/checkouts/gecko/xpcom/io/nsPipe3.cpp:73:47 (libxul.so+0x3266151) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.215Z] 02:07:53     INFO - GECKO(3649) |     #61 already_AddRefed<mozilla::CancelableRunnable> NS_NewCancelableRunnableFunction<CallbackHolder::CallbackHolder(nsIAsyncOutputStream*, nsIOutputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()>(char const*, CallbackHolder::CallbackHolder(nsIAsyncOutputStream*, nsIOutputStreamCallback*, unsigned int, nsIEventTarget*)::'lambda'()&&)::FuncCancelableRunnable::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:636:9 (libxul.so+0x3266151)
[task 2024-07-26T02:07:53.217Z] 02:07:53     INFO - GECKO(3649) |     #62 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:580:16 (libxul.so+0x3297e02) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.218Z] 02:07:53     INFO - GECKO(3649) |     #63 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:907:26 (libxul.so+0x32920d6) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.218Z] 02:07:53     INFO - GECKO(3649) |     #64 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:730:15 (libxul.so+0x3290c56) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.219Z] 02:07:53     INFO - GECKO(3649) |     #65 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:516:36 (libxul.so+0x3290f8f) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.220Z] 02:07:53     INFO - GECKO(3649) |     #66 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:234:37 (libxul.so+0x329a794) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.231Z] 02:07:53     INFO - GECKO(3649) |     #67 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x329a794)
[task 2024-07-26T02:07:53.231Z] 02:07:53     INFO - GECKO(3649) |     #68 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1204:16 (libxul.so+0x32ad25d) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #69 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x32b3404) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #70 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x3d2cefe) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #71 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3caf6b8) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #72 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3caf6b8)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #73 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3caf6b8)
[task 2024-07-26T02:07:53.232Z] 02:07:53     INFO - GECKO(3649) |     #74 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7fe2f13) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.233Z] 02:07:53     INFO - GECKO(3649) |     #75 nsAppShell::Run() /builds/worker/checkouts/gecko/widget/gtk/nsAppShell.cpp:469:33 (libxul.so+0x80c593c) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.233Z] 02:07:53     INFO - GECKO(3649) |     #76 nsAppStartup::Run() /builds/worker/checkouts/gecko/toolkit/components/startup/nsAppStartup.cpp:296:30 (libxul.so+0x8df28c2) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.233Z] 02:07:53     INFO - GECKO(3649) |     #77 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5761:22 (libxul.so+0x8f30f66) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.233Z] 02:07:53     INFO - GECKO(3649) |     #78 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5973:8 (libxul.so+0x8f31beb) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.233Z] 02:07:53     INFO - GECKO(3649) |     #79 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:6030:21 (libxul.so+0x8f322a1) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.234Z] 02:07:53     INFO - GECKO(3649) |     #80 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:49:12 (libxul.so+0x8f40dc2) (BuildId: 06304d054d37207ff9285f61780f4f0e5b9cb509)
[task 2024-07-26T02:07:53.234Z] 02:07:53     INFO - GECKO(3649) |     #81 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:230:22 (firefox-bin+0x1444a1) (BuildId: a11a043bc40a79f5ddbfd980d727d46d251b4ff8)
[task 2024-07-26T02:07:53.234Z] 02:07:53     INFO - GECKO(3649) |     #82 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:448:16 (firefox-bin+0x1444a1)
[task 2024-07-26T02:07:53.234Z] 02:07:53     INFO - GECKO(3649) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/console/Console.cpp:131:13 in SetIDs
[task 2024-07-26T02:07:53.234Z] 02:07:53     INFO - GECKO(3649) | ==================
[task 2024-07-26T02:07:54.196Z] 02:07:54     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2024-07-26T02:07:54.196Z] 02:07:54     INFO - Buffered messages logged at 02:07:52
[task 2024-07-26T02:07:54.196Z] 02:07:54     INFO - Create a worker that creates a child worker, wait for their debuggers to be registered, and initialize them.
[task 2024-07-26T02:07:54.196Z] 02:07:54     INFO - TEST-PASS | dom/workers/test/test_WorkerDebugger_console.xhtml | Debugger with url WorkerDebugger.console_worker.js should be registered. 
```

---

## Comment 1 by dveditz@mozilla.com
*2024-07-29T05:38:35Z*

Created attachment 9416515
Complete TSAN output

The log bits in comment 0 miss the relevant bits. Capturing so we still have it when the logs expire.

---

## Comment 2 by continuation@gmail.com
*2024-07-29T14:17:45Z*

It looks like multiple threads are accessing a ConsoleCallData object at the same time.

---

## Comment 3 by dveditz@mozilla.com
*2024-07-31T22:18:14Z*

I chopped off which test:

[task 2024-07-26T02:07:52.447Z] 02:07:52     INFO - TEST-START | dom/workers/test/test_WorkerDebugger_console.xhtml
[task 2024-07-26T02:07:52.857Z] 02:07:52     INFO - GECKO(3649) | console.log: "Can you see this console message?"
[task 2024-07-26T02:07:52.858Z] 02:07:52     INFO - GECKO(3649) | console.warn: "Can you see this second console message?"
[task 2024-07-26T02:07:52.865Z] 02:07:52     INFO - GECKO(3649) | console.log: "Hello from the debugger script!"
<crash>

---

## Comment 4 by continuation@gmail.com
*2024-07-31T22:20:19Z*

The DOM worker thread has WorkerDebuggerGlobalScope::RetrieveConsoleEvents in the stack which makes sense given the test.

---

## Comment 5 by echuang@mozilla.com
*2024-08-14T14:34:59Z*

Yes, ConsoleCallData is accessed by the Worker thread and the main thread at the same time.

Race  between this two line.

https://searchfox.org/mozilla-central/rev/b1b87f95ecea00828298d1b3cd3d8718f9fcc3fc/dom/workers/test/WorkerDebugger.console_worker.js#9
https://searchfox.org/mozilla-central/rev/b1b87f95ecea00828298d1b3cd3d8718f9fcc3fc/dom/console/ConsoleInstance.cpp#169
https://searchfox.org/mozilla-central/rev/b1b87f95ecea00828298d1b3cd3d8718f9fcc3fc/dom/console/Console.cpp#1446-1448
https://searchfox.org/mozilla-central/rev/b1b87f95ecea00828298d1b3cd3d8718f9fcc3fc/dom/console/Console.cpp#677-701

and

https://searchfox.org/mozilla-central/rev/b1b87f95ecea00828298d1b3cd3d8718f9fcc3fc/dom/workers/test/WorkerDebugger.console_debugger.js#20 

It seems that we probably need a mutex for ConsoleCallData accessing.

---

## Comment 6 by echuang@mozilla.com
*2024-10-08T11:38:39Z*

Created attachment 9429592
Bug 1910021 - Using Mutex to protect ConsoleCallData. r=#dom-worker-reviewers

---

## Comment 7 by pulsebot@bmo.tld
*2024-10-11T13:52:40Z*

Pushed by echuang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1f925bbee0c8
Using Mutex to protect ConsoleCallData. r=dom-worker-reviewers,smaug

---

## Comment 8 by pulsebot@bmo.tld
*2024-10-11T17:54:38Z*

Backout by imoraru@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/59554e2b1cfb
Backed out changeset 1f925bbee0c8 for causing xpcshell failures on test_failing_console_listener.js.

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2024-10-11T17:57:06Z*

Backed out for causing xpcshell failures in test_failing_console_listener.js:
https://hg.mozilla.org/integration/autoland/rev/59554e2b1cfb0fbd79346326fb460ba8e504d998

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&selectedTaskRun=NNZ4Q0SvR5yEGRNaUwl4Sg.0&resultStatus=pending%2Crunning%2Ctestfailed%2Cbusted%2Cexception%2Crunnable&revision=1f925bbee0c81a7be77876d5632ddcd234340499)
[Failure log](https://treeherder.mozilla.org/logviewer?job_id=477888765&repo=autoland)

```
[task 2024-10-11T16:00:23.968Z] 16:00:23     INFO -  TEST-START | dom/console/tests/xpcshell/test_failing_console_listener.js
[task 2024-10-11T16:05:23.970Z] 16:05:23  WARNING -  TEST-UNEXPECTED-TIMEOUT | dom/console/tests/xpcshell/test_failing_console_listener.js | Test timed out
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  TEST-INFO took 300000ms
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  >>>>>>>
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  (xpcshell/head.js) | test MAIN run_test pending (1)
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  (xpcshell/head.js) | test run_next_test 0 pending (2)
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  (xpcshell/head.js) | test MAIN run_test finished (2)
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  running event loop
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  dom/console/tests/xpcshell/test_failing_console_listener.js | Starting
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  (xpcshell/head.js) | test pending (2)
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  TEST-PASS | dom/console/tests/xpcshell/test_failing_console_listener.js |  - true == true
[task 2024-10-11T16:05:23.970Z] 16:05:23     INFO -  PID 12073 | console.log: 42
[task 2024-10-11T16:05:23.973Z] 16:05:23     INFO -  PID 12073 | console.error: (new Error("Fail", "/builds/worker/workspace/build/tests/xpcshell/tests/dom/console/tests/xpcshell/test_failing_console_listener.js", 9))
[task 2024-10-11T16:05:23.973Z] 16:05:23     INFO -  PID 12073 | console.error: (new Error("Fail", "/builds/worker/workspace/build/tests/xpcshell/tests/dom/console/tests/xpcshell/test_failing_console_listener.js", 9))
```

---

## Comment 10 by echuang@mozilla.com
*2024-10-15T13:42:06Z*

*** Bug 1879411 has been marked as a duplicate of this bug. ***

---

## Comment 11 by pulsebot@bmo.tld
*2024-10-30T13:38:50Z*

Pushed by echuang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/7e275c7357b7
Using Mutex to protect ConsoleCallData. r=dom-worker-reviewers,smaug

---

## Comment 12 by aryx.bugmail@gmx-topmail.de
*2024-10-30T21:52:37Z*

https://hg.mozilla.org/mozilla-central/rev/7e275c7357b7

---

## Comment 13 by ryanvm@gmail.com
*2024-11-04T22:48:28Z*

Note that this will need a tiny bit of rebasing for ESR128.

---

## Comment 14 by release-mgmt-account-bot@mozilla.tld
*2024-11-05T12:02:00Z*

The patch landed in nightly and beta is affected.
:edenchuang, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox133` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 15 by dmeehan@mozilla.com
*2024-11-07T13:50:57Z*

:edenchuang could this get a beta uplift request?

---
