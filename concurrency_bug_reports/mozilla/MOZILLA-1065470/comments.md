# Comments for MOZILLA-1065470

## Comment 0 by ted@mielczarek.org
*2014-09-10T16:50:03Z*

Created attachment 8487293
Stacks of all threads

I'm using Firefox Nightly on Windows 7 with e10s enabled. My content process is hung, the stacks for all threads are in the attachment. The main thread is running some video-related code and waiting for a VideoFrameContainer lock:
http://hg.mozilla.org/mozilla-central/annotate/6b8da5940f74/content/media/VideoFrameContainer.cpp#l116


Thread 30b0 is holding some lock in MediaDecoderStateMachine::RenderVideoFrame (probably the one that the main thread is waiting on?):
http://hg.mozilla.org/mozilla-central/annotate/6b8da5940f74/content/media/MediaDecoderStateMachine.cpp#l2537
but waiting on the ShadowLayerForwarder::RemoveTexture lock running destructors at the end of that frame:
http://hg.mozilla.org/mozilla-central/annotate/6b8da5940f74/gfx/layers/ipc/ShadowLayers.cpp#l511

I saved a full memory dump of the process as well if that'd be useful.

---

## Comment 1 by padenot@mozilla.com
*2014-09-10T16:55:55Z*

cc-ing bjacob in case this is e10s related

---

## Comment 2 by nical.bugzilla@gmail.com
*2014-09-11T12:37:53Z*

Hm, so this is happening with OMTC but without async-video. This deadlock would not be possible with async-video because the state machine thread would be waiting on a lock that the ImageBridgeChild thread (rather than the de main thread) would release, and the ImageBridgeChild thread never blocks on the main thread (by design). I am not 100% sure what we really want to fix here in the short term: get async-video enabled on e10s or fix this deadlock? Neither are trivial to fix.

---

## Comment 3 by sotaro.ikeda.g@gmail.com
*2014-09-11T14:49:19Z*

ImageBridge could block main thread. It happens like the following.

ImageBridge Blocks MediaStateMachine thread by holding a monitor/mutex.
Main thread access MediaStateMachine, but the monitor/mutex is still held. Main thread wait until it is released.

---

## Comment 4 by sotaro.ikeda.g@gmail.com
*2014-09-11T14:52:46Z*

The following thread seems to show MediaStateMachine thread is blocked  by ImageBridge.

  27  Id: 4bdc.30b0 Suspend: 1 Teb: fff64000 Unfrozen
