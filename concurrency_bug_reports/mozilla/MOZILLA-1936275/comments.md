# Comments for MOZILLA-1936275

## Comment 0 by apehrson@mozilla.com
*2024-12-10T12:57:14Z*

See https://share.firefox.dev/4f9Qu75.

TL;DR

main:
```
__ulock_wait [libsystem_kernel.dylib]
base::Thread::Stop() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/thread.cc]
mozilla::gmp::GMPThreadImpl::Join() [/Users/apehrson/Dev/m-c-2/dom/media/gmp/GMPPlatform.cpp]
OpenH264VideoEncoder::EncodingComplete() [libgmpopenh264.dylib]
mozilla::gmp::GMPVideoEncoderChild::ActorDestroy(mozilla::ipc::IProtocol::ActorDestroyReason) [/Users/apehrson/Dev/m-c-2/dom/media/gmp/GMPVideoEncoderChild.cpp]
mozilla::ipc::IProtocol::ActorDisconnected(mozilla::ipc::IProtocol::ActorDestroyReason)::$_0::operator()(mozilla::ipc::IProtocol*, mozilla::ipc::IProtocol::ActorDestroyReason) const [/Users/apehrson/Dev/m-c-2/ipc/glue/ProtocolUtils.cpp]
mozilla::ipc::IProtocol::ActorDisconnected(mozilla::ipc::IProtocol::ActorDestroyReason) [/Users/apehrson/Dev/m-c-2/ipc/glue/ProtocolUtils.cpp]
mozilla::gmp::PGMPVideoEncoderChild::OnMessageReceived(IPC::Message const&) [/Users/apehrson/Dev/m-c-2/obj-aarch64-apple-darwin24.1.0/ipc/ipdl/PGMPVideoEncoderChild.cpp]
PGMPVideoEncoder::Msg___delete__
mozilla::gmp::PGMPContentChild::OnMessageReceived(IPC::Message const&) [/Users/apehrson/Dev/m-c-2/obj-aarch64-apple-darwin24.1.0/ipc/ipdl/PGMPContentChild.cpp]
mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) [/Users/apehrson/Dev/m-c-2/ipc/glue/MessageChannel.cpp]
mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message> >) [/Users/apehrson/Dev/m-c-2/ipc/glue/MessageChannel.cpp]
mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) [/Users/apehrson/Dev/m-c-2/ipc/glue/MessageChannel.cpp]
mozilla::ipc::MessageChannel::MessageTask::Run() [/Users/apehrson/Dev/m-c-2/ipc/glue/MessageChannel.cpp]
mozilla::RunnableTask::Run() [/Users/apehrson/Dev/m-c-2/xpcom/threads/TaskController.cpp]
mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) [/Users/apehrson/Dev/m-c-2/xpcom/threads/TaskController.cpp]
mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) [/Users/apehrson/Dev/m-c-2/xpcom/threads/TaskController.cpp]
mozilla::TaskController::ProcessPendingMTTask(bool) [/Users/apehrson/Dev/m-c-2/xpcom/threads/TaskController.cpp]
mozilla::TaskController::TaskController()::$_0::operator()() const [/Users/apehrson/Dev/m-c-2/xpcom/threads/TaskController.cpp]
mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThreadUtils.h]
nsThread::ProcessNextEvent(bool, bool*) [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThread.cpp]
NS_ProcessNextEvent(nsIThread*, bool) [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThreadUtils.cpp]
mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) [/Users/apehrson/Dev/m-c-2/ipc/glue/MessagePump.cpp]
MessageLoop::RunInternal() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::RunHandler() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::Run() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
nsBaseAppShell::Run() [/Users/apehrson/Dev/m-c-2/widget/nsBaseAppShell.cpp]
nsAppShell::Run() [/Users/apehrson/Dev/m-c-2/widget/cocoa/nsAppShell.mm]
XRE_RunAppShell() [/Users/apehrson/Dev/m-c-2/toolkit/xre/nsEmbedFunctions.cpp]
mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) [/Users/apehrson/Dev/m-c-2/ipc/glue/MessagePump.cpp]
MessageLoop::RunInternal() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::RunHandler() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::Run() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
XRE_InitChildProcess(int, char**, XREChildData const*) [/Users/apehrson/Dev/m-c-2/toolkit/xre/nsEmbedFunctions.cpp]
XRE_InitChildProcess
main [/Users/apehrson/Dev/m-c-2/ipc/app/MozillaRuntimeMain.cpp]
start [dyld]
(root)
```

