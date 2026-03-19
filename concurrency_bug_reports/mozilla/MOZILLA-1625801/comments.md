# Comments for MOZILLA-1625801

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-03-29T23:53:51Z*

**Filed by:** opoprus [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=295274951&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/S9oDdW2IT9SI8PAKzaNQAw/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-03-29T22:31:58.542Z] 22:31:58     INFO - TEST-START | dom/messagechannel/tests/test_messageChannel_worker.html
[task 2020-03-29T22:31:59.585Z] 22:31:59     INFO - GECKO(1245) | ==================
[task 2020-03-29T22:31:59.587Z] 22:31:59     INFO - GECKO(1245) | WARNING: ThreadSanitizer: data race (pid=1366)
[task 2020-03-29T22:31:59.587Z] 22:31:59     INFO - GECKO(1245) |   Read of size 8 at 0x7f9b031fb2d8 by thread T26 (mutexes: write M1069458727994060080):
[task 2020-03-29T22:31:59.588Z] 22:31:59     INFO - GECKO(1245) |     #0 GetOrCreateInternal /builds/worker/checkouts/gecko/dom/ipc/RefMessageBodyService.cpp:29:8 (libxul.so+0x432830c)
[task 2020-03-29T22:31:59.589Z] 22:31:59     INFO - GECKO(1245) |     #1 mozilla::dom::RefMessageBodyService::GetOrCreate() /builds/worker/checkouts/gecko/dom/ipc/RefMessageBodyService.cpp:22:43 (libxul.so+0x432830c)
[task 2020-03-29T22:31:59.592Z] 22:31:59     INFO - GECKO(1245) |     #2 mozilla::dom::MessagePort::MessagePort(nsIGlobalObject*, mozilla::dom::MessagePort::State) /builds/worker/checkouts/gecko/dom/messagechannel/MessagePort.cpp:204:30 (libxul.so+0x43cd494)
[task 2020-03-29T22:31:59.593Z] 22:31:59     INFO - GECKO(1245) |     #3 Create /builds/worker/checkouts/gecko/dom/messagechannel/MessagePort.cpp:228:32 (libxul.so+0x43ccc6c)
[task 2020-03-29T22:31:59.595Z] 22:31:59     INFO - GECKO(1245) |     #4 mozilla::dom::MessageChannel::Constructor(nsIGlobalObject*, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/messagechannel/MessageChannel.cpp:67:21 (libxul.so+0x43ccc6c)
[task 2020-03-29T22:31:59.598Z] 22:31:59     INFO - GECKO(1245) |     #5 mozilla::dom::MessageChannel::Constructor(mozilla::dom::GlobalObject const&, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/messagechannel/MessageChannel.cpp:45:10 (libxul.so+0x43cca96)
[task 2020-03-29T22:31:59.599Z] 22:31:59     INFO - GECKO(1245) |     #6 mozilla::dom::MessageChannel_Binding::_constructor(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/MessageChannelBinding.cpp:223:60 (libxul.so+0x29668e3)
[task 2020-03-29T22:31:59.600Z] 22:31:59     INFO - GECKO(1245) |     #7 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:477:13 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.601Z] 22:31:59     INFO - GECKO(1245) |     #8 CallJSNativeConstructor /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:493:8 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.601Z] 22:31:59     INFO - GECKO(1245) |     #9 InternalConstruct(JSContext*, js::AnyConstructArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:695:10 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.602Z] 22:31:59     INFO - GECKO(1245) |     #10 ConstructFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:722:10 (libxul.so+0x64787a4)
[task 2020-03-29T22:31:59.602Z] 22:31:59     INFO - GECKO(1245) |     #11 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3018:16 (libxul.so+0x64787a4)
[task 2020-03-29T22:31:59.602Z] 22:31:59     INFO - GECKO(1245) |     #12 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:449:10 (libxul.so+0x646b139)
[task 2020-03-29T22:31:59.602Z] 22:31:59     INFO - GECKO(1245) |     #13 js::InternalCallOrConstruct(JSContext*, JS::CallArgs const&, js::MaybeConstruct, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:604:13 (libxul.so+0x6483de6)
[task 2020-03-29T22:31:59.602Z] 22:31:59     INFO - GECKO(1245) |     #14 InternalCall /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:632:10 (libxul.so+0x648487e)
[task 2020-03-29T22:31:59.603Z] 22:31:59     INFO - GECKO(1245) |     #15 js::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, js::AnyInvokeArgs const&, JS::MutableHandle<JS::Value>, js::CallReason) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:649:8 (libxul.so+0x648487e)
[task 2020-03-29T22:31:59.604Z] 22:31:59     INFO - GECKO(1245) |     #16 JS::Call(JSContext*, JS::Handle<JS::Value>, JS::Handle<JS::Value>, JS::HandleValueArray const&, JS::MutableHandle<JS::Value>) /builds/worker/checkouts/gecko/js/src/jsapi.cpp:2798:10 (libxul.so+0x653b80e)
[task 2020-03-29T22:31:59.605Z] 22:31:59     INFO - GECKO(1245) |     #17 mozilla::dom::EventHandlerNonNull::Call(mozilla::dom::BindingCallContext&, JS::Handle<JS::Value>, mozilla::dom::Event&, JS::MutableHandle<JS::Value>, mozilla::ErrorResult&) /builds/worker/workspace/obj-build/dom/bindings/EventHandlerBinding.cpp:276:37 (libxul.so+0x31217e5)
[task 2020-03-29T22:31:59.605Z] 22:31:59     INFO - GECKO(1245) |     #18 Call<nsCOMPtr<mozilla::dom::EventTarget> > /builds/worker/workspace/obj-build/dist/include/mozilla/dom/EventHandlerBinding.h:367:12 (libxul.so+0x3834631)
[task 2020-03-29T22:31:59.605Z] 22:31:59     INFO - GECKO(1245) |     #19 mozilla::JSEventHandler::HandleEvent(mozilla::dom::Event*) /builds/worker/checkouts/gecko/dom/events/JSEventHandler.cpp:201:12 (libxul.so+0x3834631)
[task 2020-03-29T22:31:59.606Z] 22:31:59     INFO - GECKO(1245) |     #20 mozilla::EventListenerManager::HandleEventSubType(mozilla::EventListenerManager::Listener*, mozilla::dom::Event*, mozilla::dom::EventTarget*) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1079:22 (libxul.so+0x38140b5)
[task 2020-03-29T22:31:59.606Z] 22:31:59     INFO - GECKO(1245) |     #21 mozilla::EventListenerManager::HandleEventInternal(nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event**, mozilla::dom::EventTarget*, nsEventStatus*, bool) /builds/worker/checkouts/gecko/dom/events/EventListenerManager.cpp:1271:17 (libxul.so+0x3814c30)
[task 2020-03-29T22:31:59.606Z] 22:31:59     INFO - GECKO(1245) |     #22 HandleEvent /builds/worker/workspace/obj-build/dist/include/mozilla/EventListenerManager.h:354:5 (libxul.so+0x380b97f)
[task 2020-03-29T22:31:59.607Z] 22:31:59     INFO - GECKO(1245) |     #23 mozilla::EventTargetChainItem::HandleEvent(mozilla::EventChainPostVisitor&, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:356:17 (libxul.so+0x380b97f)
[task 2020-03-29T22:31:59.607Z] 22:31:59     INFO - GECKO(1245) |     #24 mozilla::EventTargetChainItem::HandleEventTargetChain(nsTArray<mozilla::EventTargetChainItem>&, mozilla::EventChainPostVisitor&, mozilla::EventDispatchingCallback*, mozilla::ELMCreationDetector&) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:558:16 (libxul.so+0x380acf2)
[task 2020-03-29T22:31:59.608Z] 22:31:59     INFO - GECKO(1245) |     #25 mozilla::EventDispatcher::Dispatch(nsISupports*, nsPresContext*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsEventStatus*, mozilla::EventDispatchingCallback*, nsTArray<mozilla::dom::EventTarget*>*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp:1055:11 (libxul.so+0x380d887)
[task 2020-03-29T22:31:59.617Z] 22:31:59     INFO - GECKO(1245) |     #26 mozilla::EventDispatcher::DispatchDOMEvent(nsISupports*, mozilla::WidgetEvent*, mozilla::dom::Event*, nsPresContext*, nsEventStatus*) /builds/worker/checkouts/gecko/dom/events/EventDispatcher.cpp (libxul.so+0x380f6e0)
[task 2020-03-29T22:31:59.619Z] 22:31:59     INFO - GECKO(1245) |     #27 mozilla::DOMEventTargetHelper::DispatchEvent(mozilla::dom::Event&, mozilla::dom::CallerType, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/events/DOMEventTargetHelper.cpp:169:17 (libxul.so+0x37f1d56)
[task 2020-03-29T22:31:59.619Z] 22:31:59     INFO - GECKO(1245) |     #28 mozilla::dom::EventTarget::DispatchEvent(mozilla::dom::Event&) /builds/worker/checkouts/gecko/dom/events/EventTarget.cpp:178:13 (libxul.so+0x381a236)
[task 2020-03-29T22:31:59.620Z] 22:31:59     INFO - GECKO(1245) |     #29 mozilla::dom::MessageEventRunnable::DispatchDOMEvent(JSContext*, mozilla::dom::WorkerPrivate*, mozilla::DOMEventTargetHelper*, bool) /builds/worker/checkouts/gecko/dom/workers/MessageEventRunnable.cpp:106:12 (libxul.so+0x4350964)
[task 2020-03-29T22:31:59.621Z] 22:31:59     INFO - GECKO(1245) |     #30 mozilla::dom::MessageEventRunnable::WorkerRun(JSContext*, mozilla::dom::WorkerPrivate*) /builds/worker/checkouts/gecko/dom/workers/MessageEventRunnable.cpp (libxul.so+0x4350e9d)
[task 2020-03-29T22:31:59.622Z] 22:31:59     INFO - GECKO(1245) |     #31 mozilla::dom::WorkerRunnable::Run() /builds/worker/checkouts/gecko/dom/workers/WorkerRunnable.cpp:370:12 (libxul.so+0x438d93f)
[task 2020-03-29T22:31:59.623Z] 22:31:59     INFO - GECKO(1245) |     #32 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xac6766)
[task 2020-03-29T22:31:59.624Z] 22:31:59     INFO - GECKO(1245) |     #33 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xacb252)
[task 2020-03-29T22:31:59.624Z] 22:31:59     INFO - GECKO(1245) |     #34 mozilla::dom::WorkerPrivate::DoRunLoop(JSContext*) /builds/worker/checkouts/gecko/dom/workers/WorkerPrivate.cpp:2912:7 (libxul.so+0x4380262)
[task 2020-03-29T22:31:59.625Z] 22:31:59     INFO - GECKO(1245) |     #35 mozilla::dom::workerinternals::(anonymous namespace)::WorkerThreadPrimaryRunnable::Run() /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:2298:40 (libxul.so+0x4366d93)
[task 2020-03-29T22:31:59.627Z] 22:31:59     INFO - GECKO(1245) |     #36 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xac6766)
[task 2020-03-29T22:31:59.628Z] 22:31:59     INFO - GECKO(1245) |     #37 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xacb252)
[task 2020-03-29T22:31:59.628Z] 22:31:59     INFO - GECKO(1245) |     #38 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:332:5 (libxul.so+0x1344778)
[task 2020-03-29T22:31:59.628Z] 22:31:59     INFO - GECKO(1245) |     #39 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.629Z] 22:31:59     INFO - GECKO(1245) |     #40 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.630Z] 22:31:59     INFO - GECKO(1245) |     #41 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.630Z] 22:31:59     INFO - GECKO(1245) |     #42 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:464:10 (libxul.so+0xac2e65)
[task 2020-03-29T22:31:59.631Z] 22:31:59     INFO - GECKO(1245) |     #43 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4517f)
[task 2020-03-29T22:31:59.631Z] 22:31:59     INFO - GECKO(1245) |   Previous write of size 8 at 0x7f9b031fb2d8 by main thread:
[task 2020-03-29T22:31:59.633Z] 22:31:59     INFO - GECKO(1245) |     #0 mozilla::dom::RefMessageBodyService::~RefMessageBodyService() /builds/worker/checkouts/gecko/dom/ipc/RefMessageBodyService.cpp:41:12 (libxul.so+0x432847e)
[task 2020-03-29T22:31:59.633Z] 22:31:59     INFO - GECKO(1245) |     #1 Release /builds/worker/workspace/obj-build/dist/include/mozilla/dom/RefMessageBodyService.h:80:3 (libxul.so+0x43cd6b7)
[task 2020-03-29T22:31:59.634Z] 22:31:59     INFO - GECKO(1245) |     #2 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:50:40 (libxul.so+0x43cd6b7)
[task 2020-03-29T22:31:59.634Z] 22:31:59     INFO - GECKO(1245) |     #3 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:381:36 (libxul.so+0x43cd6b7)
[task 2020-03-29T22:31:59.636Z] 22:31:59     INFO - GECKO(1245) |     #4 ~RefPtr /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:81:7 (libxul.so+0x43cd6b7)
[task 2020-03-29T22:31:59.637Z] 22:31:59     INFO - GECKO(1245) |     #5 mozilla::dom::MessagePort::~MessagePort() /builds/worker/checkouts/gecko/dom/messagechannel/MessagePort.cpp:219:1 (libxul.so+0x43cd6b7)
[task 2020-03-29T22:31:59.637Z] 22:31:59     INFO - GECKO(1245) |     #6 mozilla::dom::MessagePort::~MessagePort() /builds/worker/checkouts/gecko/dom/messagechannel/MessagePort.cpp:216:29 (libxul.so+0x43cd7f5)
[task 2020-03-29T22:31:59.638Z] 22:31:59     INFO - GECKO(1245) |     #7 mozilla::DOMEventTargetHelper::DeleteCycleCollectable() /builds/worker/checkouts/gecko/dom/events/DOMEventTargetHelper.cpp:87:1 (libxul.so+0x37f12a6)
[task 2020-03-29T22:31:59.638Z] 22:31:59     INFO - GECKO(1245) |     #8 mozilla::DOMEventTargetHelper::cycleCollection::DeleteCycleCollectable(void*) /builds/worker/workspace/obj-build/dist/include/mozilla/DOMEventTargetHelper.h:81:3 (libxul.so+0x1a41471)
[task 2020-03-29T22:31:59.640Z] 22:31:59     INFO - GECKO(1245) |     #9 MaybeKillObject /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:2430:29 (libxul.so+0xa053bc)
[task 2020-03-29T22:31:59.641Z] 22:31:59     INFO - GECKO(1245) |     #10 SnowWhiteKiller::Visit(nsPurpleBuffer&, nsPurpleBufferEntry*) /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:2455:9 (libxul.so+0xa053bc)
[task 2020-03-29T22:31:59.641Z] 22:31:59     INFO - GECKO(1245) |     #11 void nsPurpleBuffer::VisitEntries<SnowWhiteKiller>(SnowWhiteKiller&) /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:942:23 (libxul.so+0x9f4606)
[task 2020-03-29T22:31:59.642Z] 22:31:59     INFO - GECKO(1245) |     #12 FreeSnowWhiteWithBudget /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:2620:14 (libxul.so+0x9f9f57)
[task 2020-03-29T22:31:59.643Z] 22:31:59     INFO - GECKO(1245) |     #13 nsCycleCollector_doDeferredDeletionWithBudget(js::SliceBudget&) /builds/worker/checkouts/gecko/xpcom/base/nsCycleCollector.cpp:3882:28 (libxul.so+0x9f9f57)
[task 2020-03-29T22:31:59.644Z] 22:31:59     INFO - GECKO(1245) |     #14 AsyncFreeSnowWhite::Run() /builds/worker/checkouts/gecko/js/xpconnect/src/XPCJSRuntime.cpp:148:9 (libxul.so+0x18e5f92)
[task 2020-03-29T22:31:59.645Z] 22:31:59     INFO - GECKO(1245) |     #15 IdleRunnableWrapper::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:326:22 (libxul.so+0xad8524)
[task 2020-03-29T22:31:59.645Z] 22:31:59     INFO - GECKO(1245) |     #16 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xac6766)
[task 2020-03-29T22:31:59.646Z] 22:31:59     INFO - GECKO(1245) |     #17 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xacb252)
[task 2020-03-29T22:31:59.648Z] 22:31:59     INFO - GECKO(1245) |     #18 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x1343c09)
[task 2020-03-29T22:31:59.648Z] 22:31:59     INFO - GECKO(1245) |     #19 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x134461b)
[task 2020-03-29T22:31:59.649Z] 22:31:59     INFO - GECKO(1245) |     #20 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.650Z] 22:31:59     INFO - GECKO(1245) |     #21 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.650Z] 22:31:59     INFO - GECKO(1245) |     #22 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.651Z] 22:31:59     INFO - GECKO(1245) |     #23 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x47179e3)
[task 2020-03-29T22:31:59.653Z] 22:31:59     INFO - GECKO(1245) |     #24 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:909:20 (libxul.so+0x635cf39)
[task 2020-03-29T22:31:59.654Z] 22:31:59     INFO - GECKO(1245) |     #25 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x13445ca)
[task 2020-03-29T22:31:59.654Z] 22:31:59     INFO - GECKO(1245) |     #26 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.655Z] 22:31:59     INFO - GECKO(1245) |     #27 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.656Z] 22:31:59     INFO - GECKO(1245) |     #28 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.657Z] 22:31:59     INFO - GECKO(1245) |     #29 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:740:34 (libxul.so+0x635cca9)
[task 2020-03-29T22:31:59.657Z] 22:31:59     INFO - GECKO(1245) |     #30 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6364d62)
[task 2020-03-29T22:31:59.658Z] 22:31:59     INFO - GECKO(1245) |     #31 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0xc87f7)
[task 2020-03-29T22:31:59.659Z] 22:31:59     INFO - GECKO(1245) |     #32 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:303:18 (firefox+0xc87f7)
[task 2020-03-29T22:31:59.660Z] 22:31:59     INFO - GECKO(1245) |   Location is global 'mozilla::dom::sService' of size 8 at 0x7f9b031fb2d8 (libxul.so+0x00000aa8b2d8)
[task 2020-03-29T22:31:59.660Z] 22:31:59     INFO - GECKO(1245) |   Mutex M1069458727994060080 is already destroyed.
[task 2020-03-29T22:31:59.661Z] 22:31:59     INFO - GECKO(1245) |   Thread T26 'DOM Worker' (tid=1500, running) created by main thread at:
[task 2020-03-29T22:31:59.663Z] 22:31:59     INFO - GECKO(1245) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors.cc:967:3 (firefox+0x571ab)
[task 2020-03-29T22:31:59.663Z] 22:31:59     INFO - GECKO(1245) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c383)
[task 2020-03-29T22:31:59.664Z] 22:31:59     INFO - GECKO(1245) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x308c2)
[task 2020-03-29T22:31:59.665Z] 22:31:59     INFO - GECKO(1245) |     #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:670:8 (libxul.so+0xac42eb)
[task 2020-03-29T22:31:59.666Z] 22:31:59     INFO - GECKO(1245) |     #4 mozilla::dom::WorkerThread::Create(mozilla::dom::WorkerThreadFriendKey const&) /builds/worker/checkouts/gecko/dom/workers/WorkerThread.cpp:92:7 (libxul.so+0x4397001)
[task 2020-03-29T22:31:59.666Z] 22:31:59     INFO - GECKO(1245) |     #5 mozilla::dom::workerinternals::RuntimeService::ScheduleWorker(mozilla::dom::WorkerPrivate*) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1411:14 (libxul.so+0x4353765)
[task 2020-03-29T22:31:59.668Z] 22:31:59     INFO - GECKO(1245) |     #6 mozilla::dom::workerinternals::RuntimeService::RegisterWorker(mozilla::dom::WorkerPrivate*) /builds/worker/checkouts/gecko/dom/workers/RuntimeService.cpp:1276:19 (libxul.so+0x4352cee)
[task 2020-03-29T22:31:59.669Z] 22:31:59     INFO - GECKO(1245) |     #7 mozilla::dom::WorkerPrivate::Constructor(JSContext*, nsTSubstring<char16_t> const&, bool, mozilla::dom::WorkerType, nsTSubstring<char16_t> const&, nsTSubstring<char> const&, mozilla::dom::WorkerLoadInfo*, mozilla::ErrorResult&, nsTString<char16_t>) /builds/worker/checkouts/gecko/dom/workers/WorkerPrivate.cpp:2394:24 (libxul.so+0x437debf)
[task 2020-03-29T22:31:59.669Z] 22:31:59     INFO - GECKO(1245) |     #8 mozilla::dom::Worker::Constructor(mozilla::dom::GlobalObject const&, nsTSubstring<char16_t> const&, mozilla::dom::WorkerOptions const&, mozilla::ErrorResult&) /builds/worker/checkouts/gecko/dom/workers/Worker.cpp:42:41 (libxul.so+0x4359718)
[task 2020-03-29T22:31:59.670Z] 22:31:59     INFO - GECKO(1245) |     #9 mozilla::dom::Worker_Binding::_constructor(JSContext*, unsigned int, JS::Value*) /builds/worker/workspace/obj-build/dom/bindings/WorkerBinding.cpp:1100:52 (libxul.so+0x3002ad9)
[task 2020-03-29T22:31:59.670Z] 22:31:59     INFO - GECKO(1245) |     #10 CallJSNative /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:477:13 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.672Z] 22:31:59     INFO - GECKO(1245) |     #11 CallJSNativeConstructor /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:493:8 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.673Z] 22:31:59     INFO - GECKO(1245) |     #12 InternalConstruct(JSContext*, js::AnyConstructArgs const&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:695:10 (libxul.so+0x6484fb5)
[task 2020-03-29T22:31:59.673Z] 22:31:59     INFO - GECKO(1245) |     #13 ConstructFromStack /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:722:10 (libxul.so+0x64787a4)
[task 2020-03-29T22:31:59.674Z] 22:31:59     INFO - GECKO(1245) |     #14 Interpret(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:3018:16 (libxul.so+0x64787a4)
[task 2020-03-29T22:31:59.675Z] 22:31:59     INFO - GECKO(1245) |     #15 js::RunScript(JSContext*, js::RunState&) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:449:10 (libxul.so+0x646b139)
[task 2020-03-29T22:31:59.676Z] 22:31:59     INFO - GECKO(1245) |     #16 js::ExecuteKernel(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value const&, js::AbstractFramePtr, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:825:13 (libxul.so+0x6485f17)
[task 2020-03-29T22:31:59.677Z] 22:31:59     INFO - GECKO(1245) |     #17 js::Execute(JSContext*, JS::Handle<JSScript*>, JSObject&, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/Interpreter.cpp:858:10 (libxul.so+0x6486287)
[task 2020-03-29T22:31:59.678Z] 22:31:59     INFO - GECKO(1245) |     #18 ExecuteScript(JSContext*, JS::Handle<JSObject*>, JS::Handle<JSScript*>, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:451:10 (libxul.so+0x65f3e4b)
[task 2020-03-29T22:31:59.678Z] 22:31:59     INFO - GECKO(1245) |     #19 ExecuteScript(JSContext*, JS::Handle<JS::StackGCVector<JSObject*, js::TempAllocPolicy> >, JS::Handle<JSScript*>, JS::Value*) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:471:10 (libxul.so+0x65f4232)
[task 2020-03-29T22:31:59.679Z] 22:31:59     INFO - GECKO(1245) |     #20 JS_ExecuteScript(JSContext*, JS::Handle<JS::StackGCVector<JSObject*, js::TempAllocPolicy> >, JS::Handle<JSScript*>) /builds/worker/checkouts/gecko/js/src/vm/CompilationAndEvaluation.cpp:495:10 (libxul.so+0x65f42d7)
[task 2020-03-29T22:31:59.680Z] 22:31:59     INFO - GECKO(1245) |     #21 nsJSUtils::ExecutionContext::ExecScript() /builds/worker/checkouts/gecko/dom/base/nsJSUtils.cpp:413:8 (libxul.so+0x2634b6f)
[task 2020-03-29T22:31:59.681Z] 22:31:59     INFO - GECKO(1245) |     #22 mozilla::dom::ExecuteCompiledScript(JSContext*, mozilla::dom::ScriptLoadRequest*, nsJSUtils::ExecutionContext&) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2602:16 (libxul.so+0x4557f55)
[task 2020-03-29T22:31:59.682Z] 22:31:59     INFO - GECKO(1245) |     #23 mozilla::dom::ScriptLoader::EvaluateScript(mozilla::dom::ScriptLoadRequest*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2828:20 (libxul.so+0x4556d54)
[task 2020-03-29T22:31:59.682Z] 22:31:59     INFO - GECKO(1245) |     #24 mozilla::dom::ScriptLoader::ProcessRequest(mozilla::dom::ScriptLoadRequest*) /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:2331:10 (libxul.so+0x4553efb)
[task 2020-03-29T22:31:59.683Z] 22:31:59     INFO - GECKO(1245) |     #25 mozilla::dom::ScriptLoader::ProcessPendingRequests() /builds/worker/checkouts/gecko/dom/script/ScriptLoader.cpp:3083:5 (libxul.so+0x454fea0)
[task 2020-03-29T22:31:59.685Z] 22:31:59     INFO - GECKO(1245) |     #26 applyImpl<mozilla::dom::ScriptLoader, void (mozilla::dom::ScriptLoader::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1168:12 (libxul.so+0x4561356)
[task 2020-03-29T22:31:59.686Z] 22:31:59     INFO - GECKO(1245) |     #27 apply<mozilla::dom::ScriptLoader, void (mozilla::dom::ScriptLoader::*)()> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1174:12 (libxul.so+0x4561356)
[task 2020-03-29T22:31:59.687Z] 22:31:59     INFO - GECKO(1245) |     #28 mozilla::detail::RunnableMethodImpl<mozilla::dom::ScriptLoader*, void (mozilla::dom::ScriptLoader::*)(), true, (mozilla::RunnableKind)0>::Run() /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1220:13 (libxul.so+0x4561356)
[task 2020-03-29T22:31:59.688Z] 22:31:59     INFO - GECKO(1245) |     #29 mozilla::SchedulerGroup::Runnable::Run() /builds/worker/checkouts/gecko/xpcom/threads/SchedulerGroup.cpp:282:20 (libxul.so+0xaae30a)
[task 2020-03-29T22:31:59.688Z] 22:31:59     INFO - GECKO(1245) |     #30 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1220:14 (libxul.so+0xac6766)
[task 2020-03-29T22:31:59.689Z] 22:31:59     INFO - GECKO(1245) |     #31 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:481:10 (libxul.so+0xacb252)
[task 2020-03-29T22:31:59.689Z] 22:31:59     INFO - GECKO(1245) |     #32 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:87:21 (libxul.so+0x1343c09)
[task 2020-03-29T22:31:59.690Z] 22:31:59     INFO - GECKO(1245) |     #33 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:270:30 (libxul.so+0x134461b)
[task 2020-03-29T22:31:59.690Z] 22:31:59     INFO - GECKO(1245) |     #34 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.691Z] 22:31:59     INFO - GECKO(1245) |     #35 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.692Z] 22:31:59     INFO - GECKO(1245) |     #36 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.693Z] 22:31:59     INFO - GECKO(1245) |     #37 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:137:27 (libxul.so+0x47179e3)
[task 2020-03-29T22:31:59.693Z] 22:31:59     INFO - GECKO(1245) |     #38 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:909:20 (libxul.so+0x635cf39)
[task 2020-03-29T22:31:59.694Z] 22:31:59     INFO - GECKO(1245) |     #39 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:237:9 (libxul.so+0x13445ca)
[task 2020-03-29T22:31:59.694Z] 22:31:59     INFO - GECKO(1245) |     #40 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:315:10 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.695Z] 22:31:59     INFO - GECKO(1245) |     #41 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:308:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.695Z] 22:31:59     INFO - GECKO(1245) |     #42 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:290:3 (libxul.so+0x12d614c)
[task 2020-03-29T22:31:59.695Z] 22:31:59     INFO - GECKO(1245) |     #43 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:740:34 (libxul.so+0x635cca9)
[task 2020-03-29T22:31:59.697Z] 22:31:59     INFO - GECKO(1245) |     #44 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0x6364d62)
[task 2020-03-29T22:31:59.698Z] 22:31:59     INFO - GECKO(1245) |     #45 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0xc87f7)
[task 2020-03-29T22:31:59.698Z] 22:31:59     INFO - GECKO(1245) |     #46 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:303:18 (firefox+0xc87f7)
[task 2020-03-29T22:31:59.698Z] 22:31:59     INFO - GECKO(1245) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/ipc/RefMessageBodyService.cpp:29:8 in GetOrCreateInternal
[task 2020-03-29T22:31:59.698Z] 22:31:59     INFO - GECKO(1245) | ==================
[task 2020-03-29T22:32:00.219Z] 22:32:00    ERROR - GECKO(1245) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2020-03-29T22:32:09.762Z] 22:32:09     INFO - GECKO(1245) | 1585521129755	Marionette	TRACE	Received observer notification xpcom-will-shutdown
[task 2020-03-29T22:32:09.762Z] 22:32:09     INFO - GECKO(1245) | 1585521129756	Marionette	INFO	Stopped listening on port 2828
[task 2020-03-29T22:32:09.763Z] 22:32:09     INFO - GECKO(1245) | 1585521129757	Marionette	DEBUG	Marionette stopped listening
[task 2020-03-29T22:32:11.180Z] 22:32:11     INFO - TEST-INFO | Main app process: exit 0
[task 2020-03-29T22:32:11.180Z] 22:32:11     INFO - runtests.py | Application ran for: 0:01:20.312677
[task 2020-03-29T22:32:11.180Z] 22:32:11     INFO - zombiecheck | Reading PID log: /tmp/tmpqxjShPpidlog
[task 2020-03-29T22:32:11.181Z] 22:32:11     INFO - ==> process 1245 launched child process 1260
[task 2020-03-29T22:32:11.181Z] 22:32:11     INFO - ==> process 1245 launched child process 1312
[task 2020-03-29T22:32:11.182Z] 22:32:11     INFO - ==> process 1245 launched child process 1366
[task 2020-03-29T22:32:11.182Z] 22:32:11     INFO - ==> process 1245 launched child process 1435
[task 2020-03-29T22:32:11.183Z] 22:32:11     INFO - ==> process 1245 launched child process 1464
[task 2020-03-29T22:32:11.185Z] 22:32:11     INFO - zombiecheck | Checking for orphan process with PID: 1312
[task 2020-03-29T22:32:11.185Z] 22:32:11     INFO - zombiecheck | Checking for orphan process with PID: 1464
[task 2020-03-29T22:32:11.185Z] 22:32:11     INFO - zombiecheck | Checking for orphan process with PID: 1435
[task 2020-03-29T22:32:11.186Z] 22:32:11     INFO - zombiecheck | Checking for orphan process with PID: 1260
[task 2020-03-29T22:32:11.186Z] 22:32:11     INFO - zombiecheck | Checking for orphan process with PID: 1366
[task 2020-03-29T22:32:11.188Z] 22:32:11     INFO - Stopping web server
[task 2020-03-29T22:32:11.208Z] 22:32:11     INFO - Stopping web socket server
[task 2020-03-29T22:32:11.230Z] 22:32:11     INFO - Stopping ssltunnel
[task 2020-03-29T22:32:11.258Z] 22:32:11  WARNING - leakcheck | refcount logging is off, so leaks can't be detected!
[task 2020-03-29T22:32:11.258Z] 22:32:11     INFO - runtests.py | Running tests: end.
[task 2020-03-29T22:32:11.294Z] 22:32:11     INFO - Buffered messages finished
[task 2020-03-29T22:32:11.295Z] 22:32:11     INFO - Running manifest: dom/notification/test/mochitest/mochitest.ini
[task 2020-03-29T22:32:11.351Z] 22:32:11     INFO -  Setting pipeline to PAUSED ...
[task 2020-03-29T22:32:11.351Z] 22:32:11     INFO -  Pipeline is PREROLLING ...
[task 2020-03-29T22:32:11.352Z] 22:32:11     INFO -  Pipeline is PREROLLED ...
[task 2020-03-29T22:32:11.352Z] 22:32:11     INFO -  Setting pipeline to PLAYING ...
[task 2020-03-29T22:32:11.352Z] 22:32:11     INFO -  New clock: GstSystemClock
[task 2020-03-29T22:32:11.387Z] 22:32:11     INFO -  Got EOS from element "pipeline0".
[task 2020-03-29T22:32:11.387Z] 22:32:11     INFO -  Execution ended after 0:00:00.033517590
[task 2020-03-29T22:32:11.388Z] 22:32:11     INFO -  Setting pipeline to PAUSED ...
[task 2020-03-29T22:32:11.388Z] 22:32:11     INFO -  Setting pipeline to READY ...
[task 2020-03-29T22:32:11.388Z] 22:32:11     INFO -  (gst-launch-1.0:1509): GStreamer-CRITICAL **: 22:32:11.382: gst_object_unref: assertion '((GObject *) object)->ref_count > 0' failed
[task 2020-03-29T22:32:11.388Z] 22:32:11     INFO -  Setting pipeline to NULL ...
[task 2020-03-29T22:32:11.389Z] 22:32:11     INFO -  Freeing pipeline ...
[task 2020-03-29T22:32:11.437Z] 22:32:11     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2020-03-29T22:32:12.361Z] 22:32:12     INFO -  pk12util: PKCS12 IMPORT SUCCESSFUL
[task 2020-03-29T22:32:12.405Z] 22:32:12     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2020-03-29T22:32:12.405Z] 22:32:12     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2020-03-29T22:32:12.413Z] 22:32:12     INFO - MochitestServer : launching [u'/builds/worker/workspace/build/tests/bin/xpcshell', '-g', '/builds/worker/workspace/build/application/firefox', '-f', '/builds/worker/workspace/build/tests/bin/components/httpd.js', '-e', "const _PROFILE_PATH = '/tmp/tmp0avY8M.mozrunner'; const _SERVER_PORT = '8888'; const _SERVER_ADDR = '127.0.0.1'; const _TEST_PREFIX = undefined; const _DISPLAY_RESULTS = false;", '-f', '/builds/worker/workspace/build/tests/mochitest/server.js']
[task 2020-03-29T22:32:12.413Z] 22:32:12     INFO - runtests.py | Server pid: 1528
[task 2020-03-29T22:32:12.417Z] 22:32:12     INFO - runtests.py | Websocket server pid: 1531
[task 2020-03-29T22:32:12.420Z] 22:32:12     INFO - INFO | runtests.py | TSan using symbolizer at /builds/worker/workspace/build/application/firefox/llvm-symbolizer
[task 2020-03-29T22:32:12.423Z] 22:32:12     INFO - runtests.py | SSL tunnel pid: 1534
[task 2020-03-29T22:32:13.630Z] 22:32:13     INFO - runtests.py | Running with scheme: http
[task 2020-03-29T22:32:13.632Z] 22:32:13     INFO - runtests.py | Running with e10s: True
[task 2020-03-29T22:32:13.633Z] 22:32:13     INFO - runtests.py | Running with fission: False
[task 2020-03-29T22:32:13.633Z] 22:32:13     INFO - runtests.py | Running with serviceworker_e10s: True
[task 2020-03-29T22:32:13.633Z] 22:32:13     INFO - runtests.py | Running with socketprocess_e10s: False
[task 2020-03-29T22:32:13.633Z] 22:32:13     INFO - runtests.py | Running tests: start.
[task 2020-03-29T22:32:13.633Z] 22:32:13     INFO - 
[task 2020-03-29T22:32:13.652Z] 22:32:13     INFO - Application command: /builds/worker/workspace/build/application/firefox/firefox -marionette -foreground -profile /tmp/tmp0avY8M.mozrunner
[task 2020-03-29T22:32:13.660Z] 22:32:13     INFO - runtests.py | Application pid: 1553
[task 2020-03-29T22:32:13.661Z] 22:32:13     INFO - TEST-INFO | started process GECKO(1553)
[task 2020-03-29T22:32:19.027Z] 22:32:19     INFO - GECKO(1553) | 1585521139016	addons.webextension.doh-rollout@mozilla.org	WARN	Loading extension 'doh-rollout@mozilla.org': Reading manifest: Invalid extension permission: networkStatus
[task 2020-03-29T22:32:24.656Z] 22:32:24     INFO - GECKO(1553) | 1585521144648	addons.webextension.screenshots@mozilla.org	WARN	Loading extension 'screenshots@mozilla.org': Reading manifest: Invalid extension permission: mozillaAddons
[task 2020-03-29T22:32:24.657Z] 22:32:24     INFO - GECKO(1553) | 1585521144650	addons.webextension.screenshots@mozilla.org	WARN	Loading extension 'screenshots@mozilla.org': Reading manifest: Invalid extension permission: telemetry
[task 2020-03-29T22:32:24.657Z] 22:32:24     INFO - GECKO(1553) | 1585521144652	addons.webextension.screenshots@mozilla.org	WARN	Loading extension 'screenshots@mozilla.org': Reading manifest: Invalid extension permission: resource://pdf.js/
[task 2020-03-29T22:32:24.658Z] 22:32:24     INFO - GECKO(1553) | 1585521144654	addons.webextension.screenshots@mozilla.org	WARN	Loading extension 'screenshots@mozilla.org': Reading manifest: Invalid extension permission: about:reader*
[task 2020-03-29T22:32:25.747Z] 22:32:25     INFO - GECKO(1553) | 1585521145741	Marionette	TRACE	Marionette enabled
[task 2020-03-29T22:32:26.913Z] 22:32:26     INFO - GECKO(1553) | 1585521146902	Marionette	TRACE	Received observer notification toplevel-window-ready
[task 2020-03-29T22:32:35.939Z] 22:32:35     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:35.940Z] 22:32:35     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.522Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.523Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.523Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.525Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.527Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.528Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.531Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.531Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.531Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.532Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.547Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.548Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.549Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.550Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.551Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.551Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.552Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.552Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.568Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.569Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.569Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:36.569Z] 22:32:36     INFO - GECKO(1553) | ==1610==WARNING: Symbolizer buffer too small
[task 2020-03-29T22:32:51.196Z] 22:32:51     INFO - GECKO(1553) | 1585521171189	Marionette	TRACE	Received observer notification marionette-startup-requested
[task 2020-03-29T22:32:51.197Z] 22:32:51     INFO - GECKO(1553) | 1585521171192	Marionette	TRACE	Waiting until startup recorder finished recording startup scripts...
[task 2020-03-29T22:32:52.318Z] 22:32:52     INFO - GECKO(1553) | 1585521172304	Marionette	TRACE	All scripts recorded.
[task 2020-03-29T22:32:53.210Z] 22:32:53     INFO - GECKO(1553) | 1585521173204	Marionette	INFO	Listening on port 2828
[task 2020-03-29T22:32:53.210Z] 22:32:53     INFO - GECKO(1553) | 1585521173207	Marionette	DEBUG	Marionette is listening
[task 2020-03-29T22:32:53.415Z] 22:32:53     INFO - GECKO(1553) | 1585521173411	Marionette	DEBUG	Accepted connection 0 from 127.0.0.1:33214
[task 2020-03-29T22:32:53.436Z] 22:32:53     INFO - GECKO(1553) | 1585521173431	Marionette	DEBUG	Closed connection 0
[task 2020-03-29T22:32:53.439Z] 22:32:53     INFO - GECKO(1553) | 1585521173436	Marionette	DEBUG	Accepted connection 1 from 127.0.0.1:33216
[task 2020-03-29T22:32:53.480Z] 22:32:53     INFO - GECKO(1553) | 1585521173477	Marionette	DEBUG	1 -> [0,1,"WebDriver:NewSession",{"strictFileInteractability":true}]
[task 2020-03-29T22:32:53.864Z] 22:32:53     INFO - GECKO(1553) | 1585521173856	Marionette	TRACE	[16] Frame script loaded
[task 2020-03-29T22:32:53.901Z] 22:32:53     INFO - GECKO(1553) | 1585521173897	Marionette	TRACE	[16] Frame script registered
[task 2020-03-29T22:32:53.997Z] 22:32:53     INFO - GECKO(1553) | 1585521173990	Marionette	DEBUG	1 <- [1,1,null,{"sessionId":"0f4a4d1a-6389-4120-ac0d-604329c91a23","capabilities":{"browserName":"firefox","browserVersion":"76.0a ... p/tmp0avY8M.mozrunner","moz:shutdownTimeout":360000,"moz:useNonSpecCompliantPointerOrigin":false,"moz:webdriverClick":true}}]
[task 2020-03-29T22:32:54.079Z] 22:32:54     INFO - GECKO(1553) | 1585521174076	Marionette	DEBUG	1 -> [0,2,"Addon:Install",{"path":"/tmp/tmpqvUpfC.zip","temporary":false}]
[task 2020-03-29T22:32:54.972Z] 22:32:54     INFO - GECKO(1553) | 1585521174971	Marionette	DEBUG	1 <- [1,2,null,{"value":"special-powers@mozilla.org"}]
[task 2020-03-29T22:32:55.029Z] 22:32:55     INFO - GECKO(1553) | 1585521175023	Marionette	DEBUG	1 -> [0,3,"Addon:Install",{"path":"/tmp/tmpN3FGSK.zip","temporary":false}]
[task 2020-03-29T22:32:55.433Z] 22:32:55     INFO - GECKO(1553) | 1585521175431	Marionette	DEBUG	1 <- [1,3,null,{"value":"mochikit@mozilla.org"}]
[task 2020-03-29T22:32:55.450Z] 22:32:55     INFO - GECKO(1553) | 1585521175442	Marionette	DEBUG	1 -> [0,4,"Marionette:GetContext",{}]
[task 2020-03-29T22:32:55.450Z] 22:32:55     INFO - GECKO(1553) | 1585521175446	Marionette	DEBUG	1 <- [1,4,null,{"value":"content"}]
[task 2020-03-29T22:32:55.466Z] 22:32:55     INFO - GECKO(1553) | 1585521175457	Marionette	DEBUG	1 -> [0,5,"Marionette:SetContext",{"value":"chrome"}]
[task 2020-03-29T22:32:55.468Z] 22:32:55     INFO - GECKO(1553) | 1585521175461	Marionette	DEBUG	1 <- [1,5,null,{"value":null}]
[task 2020-03-29T22:32:55.476Z] 22:32:55     INFO - GECKO(1553) | 1585521175472	Marionette	DEBUG	1 -> [0,6,"WebDriver:ExecuteScript",{"script":"/* This Source Code Form is subject to the terms of the Mozilla Public\n * License, ... %2Ftmp&cleanupCrashes=true","flavor":"mochitest"}],"filename":"tests/mochitest/runtests.py","sandbox":"default","line":1793}]
[task 2020-03-29T22:32:55.517Z] 22:32:55     INFO - GECKO(1553) | 1585521175511	Marionette	DEBUG	1 <- [1,6,null,{"value":null}]
[task 2020-03-29T22:32:55.797Z] 22:32:55     INFO - GECKO(1553) | 1585521175793	Marionette	DEBUG	1 -> [0,7,"Marionette:SetContext",{"value":"content"}]
[task 2020-03-29T22:32:55.801Z] 22:32:55     INFO - GECKO(1553) | 1585521175796	Marionette	DEBUG	1 <- [1,7,null,{"value":null}]
[task 2020-03-29T22:32:56.162Z] 22:32:56     INFO - GECKO(1553) | 1585521176155	Marionette	DEBUG	1 -> [0,8,"WebDriver:DeleteSession",{}]
[task 2020-03-29T22:32:56.179Z] 22:32:56     INFO - GECKO(1553) | 1585521176171	Marionette	DEBUG	1 <- [1,8,null,{"value":null}]
[task 2020-03-29T22:32:56.256Z] 22:32:56     INFO - runtests.py | Waiting for browser...
[task 2020-03-29T22:32:56.287Z] 22:32:56     INFO - GECKO(1553) | 1585521176279	Marionette	DEBUG	Closed connection 1
[task 2020-03-29T22:32:57.370Z] 22:32:57     INFO - GECKO(1553) | 1585521177361	Marionette	TRACE	[22] Frame script loaded
[task 2020-03-29T22:32:57.710Z] 22:32:57     INFO - GECKO(1553) | 1585521177703	Marionette	ERROR	[22] No reply from Marionette:Register