ChildEBP RetAddr  
> 06c8f368 755b14ab ntdll!ZwWaitForSingleObject+0x15
> 06c8f3d4 75d41194 KERNELBASE!WaitForSingleObjectEx+0x98
> 06c8f3ec 75d41148 kernel32!WaitForSingleObjectExImplementation+0x75
> 06c8f400 6b120779 kernel32!WaitForSingleObject+0x12
> 06c8f424 6b131868 nss3!_PR_MD_WAIT_CV(struct _MDCVar * cv = 0x08826ca4, struct _MDLock * lock = 0x08826b40, unsigned int timeout = 0xffffffff)+0xc9 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\nsprpub\pr\src\md\windows\w95cv.c @ 250]
> 06c8f444 6b1354eb nss3!_PR_WaitCondVar(struct PRThread * thread = 0x0dc958e0, struct PRCondVar * cvar = 0x00000000, struct PRLock * lock = 0x08826b24, unsigned int timeout = 0xffffffff)+0x58 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\nsprpub\pr\src\threads\combined\prucv.c @ 173]
> 06c8f468 0f84671d nss3!PR_Wait(struct PRMonitor * mon = 0x08826b20, unsigned int ticks = 0xffffffff)+0xdb [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\nsprpub\pr\src\threads\prmon.c @ 294]
> 06c8f47c 0ffa5165 xul!mozilla::ReentrantMonitor::Wait(unsigned int aInterval = 0xffffffff)+0x16 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\obj-firefox\dist\include\mozilla\reentrantmonitor.h @ 92]
> 06c8f4b0 0f7afa3e xul!mozilla::layers::ShadowLayerForwarder::RemoveTexture+0x9a8314 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\gfx\layers\ipc\shadowlayers.cpp @ 520]
> 06c8f4c8 0f657dd5 xul!mozilla::layers::TextureClient::Finalize(void)+0x2e [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\gfx\layers\client\textureclient.cpp @ 501]
> 06c8f4e8 10712fb5 xul!mozilla::AtomicRefCountedWithFinalize<mozilla::layers::TextureClient>::Release(void)+0x35 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\obj-firefox\dist\include\mozilla\layers\atomicrefcountedwithfinalize.h @ 61]
> 06c8f4f4 10712fe3 xul!mozilla::layers::D3D9SurfaceImage::~D3D9SurfaceImage(void)+0x20 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\gfx\layers\d3d9surfaceimage.cpp @ 20]
> 06c8f500 0ff9534c xul!mozilla::layers::D3D9SurfaceImage::`scalar deleting destructor'(void)+0xb
> 06c8f510 0ff9c95c xul!mozilla::layers::Image::Release+0x7c8ebf [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\gfx\layers\imagecontainer.h @ 144]
> 06c8f56c 10475a02 xul!nsRefPtr<mozilla::layers::Image>::~nsRefPtr<mozilla::layers::Image>+0x6caf93 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\obj-firefox\dist\include\nsautoptr.h @ 854]
> 06c8f5a8 10735949 xul!mozilla::MediaDecoderStateMachine::RenderVideoFrame(class mozilla::VideoData * aData = 0x11c99680, class mozilla::TimeStamp aTarget = class mozilla::TimeStamp)+0x59 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachine.cpp @ 2537]
> 06c8f634 10736b09 xul!mozilla::MediaDecoderStateMachine::AdvanceFrame(void)+0x2ae [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachine.cpp @ 2699]
> 06c8f684 1073803b xul!mozilla::MediaDecoderStateMachine::RunStateMachine(void)+0x1e1 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachine.cpp @ 2484]
> 06c8f694 10738191 xul!mozilla::MediaDecoderStateMachine::CallRunStateMachine(void)+0x22 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachine.cpp @ 2989]
> 06c8f6a0 10155321 xul!mozilla::MediaDecoderStateMachine::TimeoutExpired(void * aClosure = 0x1319c000)+0xb [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachine.cpp @ 2996]
> 06c8f6b4 1015537b xul!mozilla::MediaDecoderStateMachineScheduler::TimeoutExpired(int aTimerId = 0n132691442)+0x28 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachinescheduler.cpp @ 160]
> 06c8f6c4 0f672639 xul!`anonymous namespace'::TimerEvent::Run(void)+0x11 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\content\media\mediadecoderstatemachinescheduler.cpp @ 24]
> 06c8f6f4 0f71f945 xul!nsThreadPool::Run(void)+0x199 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\xpcom\threads\nsthreadpool.cpp @ 220]
> 06c8f848 0f7413fd xul!nsThread::ProcessNextEvent(bool aMayWait = false, bool * aResult = 0x06c8f867)+0x365 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\xpcom\threads\nsthread.cpp @ 824]
> 06c8f85c 0f97b667 xul!NS_ProcessNextEvent(class nsIThread * aThread = 0x015d6be0, bool aMayWait = false)+0x2d [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\xpcom\glue\nsthreadutils.cpp @ 265]
> 06c8f88c 0f96f565 xul!mozilla::ipc::MessagePumpForNonMainThreads::Run(class base::MessagePump::Delegate * aDelegate = 0x112dd2e0)+0x70 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\ipc\glue\messagepump.cpp @ 326]
> 06c8f8c4 0f96fca7 xul!MessageLoop::RunHandler(void)+0x51 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\ipc\chromium\src\base\message_loop.cc @ 223]
> 06c8f8e4 0f604603 xul!MessageLoop::Run(void)+0x19 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\ipc\chromium\src\base\message_loop.cc @ 197]
> 06c8f8fc 6b132857 xul!nsThread::ThreadFunc(void * aArg = 0x112dd2e0)+0x87 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\xpcom\threads\nsthread.cpp @ 359]
> 06c8f918 6b1226ff nss3!_PR_NativeRunThread(void * arg = 0x0dc958e0)+0x167 [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\nsprpub\pr\src\threads\combined\pruthr.c @ 419]
> 06c8f924 6bcfc6de nss3!pr_root(void * arg = 0x0dc958e0)+0xf [c:\builds\moz2_slave\m-cen-w32-ntly-000000000000000\build\nsprpub\pr\src\md\windows\w95thred.c @ 90]
> 06c8f95c 6bcfc788 MSVCR100!_callthreadstartex(void)+0x1b [f:\dd\vctools\crt_bld\self_x86\crt\src\threadex.c @ 314]
> 06c8f968 75d4338a MSVCR100!_threadstartex(void * ptd = 0x0081bf60)+0x64 [f:\dd\vctools\crt_bld\self_x86\crt\src\threadex.c @ 292]
> 06c8f974 76f89f72 kernel32!BaseThreadInitThunk+0xe
> 06c8f9b4 76f89f45 ntdll!__RtlUserThreadStart+0x70
> 06c8f9cc 00000000 ntdll!_RtlUserThreadStart+0x1b