GMPThread:
```
__psynch_cvwait [libsystem_kernel.dylib]
mozilla::detail::ConditionVariableImpl::wait(mozilla::detail::MutexImpl&) [/Users/apehrson/Dev/m-c-2/mozglue/misc/ConditionVariable_posix.cpp]
mozilla::detail::ConditionVariableImpl::wait_for(mozilla::detail::MutexImpl&, mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator> const&) [/Users/apehrson/Dev/m-c-2/mozglue/misc/ConditionVariable_posix.cpp]
mozilla::OffTheBooksCondVar::Wait(mozilla::BaseTimeDuration<mozilla::TimeDurationValueCalculator>) [/Users/apehrson/Dev/m-c-2/xpcom/threads/BlockingResourceBase.cpp]
mozilla::OffTheBooksCondVar::Wait() [/Users/apehrson/Dev/m-c-2/xpcom/threads/BlockingResourceBase.cpp]
mozilla::Monitor::Wait() [/Users/apehrson/Dev/m-c-2/obj-aarch64-apple-darwin24.1.0/dist/include/mozilla/Monitor.h]
mozilla::detail::BaseMonitorAutoLock<mozilla::Monitor>::Wait() [/Users/apehrson/Dev/m-c-2/obj-aarch64-apple-darwin24.1.0/dist/include/mozilla/Monitor.h]
mozilla::gmp::GMPSyncRunnable::Post() [/Users/apehrson/Dev/m-c-2/dom/media/gmp/GMPPlatform.cpp]
mozilla::gmp::SyncRunOnMainThread(GMPTask*) [/Users/apehrson/Dev/m-c-2/dom/media/gmp/GMPPlatform.cpp]
OpenH264VideoEncoder::Encode_w(GMPVideoi420Frame*, GMPVideoFrameType) [libgmpopenh264.dylib]
mozilla::gmp::GMPRunnable::Run() [/Users/apehrson/Dev/m-c-2/dom/media/gmp/GMPPlatform.cpp]
mozilla::detail::RunnableMethodArguments<>::apply<mozilla::gmp::GMPRunnable, void (mozilla::gmp::GMPRunnable::*)()>(mozilla::gmp::GMPRunnable*, void (mozilla::gmp::GMPRunnable::*)())::{lambda(auto:1&&)#1}::operator()<>(&&) const [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThreadUtils.h]
std::__1::__invoke[abi:un170006]<mozilla::detail::RunnableMethodArguments<>::apply<std::__1::__invoke[abi:un170006]::gmp::GMPRunnable, void (std::__1::__invoke[abi:un170006]::gmp::*)()>(std::__1::__invoke[abi:un170006]::gmp::GMPRunnable*, void (std::__1::__invoke[abi:un170006]::gmp::*)())::{lambda(auto:1&&)#1}, >(void (std::__1::__invoke[abi:un170006]::gmp::*&&)(), mozilla::detail::RunnableMethodArguments<>::apply<std::__1::__invoke[abi:un170006]::gmp::GMPRunnable, void (std::__1::__invoke[abi:un170006]::gmp::*)()>(std::__1::__invoke[abi:un170006]::gmp::GMPRunnable*, void (std::__1::__invoke[abi:un170006]::gmp::*)())::{lambda(auto:1&&)#1}) [/Users/apehrson/.mozbuild/MacOSX14.4.sdk/usr/include/c++/v1/__type_traits/invoke.h]
ZNSt3__118__apply_tuple_implB8un170006IZN7mozilla6detail23RunnableMethodArgumentsIJEE5applyINS1_3gmp11GMPRunnableEMS7_FvvEEEDcPT_T0_EUlDpOT_E_RNS_5tupleIJEEETpTnmJEEEDcOSA_OSC_NS_15__tuple_indicesIJXspT1_EEEE [/Users/apehrson/.mozbuild/MacOSX14.4.sdk/usr/include/c++/v1/tuple]
std::__1::apply[abi:un170006]<mozilla::detail::RunnableMethodArguments<>::apply<std::__1::apply[abi:un170006]::gmp::GMPRunnable, void (std::__1::apply[abi:un170006]::gmp::*)()>(std::__1::apply[abi:un170006]::gmp::GMPRunnable*, void (std::__1::apply[abi:un170006]::gmp::*)())::{lambda(auto:1&&)#1}, std::__1::tuple<>&>(void (std::__1::apply[abi:un170006]::gmp::*&&)(), mozilla::detail::RunnableMethodArguments<>::apply<std::__1::apply[abi:un170006]::gmp::GMPRunnable, void (std::__1::apply[abi:un170006]::gmp::*)()>(std::__1::apply[abi:un170006]::gmp::GMPRunnable*, void (std::__1::apply[abi:un170006]::gmp::*)())::{lambda(auto:1&&)#1}*&&) [/Users/apehrson/.mozbuild/MacOSX14.4.sdk/usr/include/c++/v1/tuple]
mozilla::detail::RunnableMethodArguments<>::apply<mozilla::gmp::GMPRunnable, void (mozilla::gmp::GMPRunnable::*)()>(mozilla::gmp::GMPRunnable*, void (mozilla::gmp::GMPRunnable::*)()) [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThreadUtils.h]
mozilla::detail::RunnableMethodImpl<mozilla::gmp::GMPRunnable*, void (mozilla::gmp::GMPRunnable::*)(), true, (mozilla::RunnableKind)0, >::Run() [/Users/apehrson/Dev/m-c-2/xpcom/threads/nsThreadUtils.h]
MessageLoop::RunTask(already_AddRefed<nsIRunnable>) [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::DeferOrRunPendingTask(MessageLoop::PendingTask&&) [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::DoWork() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
base::MessagePumpDefault::Run(base::MessagePump::Delegate*) [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_pump_default.cc]
MessagePumpDefault::Run
MessageLoop::RunInternal() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::RunHandler() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
MessageLoop::Run() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/message_loop.cc]
base::Thread::ThreadMain() [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/thread.cc]
ThreadFunc(void*) [/Users/apehrson/Dev/m-c-2/ipc/chromium/src/base/platform_thread_posix.cc]
_pthread_start [libsystem_pthread.dylib]
(root)
```

