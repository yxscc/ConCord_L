# Comments for MOZILLA-1861252

## Comment 0 by twsmith@mozilla.com
*2023-10-25T20:14:26Z*

Found while fuzzing m-c 20231023-0dce3814f2ad (--enable-thread-sanitizer --enable-fuzzing)

Unfortunately a reliable test case is unavailable.

```
WARNING: ThreadSanitizer: data race (pid=46085)
  Read of size 8 at 0x7f2500367ad0 by thread T13:
    #0 operator! /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:350:36 (libxul.so+0x33fb812) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #1 GetMainThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:622:7 (libxul.so+0x33fb812)
    #2 NS_GetMainThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:199:50 (libxul.so+0x33fb812)
    #3 NS_DispatchToMainThreadQueue(already_AddRefed<nsIRunnable>&&, mozilla::EventQueuePriority) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:301:17 (libxul.so+0x33fb812)
    #4 Gecko_StyleSheet_FinishAsyncParse /builds/worker/checkouts/gecko/layout/style/GeckoBindings.cpp:1409:3 (libxul.so+0x805e2d4) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #5 geckoservo::stylesheet_loader::AsyncStylesheetParser::parse::hff197a2a57079be9 /builds/worker/checkouts/gecko/servo/ports/geckolib/stylesheet_loader.rs:149:13 (libxul.so+0xb5e7f2b) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #6 geckoservo::glue::Servo_StyleSheet_FromUTF8BytesAsync::_$u7b$$u7b$closure$u7d$$u7d$::h9b29872848415462 /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:1620:13 (libxul.so+0xb5e7d86) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #7 _$LT$core..panic..unwind_safe..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::h6f86834386270880 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/panic/unwind_safe.rs:271:9 (libxul.so+0xb5e7d86)
    #8 std::panicking::try::do_call::ha6766bd5cad6d4cd /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:500:40 (libxul.so+0xb5e7d86)
    #9 std::panicking::try::hd6a2a3b8813f681c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:464:19 (libxul.so+0xb5e7d86)
    #10 std::panic::catch_unwind::hbe33f3ffd5246a99 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:142:14 (libxul.so+0xb5e7d86)
    #11 rayon_core::unwind::halt_unwinding::h633334d288898fba /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/unwind.rs:17:5 (libxul.so+0xb5e7d86)
    #12 rayon_core::registry::Registry::catch_unwind::ha49b46192feffa4f /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:366:27 (libxul.so+0xb5e7d86)
    #13 rayon_core::spawn::spawn_job::_$u7b$$u7b$closure$u7d$$u7d$::h807f9b1646713314 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/spawn/mod.rs:97:13 (libxul.so+0xb5e7d86)
    #14 _$LT$rayon_core..job..HeapJob$LT$BODY$GT$$u20$as$u20$rayon_core..job..Job$GT$::execute::h1433713847074262 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:169:9 (libxul.so+0xb5e7d86)
    #15 rayon_core::job::JobRef::execute::h21aca1efbf65494e /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/job.rs:64:9 (libxul.so+0xbb58657) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #16 rayon_core::registry::WorkerThread::execute::h6c8d598498547d89 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:859:13 (libxul.so+0xbb58657)
    #17 rayon_core::registry::WorkerThread::wait_until_cold::h905a255f5ae700a5 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:793:26 (libxul.so+0xbb58657)
    #18 rayon_core::registry::WorkerThread::wait_until::he04b8e37734b5a02 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:768:13 (libxul.so+0xbb59fc6) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #19 rayon_core::registry::WorkerThread::wait_until_out_of_work::h4b267787b40c5085 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:817:9 (libxul.so+0xbb59fc6)
    #20 rayon_core::registry::main_loop::hbf8c0ad5e8d1635d /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:922:5 (libxul.so+0xbb59fc6)
    #21 rayon_core::registry::ThreadBuilder::run::h083d351b971160ec /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:52:18 (libxul.so+0xbb59fc6)
    #22 style::global_style_data::thread_spawn::_$u7b$$u7b$closure$u7d$$u7d$::h17bff90e50ec34bb /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:75:34 (libxul.so+0xbe83d5e) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #23 std::sys_common::backtrace::__rust_begin_short_backtrace::h2f683c268a976b4d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/backtrace.rs:135:18 (libxul.so+0xbe83d5e)
    #24 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::_$u7b$$u7b$closure$u7d$$u7d$::hda9bbeb282a5c9b1 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:529:17 (libxul.so+0xbe83c3b) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #25 _$LT$core..panic..unwind_safe..AssertUnwindSafe$LT$F$GT$$u20$as$u20$core..ops..function..FnOnce$LT$$LP$$RP$$GT$$GT$::call_once::hc0765d30bfd3c13c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/panic/unwind_safe.rs:271:9 (libxul.so+0xbe83c3b)
    #26 std::panicking::try::do_call::h4dc1cf10d52a1e05 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:500:40 (libxul.so+0xbe83c3b)
    #27 std::panicking::try::ha4f5099b746830dd /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panicking.rs:464:19 (libxul.so+0xbe83c3b)
    #28 std::panic::catch_unwind::h7535e896b8c29c91 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/panic.rs:142:14 (libxul.so+0xbe83c3b)
    #29 std::thread::Builder::spawn_unchecked_::_$u7b$$u7b$closure$u7d$$u7d$::h22a6b8d5a7b3ef7b /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:528:30 (libxul.so+0xbe83c3b)
    #30 core::ops::function::FnOnce::call_once$u7b$$u7b$vtable.shim$u7d$$u7d$::h500184f92464c4b2 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5 (libxul.so+0xbe83c3b)
    #31 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::hbdf0503cafc15926 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1993:9 (libxul.so+0xbcf7db7) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #32 _$LT$alloc..boxed..Box$LT$F$C$A$GT$$u20$as$u20$core..ops..function..FnOnce$LT$Args$GT$$GT$::call_once::h7375913b5587c2c8 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/alloc/src/boxed.rs:1993:9 (libxul.so+0xbcf7db7)
    #33 std::sys::unix::thread::Thread::new::thread_start::hf9a6fa962cd161fe /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:108:17 (libxul.so+0xbcf7db7)

  Previous write of size 8 at 0x7f2500367ad0 by main thread:
    #0 assign_assuming_AddRef /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:71:13 (libxul.so+0x33f1b5d) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #1 operator= /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:188:5 (libxul.so+0x33f1b5d)
    #2 nsThreadManager::ReleaseMainThread() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:465:15 (libxul.so+0x33f1b5d)
    #3 mozilla::ShutdownXPCOM(nsIServiceManager*) /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:676:26 (libxul.so+0x342b9dc) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #4 NS_ShutdownXPCOM /builds/worker/checkouts/gecko/xpcom/build/XPCOMInit.cpp:571:10 (libxul.so+0x342b625) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #5 mozilla::dom::ContentProcess::CleanUp() /builds/worker/checkouts/gecko/dom/ipc/ContentProcess.cpp:189:3 (libxul.so+0x75ce1e3) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #6 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:660:16 (libxul.so+0xa002591) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #7 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xa00e9a2) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #8 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x15be42) (BuildId: 233602cab2b91d32315bb105ada2a18d854a57ae)
    #9 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x15be42)

  Location is global 'nsThreadManager::get()::sInstance' of size 120 at 0x7f2500367ab0 (libxul.so+0xcf82ad0)

  Thread T13 'StyleThread#1' (tid=52259, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1020:3 (firefox-bin+0xd2f8b) (BuildId: 233602cab2b91d32315bb105ada2a18d854a57ae)
    #1 std::sys::unix::thread::Thread::new::ha801b79860a397ee /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys/unix/thread.rs:87:19 (libxul.so+0xbcf7a84) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #2 std::thread::Builder::spawn_unchecked_::h9b61b48e3572b149 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:563:17 (libxul.so+0xbe8305c) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #3 std::thread::Builder::spawn_unchecked::h08367315d93c4075 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:457:32 (libxul.so+0xbe8305c)
    #4 std::thread::Builder::spawn::h5656dbdc0adbd36c /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/thread/mod.rs:389:18 (libxul.so+0xbe8305c)
    #5 style::global_style_data::thread_spawn::h641cb38e482f7dfd /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:75:25 (libxul.so+0xbe8305c)
    #6 core::ops::function::FnMut::call_mut::h4ea07d08e3cc9ce9 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:166:5 (libxul.so+0xbe8305c)
    #7 _$LT$rayon_core..registry..CustomSpawn$LT$F$GT$$u20$as$u20$rayon_core..registry..ThreadSpawn$GT$::spawn::h420fb506624c58dd /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:126:9 (libxul.so+0xbe8305c)
    #8 rayon_core::registry::Registry::new::h970f1cea182e75e7 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/registry.rs:303:29 (libxul.so+0xbe8305c)
    #9 rayon_core::thread_pool::ThreadPool::build::hbdf4111afcb99254 /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/thread_pool/mod.rs:69:24 (libxul.so+0xbe8305c)
    #10 rayon_core::ThreadPoolBuilder$LT$S$GT$::build::h418d6fcce71760ce /builds/worker/checkouts/gecko/third_party/rust/rayon-core/src/lib.rs:261:9 (libxul.so+0xbe8305c)
    #11 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__static_ref_initialize::h944dd9e9ce6510f3 /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:197:18 (libxul.so+0xbe8305c)
    #12 core::ops::function::FnOnce::call_once::h1e976840b2a9e8b1 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5 (libxul.so+0xbe8305c)
    #13 lazy_static::lazy::Lazy$LT$T$GT$::get::_$u7b$$u7b$closure$u7d$$u7d$::had7837b2400886d1 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:31:29 (libxul.so+0xbe8305c)
    #14 std::sync::once::Once::call_once::_$u7b$$u7b$closure$u7d$$u7d$::hb4b474667d19e351 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:149:41 (libxul.so+0xbe8305c)
    #15 std::sys_common::once::futex::Once::call::hff75d66e4be62a87 /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sys_common/once/futex.rs:124:21 (libxul.so+0xbe8305c)
    #16 std::sync::once::Once::call_once::h1500750397cbb54d /builds/worker/fetches/rustc/lib/rustlib/src/rust/library/std/src/sync/once.rs:149:9 (libxul.so+0xb5e8f26) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #17 lazy_static::lazy::Lazy$LT$T$GT$::get::hf0054c9ed8400ae0 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/inline_lazy.rs:30:9 (libxul.so+0xb5e8f26)
    #18 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::__stability::h850e9d594e869e02 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:142:26 (libxul.so+0xb5e8f26)
    #19 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$core..ops..deref..Deref$GT$::deref::heac47f98d044f15b /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:144:17 (libxul.so+0xb5e8f26)
    #20 _$LT$style..global_style_data..STYLE_THREAD_POOL$u20$as$u20$lazy_static..LazyStatic$GT$::initialize::h682500b329d11882 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:149:26 (libxul.so+0xb5e8f26)
    #21 lazy_static::initialize::h16573859b040dca3 /builds/worker/checkouts/gecko/third_party/rust/lazy_static/src/lib.rs:214:5 (libxul.so+0xb5e8f26)
    #22 style::global_style_data::StyleThreadPool::get_thread_handles::h18ef3544df16c298 /builds/worker/checkouts/gecko/servo/components/style/global_style_data.rs:129:9 (libxul.so+0xb5e8f26)
    #23 Servo_ThreadPool_GetThreadHandles /builds/worker/checkouts/gecko/servo/ports/geckolib/glue.rs:1635:5 (libxul.so+0xb5e8f26)
    #24 mozilla::dom::ContentChild::ConfigureThreadPerformanceHints(mozilla::hal::ProcessPriority const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:4700:7 (libxul.so+0x75547c7) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #25 mozilla::dom::ContentChild::ConfigureThreadPerformanceHints(mozilla::hal::ProcessPriority const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:4700:7 (libxul.so+0x75547c7) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #26 mozilla::dom::ContentChild::RecvNotifyProcessPriorityChanged(mozilla::hal::ProcessPriority const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:2785:3 (libxul.so+0x75540f1) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #27 mozilla::dom::PContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PContentChild.cpp:11799:80 (libxul.so+0x76ce3ff) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #28 mozilla::dom::ContentChild::OnMessageReceived(IPC::Message const&) /builds/worker/checkouts/gecko/dom/ipc/ContentChild.cpp:3727:25 (libxul.so+0x7558740) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #29 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1800:25 (libxul.so+0x3ef0b0f) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #30 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1725:9 (libxul.so+0x3eef208) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #31 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1525:3 (libxul.so+0x3eef813) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #32 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1623:14 (libxul.so+0x3ef0157) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #33 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:549:16 (libxul.so+0x33d4572) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #34 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:876:26 (libxul.so+0x33cb07f) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #35 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:699:15 (libxul.so+0x33c9776) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #36 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:485:36 (libxul.so+0x33c9b6f) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #37 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:214:37 (libxul.so+0x33d7477) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #38 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x33d7477)
    #39 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1198:16 (libxul.so+0x33ecf05) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #40 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:480:10 (libxul.so+0x33f36b4) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #41 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:107:5 (libxul.so+0x3ef4b96) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #42 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x3ef55eb) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #43 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3e6ef28) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #44 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3e6ef28)
    #45 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3e6ef28)
    #46 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x7d34a83) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #47 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:721:20 (libxul.so+0xa00291f) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #48 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x3ef559a) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #49 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x3e6ef28) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #50 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x3e6ef28)
    #51 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x3e6ef28)
    #52 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:656:34 (libxul.so+0xa002580) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #53 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xa00e9a2) (BuildId: 65121638b8a844f5a66f04c37670d48300d182c3)
    #54 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x15be42) (BuildId: 233602cab2b91d32315bb105ada2a18d854a57ae)
    #55 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x15be42)
```