---

## Comment 1 by orangefactor@bots.tld
*2020-03-30T06:41:49Z*

1 failures in 4773 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-03-23&endday=2020-03-29&tree=all

---

## Comment 2 by orangefactor@bots.tld
*2020-04-06T06:15:19Z*

1 failures in 5015 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-03-30&endday=2020-04-05&tree=all

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2020-04-28T17:02:30Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 4 by orangefactor@bots.tld
*2020-05-04T06:02:58Z*

1 failures in 5423 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-04-27&endday=2020-05-03&tree=all

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2020-05-22T21:45:53Z*

https://treeherder.mozilla.org/logviewer.html#?job_id=303370145&repo=try

---

## Comment 6 by orangefactor@bots.tld
*2020-05-25T06:39:46Z*

1 failures in 4727 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-05-18&endday=2020-05-24&tree=all

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2020-06-16T17:06:58Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 8 by dluca@mozilla.com
*2020-06-28T21:46:06Z*

Recent log:
https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=307804579&repo=autoland&lineNumber=2140

---

## Comment 9 by orangefactor@bots.tld
*2020-06-29T06:51:02Z*

1 failures in 5252 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-06-22&endday=2020-06-28&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2020-07-20T06:11:21Z*

1 failures in 4014 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-07-13&endday=2020-07-19&tree=all