---

## Comment 1 by aosmond@mozilla.com
*2024-12-10T16:14:29Z*

This happens because we can still have outstanding frames to decode/encode when we try to teardown the OpenH264 objects. It is a bit tricky to solve because in a proper design, we would never sync dispatch from both threads. I can potentially defer shutdown if we believe there are outstanding decodes/encodes....

---

## Comment 2 by aosmond@mozilla.com
*2024-12-10T17:30:52Z*

We actually can't just defer taking down the decoder/encoder until all outstanding frames are dealt with, which would be the simplest solution, because it depends on the shmems staying alive long enough to perform its operations.

---

## Comment 3 by aosmond@mozilla.com
*2024-12-10T18:38:48Z*

I will switch to SharedMemoryBasic. We can then guarantee, without sync messaging the OpenH264 thread, that the memory backing the GMP frame objects sticks around long enough for the encoder/decoder to finish up its outstanding tasks. Once everything is done, we can then finish destroying mVideoEncoder/mVideoDecoder.

---

## Comment 4 by aosmond@mozilla.com
*2024-12-10T22:19:53Z*

There is an alternative that I am writing about here, but I think on further investigation, it isn't ideal.

It appears that when we sync dispatch, if we fail to run the job because we are shutting down already, then we just discard the task:
https://github.com/cisco/openh264/blob/17721565fd8115b4bb13ea044fcb3e509bbc7b91/module/gmp-openh264.cpp#L588

This suggests to me that we could simply choose to track the sync runnables somewhere accessible and then interrupt the loop where we are blocking the GMP thread:
https://searchfox.org/mozilla-central/rev/9783996dbd86f999cab50ea426079a7b10f28a2f/dom/media/gmp/GMPPlatform.cpp#74

This would require us to pass in lambdas that save the state for the current decoder/encoder instance so we know which runnables belong to them, which means we would need a different platform adapter for each decoder/encoder:
https://searchfox.org/mozilla-central/rev/9783996dbd86f999cab50ea426079a7b10f28a2f/dom/media/gmp/GMPLoader.cpp#130

---

## Comment 5 by aosmond@mozilla.com
*2024-12-11T02:57:57Z*

Refining the idea from comment 4, all of the decoders/encoders are independent from one another, so it is generally safe to pull a sync runnable from the queue early, and run it while we have the thread context. We could probably make the encoder shutdown just wait for any outstanding encodes/decodes/resets/drains to finish / issue their sync runnables, pull them out of the queue early, and then when they are all done, finally complete the shutdown. This would be relatively simple and fairly safe given how simple the shutdown paths are state wise.

---

## Comment 6 by aosmond@mozilla.com
*2024-12-11T16:43:37Z*

Created attachment 9442974
Bug 1936275 - Avoid deadlock with GMP decoder/encoder shutdown.


This patch refactors the event queue for messages from the GMP plugin
encoder/decoder worker threads, such that only a single message is
dispatched to the GMP main thread to indicate there is pending work. The
actual tasks are tracked inside an array, which allows us to spin the
GMP main thread on events only from the GMP worker threads.