---

## Comment 1 by continuation@gmail.com
*2023-10-25T21:23:35Z*

This looks like a race with XPCOM shutdown and we won't run this code in shutdown.

---

## Comment 2 by continuation@gmail.com
*2023-10-25T21:23:56Z*

...in opt builds I mean.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2023-11-09T12:08:02Z*

The severity field is not set for this bug.
:emilio, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity.py).

---

## Comment 4 by emilio@crisal.io
*2023-11-09T12:13:52Z*

NS_GetMainThread isn't thread safe even during shutdown? That seems problematic but it is a more general issue than just CSS, and it seems limited to opt builds so...

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2023-11-24T12:11:25Z*

The severity field is not set for this bug.
:nika, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity.py).

---

## Comment 6 by nika@thelayzells.com
*2023-11-24T16:18:32Z*

(In reply to Emilio Cobos Álvarez (:emilio) from comment #4)
> NS_GetMainThread isn't thread safe even during shutdown? That seems problematic but it is a more general issue than just CSS, and it seems limited to opt builds so...

Unfortunately this is correct. After XPCOM is shut down, it is no longer safe to try to access the main thread from off-main-thread, meaning that other background non-XPCOM threads shouldn't be trying to access it at [this point](https://searchfox.org/mozilla-central/rev/66d0e3cac02896d0249c6077742411722e6333f0/xpcom/build/XPCOMInit.cpp#669). We've made sure all XPCOM threads are shut down by then, meaning that the only threads which should hit this are non-XPCOM threads which call XPCOM APIs. It's worth noting that in browser process release builds, we set the `fastShutdownStage` pref such that we exit just before reaching this point.

We unfortunately can't keep the `nsThread` alive all the way through shutdown, as that would trip shutdown leaks detection, and we can't guard it by a mutex, as we have code which accesses a raw pointer to the main thread without taking a reference, as that's generally safe outside of late shutdown (and changing this would be very difficult).

I have considered some options in the past for improving the situation here to make it less of a footgun, including making a static singleton wrapper type for the main thread which tries to proxy calls to the real `nsThread` (this is scary because folks do stuff like `static_cast<nsThread*>`, and the `nsIThread` & friends API is not super small), or splitting the type up such that it doesn't contain any leak-checked types, allowing us to keep it alive all the way through shutdown without bothering the leak checker (`nsThread` is unfortunately a fairly complex object, making that quite difficult).

:emilio, do you know why stylo threads would be still running this late during shutdown, and is there a way we could get them to shut down before this point to avoid this issue going forward? Even if getting the main thread was safe here, we'd still be leaking the runnable we dispatch to it (as we've stopped executing main thread runnables at this point). Perhaps we should be making sure to `Servo_ShutdownThreadPool();` before we release the main thread reference, or moving when we release the main thread reference a bit later in `ShutdownXPCOM` such that it happens after that point to further reduce the number of threads which could be active after the main thread object has been destroyed? (we'd probably need to drop the `#ifdef NS_FREE_PERMANENT_DATA` around shutting down the servo thread pool, and rely on the early exits to avoid waiting late during shutdown like this).

It would be somewhat nice if we could delay destroying the main thread's `nsThread` object right before the end of `ShutdownXPCOM`, so it was after both `TaskController` and the servo thread pools have been shut down (e.g. around https://searchfox.org/mozilla-central/rev/66d0e3cac02896d0249c6077742411722e6333f0/xpcom/build/XPCOMInit.cpp#808). Leaving a ni? for :jstutte who might remember if there's a reason this isn't possible.

---

## Comment 7 by emilio@crisal.io
*2023-11-24T17:30:45Z*

> :emilio, do you know why stylo threads would be still running this late during shutdown, and is there a way we could get them to shut down before this point to avoid this issue going forward?

Generally any stylesheet parse task that has arrived during shutdown could be running.

> Perhaps we should be making sure to Servo_ShutdownThreadPool(); before we release the main thread reference

That is an option, though I don't think we should be blocking shutdown on parsing arbitrary stylesheets that we probably are not going to end up using.

An alternative would be to make the parse tasks cancellable, and cancel them during shutdown, but that doesn't seem trivial either.

---

## Comment 8 by jstutte@mozilla.com
*2023-11-25T07:07:16Z*

I think post-poning the `ShutdownMainThread();` even further in general feels right, after all we are on the main thread here and we are still going to tell other threads to orderly shut down with all kinds of possible reactions. The impact in release should not be there due to fast shutdown.

If we try this there might be a question wether we should have some more `NS_ProcessPendingEvents` in between until we get to `ShutdownMainThread();` then.

I'll take a closer look at what would happen if we do this. However. the more we post-pone, the less this check will ever be able to catch, of course. The only alternative I can think of right now would be removing the assertion but just returning false from the dispatch to tell the caller "this will not be executed anymore, do not hope for any result". Unfortunately we also know that many dispatches are done without ever checking the return value...

---

## Comment 9 by jstutte@mozilla.com
*2023-11-30T11:06:23Z*

From a short test it seems I cannot easily move the main thread shutdown to happen after the CC shutdown, as we then try to use the CC during the next `ProcessPendingMTTTask` round.

We currently have the sequence:

- [AppShutdown::AdvanceShutdownPhase(ShutdownPhase::XPCOMShutdownFinal);](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/xpcom/build/XPCOMInit.cpp#642)
- shutdown `JSExecutionManager`, `servicemanager`
- [AbstractThread::ShutdownMainThread();](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/xpcom/build/XPCOMInit.cpp#670)
- shutdown `nsDirectoryService`, `mozJSModuleLoader`
- [nsCycleCollector_shutdown(shutdownCollect);](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/xpcom/build/XPCOMInit.cpp#695)
- [AppShutdown::AdvanceShutdownPhase(ShutdownPhase::CCPostLastCycleCollection);](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/xpcom/build/XPCOMInit.cpp#699) **This is when fast shutdown currently kicks in**
- Shutdown some other things, in particular some non-XPCOM threads that might try to dispatch back to our main thread, still

I think we do not want to happen those other thread shutdowns earlier (although they would kind of fit into the concept of phase `XPCOMShutdownThreads`) as that would make them happen before we enter fast shutdown. And we probably cannot anticipate fast shutdown to `XPCOMShutdownThreads` as we are unsure if that's stable enough, yet.

For this specific case there seems to be an easy ad-hoc fix, though. We can just check our shutdown state before doing [NS_DispatchToMainThreadQueue](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/layout/style/GeckoBindings.cpp#1417,1499) in layout gecko bindings. And if we want to avoid noise, we can do so probably for earlier phases, too.

---

## Comment 10 by jstutte@mozilla.com
*2023-11-30T11:34:47Z*

Created attachment 9366258
Bug 1861252 - Avoid dispatching to the main thread during shutdown from Gecko_LoadStyleSheetAsync and Gecko_StyleSheet_FinishAsyncParse. r?#layout


We might be able to anticipate this check to an even earlier shutdown phase, but that should go together with a more in-depth check which other processing could better be aborted/interrupted. For now we just want to avoid late dispatches to the main thread.

---

## Comment 11 by jstutte@mozilla.com
*2023-11-30T13:22:27Z*

> For this specific case there seems to be an easy ad-hoc fix, though. We can just check our shutdown state before doing [NS_DispatchToMainThreadQueue](https://searchfox.org/mozilla-central/rev/12ea2c521cdd071a6d25b0894f31f8f23b18b76a/layout/style/GeckoBindings.cpp#1417,1499) in layout gecko bindings. And if we want to avoid noise, we can do so probably for earlier phases, too.

We can get away with just anticipating the servo shutdown. It is already limited to be executed in leak checking builds only, so it will not interfere with release at all.

---

## Comment 12 by jstutte@mozilla.com
*2023-11-30T13:23:39Z*

Created attachment 9366267
Bug 1861252 - Anticipate servo thread pool shutdown in leak checking builds. r?#xpcom-reviewers

---

## Comment 13 by continuation@gmail.com
*2023-11-30T14:28:37Z*

> From a short test it seems I cannot easily move the main thread shutdown to happen after the CC shutdown

Moving things after the shutdown CC is a bad idea in general. I've looked at a number of leaks recently where some cyclic data structure was held alive via some static reference, and then released after the last CC.

---

## Comment 14 by pulsebot@bmo.tld
*2023-11-30T15:32:45Z*

Pushed by jstutte@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fc56a4f263cd
Anticipate servo thread pool shutdown in leak checking builds. r=xpcom-reviewers,emilio

---

## Comment 15 by nfay@mozilla.com
*2023-12-01T09:57:22Z*

https://hg.mozilla.org/mozilla-central/rev/fc56a4f263cd

---

## Comment 16 by release-mgmt-account-bot@mozilla.tld
*2023-12-01T12:04:45Z*

The patch landed in nightly and beta is affected.
:jstutte, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox121` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 17 by jstutte@mozilla.com
*2023-12-01T12:24:20Z*

> is this bug important enough to require an uplift?

This patch does not affect what happens in release, so no.

And it might not even heal all possible cases, we'll see.

---