---

## Comment 11 by release-mgmt-account-bot@mozilla.tld
*2020-08-11T17:19:46Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 12 by ncsoregi@mozilla.com
*2020-08-16T07:22:36Z*

https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=313141225&repo=autoland&lineNumber=2884

---

## Comment 13 by orangefactor@bots.tld
*2020-08-17T06:34:23Z*

1 failures in 3601 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1625801&startday=2020-08-10&endday=2020-08-16&tree=all

---

## Comment 14 by release-mgmt-account-bot@mozilla.tld
*2020-09-08T17:03:48Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 15 by a.beingessner@gmail.com
*2021-01-15T17:41:29Z*

Looks like ~RefMessageBodyService just needs to acquire the StaticMutex that guards this value.

---

## Comment 16 by a.beingessner@gmail.com
*2021-01-15T17:41:51Z*

(ran into this in CI today)

---

## Comment 17 by a.beingessner@gmail.com
*2021-01-25T17:40:07Z*

Created attachment 9199054
Bug 1625801 - grab the lock when creating and destroying RefMessageBodyService. r?jstutte

---

## Comment 18 by pulsebot@bmo.tld
*2021-01-26T17:18:42Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/75699b93ac9b
grab the lock when creating and destroying RefMessageBodyService. r=sg

---

## Comment 19 by btara@mozilla.com
*2021-01-27T04:35:44Z*

https://hg.mozilla.org/mozilla-central/rev/75699b93ac9b

---