The reasoning here is that both the GMP main and worker threads are able
to synchronously post to one another. We only synchronously post from
the main thread during shutdown, but will synchronously post from the
worker threads on each frame inside the plugin.

When we call ActorDestroy for GMPVideoEncoderChild and GMPVideoDecoderChild,
we now will spin until all outstanding encodes/decodes, drain and reset
requests have been completed, or we time out. We can determine there are
still outstanding encodes/decodes, even for the failure conditions where
we don't get an explicit message, because the GMP plugin will have freed
our GMPVideoi420Frame and GMPVideoEncodedFrame objects which we track in
GMPVideoHost.

---

## Comment 7 by pulsebot@bmo.tld
*2024-12-17T22:25:08Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f68eccab81ef
Avoid deadlock with GMP decoder/encoder shutdown. r=media-playback-reviewers,alwu

---

## Comment 8 by chorotan@mozilla.com
*2024-12-17T23:24:59Z*

Backed out for causing build bustages at GMPPlatform.cpp. 

[Backout link](https://hg.mozilla.org/integration/autoland/rev/01c68d2d8d7b8901a48b0683b1d74ccbc86fed8a)

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel&revision=f68eccab81ef40ba93b12a12b814881eb53d732b)

[Failure log](https://treeherder.mozilla.org/logviewer?job_id=487333795&repo=autoland&lineNumber=20251)

---

## Comment 9 by pulsebot@bmo.tld
*2024-12-18T17:19:15Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/43ea7c48acf6
Avoid deadlock with GMP decoder/encoder shutdown. r=media-playback-reviewers,alwu

---

## Comment 10 by sstanca@mozilla.com
*2024-12-18T19:42:11Z*

Backed out for causing bp-nu bustages in GMPPlatform.cpp.
* [Backout link](https://hg.mozilla.org/integration/autoland/rev/3b531c313eebdc956d8b33499daafe0d3cf51baf)
* [Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=success%2Cpending%2Crunning%2Ctestfailed%2Cbusted%2Cexception&fromchange=865231390abee470bfed5db682b081b690afb95a&searchStr=linux%2Cx64%2Cplain%2Cbuild-linux64-non-unified%2Fplain%2Cbp-nu&tochange=e75215ee1dbf77b9f31e2627215a83dbc4e17137&selectedTaskRun=ecNQw-06SIO1c4voRSInnA.0) 
* [Failure Log](https://treeherder.mozilla.org/logviewer?job_id=487464875&repo=autoland) 
* Failure line: /builds/worker/checkouts/gecko/dom/media/gmp/GMPPlatform.cpp:166:25: error: use of undeclared identifier 'NewRunnableFunction'; did you mean 'NS_NewRunnableFunction'?

---

## Comment 11 by pulsebot@bmo.tld
*2024-12-18T21:51:26Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ca6305692cfb
Avoid deadlock with GMP decoder/encoder shutdown. r=media-playback-reviewers,alwu

---

## Comment 12 by sstanca@mozilla.com
*2024-12-19T00:20:41Z*

Backed out for causing bp-nu build bustages in GMPVideoDecoderChild.cpp.
* [Backout link](https://hg.mozilla.org/integration/autoland/rev/6d8e6e2962b94f9479654b9fe742366d16745737)
* [Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=pending%2Crunning%2Csuccess%2Ctestfailed%2Cbusted%2Cexception&fromchange=9c4ec733448e8bd27d9a1fae62dc30e37fcfae17&searchStr=linux%2Cx64%2Cplain%2Cbuild-linux64-non-unified%2Fplain%2Cbp-nu&tochange=6d8e6e2962b94f9479654b9fe742366d16745737&selectedTaskRun=bbo0j1nsTVGpwrWIUuTw3g.1) 
* [Failure Log](https://treeherder.mozilla.org/logviewer?job_id=487514511&repo=autoland) 
* Failure line: /builds/worker/checkouts/gecko/dom/media/gmp/GMPVideoDecoderChild.cpp:225:8: error: use of undeclared identifier 'SpinPendingGmpEventsUntil'

---

## Comment 13 by pulsebot@bmo.tld
*2024-12-19T21:19:23Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d2b71796e3f6
Avoid deadlock with GMP decoder/encoder shutdown. r=media-playback-reviewers,alwu

---

## Comment 14 by nfay@mozilla.com
*2024-12-20T09:47:54Z*

https://hg.mozilla.org/mozilla-central/rev/d2b71796e3f6

---