---

## Comment 5 by sotaro.ikeda.g@gmail.com
*2014-09-11T14:53:22Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #3)
> ImageBridge could block main thread. It happens like the following.
> 
> ImageBridge Blocks MediaStateMachine thread by holding a monitor/mutex.

Correction:
 ImageBridge Blocks MediaStateMachine thread that holding a monitor/mutex.

---

## Comment 6 by nical.bugzilla@gmail.com
*2014-09-11T15:36:13Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #4)
> The following thread seems to show MediaStateMachine thread is blocked  by
> ImageBridge.
> 

I must be missing something, can you elaborate on this? To me, ShadowLayerForwarder::RemoveTexture indicates that it is blocked on ShadowLayerForwarder which is the main thread's forwarder (not the ImageBridge's). Also I don't see "ImageBridge" anywhere in any of the stack traces.

ImageBridge can block the main thread but is never blocked by the main thread. So if things are blocked by the ImageBridge we should be fine.

---

## Comment 7 by sotaro.ikeda.g@gmail.com
*2014-09-11T16:25:55Z*

(In reply to Nicolas Silva [:nical] from comment #6)
> I must be missing something, can you elaborate on this? To me,
> ShadowLayerForwarder::RemoveTexture indicates that it is blocked on
> ShadowLayerForwarder which is the main thread's forwarder (not the
> ImageBridge's). Also I don't see "ImageBridge" anywhere in any of the stack
> traces.

My explanation is just about that a lock could be nested like ImageBridge->MediaStateMachine->MainThread.

---

## Comment 8 by ted@mielczarek.org
*2014-09-29T14:16:00Z*

This is a huge dogfood bug for me with e10s testing. I hit this constantly. I hit it playing a YouTube video today.

---

## Comment 9 by nical.bugzilla@gmail.com
*2014-09-29T14:28:42Z*

(In reply to Ted Mielczarek [:ted.mielczarek] from comment #8)
> This is a huge dogfood bug for me with e10s testing. I hit this constantly.
> I hit it playing a YouTube video today.

Are the prefs layers.async-video-enabled and layers.async-video-oop-enabled set to true (I don't remember which affect e10s in which case)? if not you should enable them. We don't ship OMTC without async-video anywhere and I don't think we ever will, my impression is that this is caused by using OMTC without async-video. The ImageBridgeChild thread never blocks on anything other than the compositor thread, so there is no reason it should be part of a deadlock, or we have much bigger problems (compositor being blocked by anything would be bad).

---

## Comment 10 by ted@mielczarek.org
*2014-09-29T14:34:23Z*

They're both set to their default values in my profile:
layers.async-video.enabled;true
layers.async-video-oop.enabled;false

I'll enable the latter and see if that makes this problem go away. If we don't intend to ship in this configuration then we should flip that pref, otherwise users are going to have a bad time.

---

## Comment 11 by lassey@chromium.org
*2014-10-09T21:32:23Z*

Ted, can you give better steps here?

---

## Comment 12 by ted@mielczarek.org
*2014-10-10T14:20:59Z*

I've never found clear STR, I would just hit this at seemingly random times while browsing. I haven't experienced it since flipping the layers.async-video-oop.enabled pref, so maybe we just need to do that?

---

## Comment 13 by jmathies@mozilla.com
*2014-10-14T20:13:30Z*

At this point we can't track on this since we don't have good str. So we'll keep this around but not block on it (yet).

---

## Comment 14 by nical.bugzilla@gmail.com
*2014-10-20T15:49:16Z*

Bug 1027365 should have fixed this. Feel free to reopen if the problem still occurs.

---

## Comment 15 by mak@mozilla.com
*2014-10-31T09:54:15Z*

*** Bug 1067313 has been marked as a duplicate of this bug. ***

---
