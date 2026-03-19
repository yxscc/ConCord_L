# Comments for MOZILLA-1839235

## Comment 0 by twsmith@mozilla.com
*2023-06-19T20:18:19Z*

Created attachment 9339888
testcase.zip

Found while fuzzing m-c 20230425-c1dc21363c17 (--enable-thread-sanitizer --enable-fuzzing)

To reproduce via Grizzly Replay:
```
$ pip install fuzzfetch grizzly-framework
$ python -m fuzzfetch -t --fuzzing -n firefox
$ python -m grizzly.replay ./firefox/firefox testcase.zip --headless
```

```
WARNING: ThreadSanitizer: data race (pid=18015)
  Write of size 1 at 0x7b4c00010118 by thread T4:
    #0 mozilla::layers::VideoBridgeChild::ActorDestroy(mozilla::ipc::IProtocol::ActorDestroyReason) /builds/worker/checkouts/gecko/gfx/layers/ipc/VideoBridgeChild.cpp:153:12 (libxul.so+0x5a28d99) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #1 mozilla::ipc::IProtocol::DestroySubtree(mozilla::ipc::IProtocol::ActorDestroyReason) /builds/worker/checkouts/gecko/ipc/glue/ProtocolUtils.cpp:588:3 (libxul.so+0x521966d) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #2 mozilla::layers::PVideoBridgeChild::OnChannelError() /builds/worker/workspace/obj-build/ipc/ipdl/PVideoBridgeChild.cpp:322:5 (libxul.so+0x58e28ed) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #3 mozilla::ipc::MessageChannel::NotifyMaybeChannelError(mozilla::ReleasableMonitorAutoLock&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2057:14 (libxul.so+0x51fe876) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #4 mozilla::ipc::MessageChannel::OnNotifyMaybeChannelError() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:2083:3 (libxul.so+0x51feab4) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #5 operator()<> /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1164:18 (libxul.so+0x5214b39) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #6 __invoke_impl<void, (lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x5214b39)
    #7 __invoke<(lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1163:9)> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x5214b39)
    #8 __apply_impl<(lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1678:14 (libxul.so+0x5214b39)
    #9 apply<(lambda at /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1163:9), std::tuple<> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/tuple:1687:14 (libxul.so+0x5214b39)
    #10 apply<mozilla::ipc::MessageChannel, void (mozilla::ipc::MessageChannel::*)()> /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1162:12 (libxul.so+0x5214b39)
    #11 mozilla::detail::RunnableMethodImpl<mozilla::ipc::MessageChannel*, void (mozilla::ipc::MessageChannel::*)(), false, (mozilla::RunnableKind)1>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:1213:13 (libxul.so+0x5214b39)
    #12 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x44a9639) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:343:14 (libxul.so+0x44d3590) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #14 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x44ca8f1) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #15 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #16 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x520289e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #17 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #18 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #19 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #20 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x44c5f59) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #21 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4fbf9) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)

  Previous read of size 1 at 0x7b4c00010118 by thread T7 (mutexes: write M0, write M1):
    #0 CanSend /builds/worker/workspace/obj-build/dist/include/mozilla/layers/VideoBridgeChild.h:61:27 (libxul.so+0x822f953) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #1 mozilla::KnowsCompositorVideo::GetTextureForwarder() /builds/worker/checkouts/gecko/dom/media/ipc/RemoteVideoDecoder.cpp:38:23 (libxul.so+0x822f953)
    #2 mozilla::layers::TextureClient::CreateForYCbCr(mozilla::layers::KnowsCompositor*, mozilla::gfx::IntRectTyped<mozilla::gfx::UnknownUnits> const&, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&, unsigned int, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&, unsigned int, mozilla::StereoMode, mozilla::gfx::ColorDepth, mozilla::gfx::YUVColorSpace, mozilla::gfx::ColorRange, mozilla::gfx::ChromaSubsampling, mozilla::layers::TextureFlags) /builds/worker/checkouts/gecko/gfx/layers/client/TextureClient.cpp:1294:51 (libxul.so+0x583848d) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #3 mozilla::layers::YCbCrTextureClientAllocationHelper::Allocate(mozilla::layers::KnowsCompositor*) /builds/worker/checkouts/gecko/gfx/layers/client/TextureClientRecycleAllocator.cpp:117:10 (libxul.so+0x59c8ea8) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #4 mozilla::layers::TextureClientRecycleAllocator::CreateOrRecycle(mozilla::layers::ITextureClientAllocationHelper&) /builds/worker/checkouts/gecko/gfx/layers/client/TextureClientRecycleAllocator.cpp:186:45 (libxul.so+0x59c968f) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #5 mozilla::layers::SharedPlanarYCbCrImage::CreateEmptyBuffer(mozilla::layers::PlanarYCbCrData const&, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&, mozilla::gfx::IntSizeTyped<mozilla::gfx::UnknownUnits> const&) /builds/worker/checkouts/gecko/gfx/layers/ipc/SharedPlanarYCbCrImage.cpp:124:42 (libxul.so+0x5a1d27a) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #6 mozilla::FFmpegVideoDecoder<46465650>::AllocateTextureClientForImage(AVCodecContext*, mozilla::layers::PlanarYCbCrImage*) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:752:16 (libxul.so+0x84319ea) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #7 mozilla::FFmpegVideoDecoder<46465650>::GetVideoBuffer(AVCodecContext*, AVFrame*, int) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:830:7 (libxul.so+0x8431f8b) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #8 mozilla::GetVideoBufferWrapper(AVCodecContext*, AVFrame*, int) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:620:21 (libxul.so+0x84334b7) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #9 ff_get_buffer /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/decode.c:1528:11 (libmozavcodec.so+0xd8406) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #10 thread_get_buffer_internal /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:915:11 (libmozavcodec.so+0x16305e) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #11 ff_thread_get_buffer /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:924:15 (libmozavcodec.so+0x16305e)
    #12 ff_thread_get_ext_buffer /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:955:11 (libmozavcodec.so+0x163188) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #13 vp8_alloc_frame /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/vp8.c:104:16 (libmozavcodec.so+0x17b636) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #14 vp78_decode_frame /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/vp8.c:2738:16 (libmozavcodec.so+0x17b636)
    #15 ff_vp8_decode_frame /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/vp8.c:2850:12 (libmozavcodec.so+0x17b636)
    #16 frame_worker_thread /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:214:21 (libmozavcodec.so+0x1635dd) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)

  Location is heap block of size 416 at 0x7b4c0000ff80 allocated by thread T4:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:692:5 (firefox-bin+0xb798c) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x1441e8) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x5a27cbf) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #3 mozilla::layers::VideoBridgeChild::Open(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild>&&) /builds/worker/checkouts/gecko/gfx/layers/ipc/VideoBridgeChild.cpp:35:18 (libxul.so+0x5a27cbf)
    #4 CallFunction<0UL, void (*)(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild> &&), mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild> > /builds/worker/checkouts/gecko/ipc/chromium/src/base/task.h:37:3 (libxul.so+0x8215e48) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #5 DispatchTupleToFunction<void (*)(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild> &&), mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild> > /builds/worker/checkouts/gecko/ipc/chromium/src/base/task.h:52:3 (libxul.so+0x8215e48)
    #6 RunnableFunction<void (*)(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild>&&), std::tuple<mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild>>>::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/task.h:323:20 (libxul.so+0x8215e48)
    #7 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x44a9639) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #8 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:343:14 (libxul.so+0x44d3590) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #9 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x44ca8f1) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #10 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #11 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x520289e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #12 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #14 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #15 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x44c5f59) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #16 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4fbf9) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)

  Mutex M0 (0x7b5400030158) created at:
    #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1341:3 (firefox-bin+0xbb030) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #1 ff_pthread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread.c:119:5 (libmozavcodec.so+0x160a25) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #2 init_thread /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:759:11 (libmozavcodec.so+0x162b29) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #3 ff_frame_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:845:15 (libmozavcodec.so+0x162919) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #4 ff_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread.c:78:16 (libmozavcodec.so+0x160891) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #5 avcodec_open2 /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/avcodec.c:309:15 (libmozavcodec.so+0xaa79c) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #6 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:127:7 (libxul.so+0x84281f5) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #7 mozilla::FFmpegVideoDecoder<46465650>::Init() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:584:8 (libxul.so+0x843154e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #8 operator() /builds/worker/checkouts/gecko/dom/media/platforms/wrappers/MediaDataDecoderProxy.cpp:18:33 (libxul.so+0x83d09d3) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #9 mozilla::detail::ProxyFunctionRunnable<mozilla::MediaDataDecoderProxy::Init()::$_0, mozilla::MozPromise<mozilla::TrackInfo::TrackType, mozilla::MediaResult, true>>::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:1696:29 (libxul.so+0x83d09d3)
    #10 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x44a9639) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #11 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:343:14 (libxul.so+0x44d3590) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #12 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x44ca8f1) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #14 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x520289e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #15 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #16 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #17 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #18 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x44c5f59) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #19 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4fbf9) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)

  Mutex M1 (0x7b4000010018) created at:
    #0 pthread_mutex_init /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1341:3 (firefox-bin+0xbb030) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #1 ff_pthread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread.c:119:5 (libmozavcodec.so+0x160a25) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #2 ff_frame_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:822:11 (libmozavcodec.so+0x162853) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #3 ff_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread.c:78:16 (libmozavcodec.so+0x160891) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #4 avcodec_open2 /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/avcodec.c:309:15 (libmozavcodec.so+0xaa79c) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #5 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:127:7 (libxul.so+0x84281f5) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #6 mozilla::FFmpegVideoDecoder<46465650>::Init() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:584:8 (libxul.so+0x843154e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #7 operator() /builds/worker/checkouts/gecko/dom/media/platforms/wrappers/MediaDataDecoderProxy.cpp:18:33 (libxul.so+0x83d09d3) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #8 mozilla::detail::ProxyFunctionRunnable<mozilla::MediaDataDecoderProxy::Init()::$_0, mozilla::MozPromise<mozilla::TrackInfo::TrackType, mozilla::MediaResult, true>>::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:1696:29 (libxul.so+0x83d09d3)
    #9 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x44a9639) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #10 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:343:14 (libxul.so+0x44d3590) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x44ca8f1) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x520289e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #14 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #15 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #16 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #17 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x44c5f59) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #18 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4fbf9) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)

  Thread T4 'MediaSu~isor #1' (tid=18021, running) created by main thread at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xb96bb) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x46c8e) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)
    #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x3bd14) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)
    #3 nsThread::Init(nsTSubstring<char> const&) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:634:18 (libxul.so+0x44c7b15) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #4 nsThreadManager::NewNamedThread(nsTSubstring<char> const&, nsIThreadManager::ThreadCreationOptions, nsIThread**) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadManager.cpp:548:12 (libxul.so+0x44cfbbf) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #5 NS_NewNamedThread(nsTSubstring<char> const&, nsIThread**, already_AddRefed<nsIRunnable>, nsIThreadManager::ThreadCreationOptions) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:175:57 (libxul.so+0x44d84f6) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #6 NS_NewNamedThread /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:167:10 (libxul.so+0x44d27df) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #7 nsThreadPool::PutEvent(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:126:17 (libxul.so+0x44d27df)
    #8 Dispatch /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:380:3 (libxul.so+0x44d4394) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #9 non-virtual thunk to nsThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp (libxul.so+0x44d4394)
    #10 mozilla::SharedThreadPool::Dispatch(already_AddRefed<nsIRunnable>, unsigned int) /builds/worker/workspace/obj-build/dist/include/mozilla/SharedThreadPool.h:73:28 (libxul.so+0x44ab4de) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #11 mozilla::TaskQueue::DispatchLocked(nsCOMPtr<nsIRunnable>&, unsigned int, mozilla::AbstractThread::DispatchReason) /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:122:26 (libxul.so+0x44a8146) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #12 Dispatch /builds/worker/workspace/obj-build/dist/include/mozilla/TaskQueue.h:88:14 (libxul.so+0x821308d) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 mozilla::RemoteDecoderManagerParent::CreateVideoBridgeToOtherProcess(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild>&&) /builds/worker/checkouts/gecko/dom/media/ipc/RemoteDecoderManagerParent.cpp:172:3 (libxul.so+0x821308d)
    #14 mozilla::RDDParent::RecvInitVideoBridge(mozilla::ipc::Endpoint<mozilla::layers::PVideoBridgeChild>&&, bool const&, mozilla::gfx::ContentDeviceData const&) /builds/worker/checkouts/gecko/dom/media/ipc/RDDParent.cpp:194:8 (libxul.so+0x81ed35f) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #15 mozilla::PRDDParent::OnMessageReceived(IPC::Message const&) /builds/worker/workspace/obj-build/ipc/ipdl/PRDDParent.cpp:745:77 (libxul.so+0x823eeb4) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #16 mozilla::ipc::MessageChannel::DispatchAsyncMessage(mozilla::ipc::ActorLifecycleProxy*, IPC::Message const&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1811:25 (libxul.so+0x51fd8df) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #17 mozilla::ipc::MessageChannel::DispatchMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::UniquePtr<IPC::Message, mozilla::DefaultDelete<IPC::Message>>) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1736:9 (libxul.so+0x51fbd08) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #18 mozilla::ipc::MessageChannel::RunMessage(mozilla::ipc::ActorLifecycleProxy*, mozilla::ipc::MessageChannel::MessageTask&) /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1536:3 (libxul.so+0x51fc393) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #19 mozilla::ipc::MessageChannel::MessageTask::Run() /builds/worker/checkouts/gecko/ipc/glue/MessageChannel.cpp:1634:14 (libxul.so+0x51fcf27) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #20 mozilla::RunnableTask::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:555:16 (libxul.so+0x44b0e12) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #21 mozilla::TaskController::DoExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:880:26 (libxul.so+0x44a7111) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #22 mozilla::TaskController::ExecuteNextTaskOnlyMainThreadInternal(mozilla::detail::BaseAutoLock<mozilla::Mutex&> const&) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:704:15 (libxul.so+0x44a55f6) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #23 mozilla::TaskController::ProcessPendingMTTask(bool) /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:491:36 (libxul.so+0x44a59ef) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #24 operator() /builds/worker/checkouts/gecko/xpcom/threads/TaskController.cpp:218:37 (libxul.so+0x44b3d94) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #25 mozilla::detail::RunnableFunction<mozilla::TaskController::TaskController()::$_0>::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.h:548:5 (libxul.so+0x44b3d94)
    #26 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1199:16 (libxul.so+0x44ca6ca) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #27 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #28 mozilla::ipc::MessagePump::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:85:21 (libxul.so+0x5201cae) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #29 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:268:30 (libxul.so+0x52027db) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #30 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #31 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #32 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #33 nsBaseAppShell::Run() /builds/worker/checkouts/gecko/widget/nsBaseAppShell.cpp:148:27 (libxul.so+0x9683633) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #34 XRE_RunAppShell() /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:717:20 (libxul.so+0xc1dfa2f) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #35 mozilla::ipc::MessagePumpForChildProcess::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:235:9 (libxul.so+0x520278a) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #36 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #37 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #38 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #39 XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/nsEmbedFunctions.cpp:652:34 (libxul.so+0xc1df687) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #40 mozilla::BootstrapImpl::XRE_InitChildProcess(int, char**, XREChildData const*) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:67:12 (libxul.so+0xc1ec0b2) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #41 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:57:28 (firefox-bin+0x142071) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #42 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x142071)

  Thread T7 (tid=18024, running) created by thread T5 at:
    #0 pthread_create /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:1048:3 (firefox-bin+0xb96bb) (BuildId: f3807a69ccd315c4506ec662d7b6e737610fda7c)
    #1 init_thread /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:789:11 (libmozavcodec.so+0x162c85) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #2 ff_frame_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread_frame.c:845:15 (libmozavcodec.so+0x162919) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #3 ff_thread_init /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/pthread.c:78:16 (libmozavcodec.so+0x160891) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #4 avcodec_open2 /builds/worker/checkouts/gecko/media/ffvpx/libavcodec/avcodec.c:309:15 (libmozavcodec.so+0xaa79c) (BuildId: aa74fa1cc357a6f0f055f6e1088de95cf967ffbd)
    #5 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:127:7 (libxul.so+0x84281f5) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #6 mozilla::FFmpegVideoDecoder<46465650>::Init() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:584:8 (libxul.so+0x843154e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #7 operator() /builds/worker/checkouts/gecko/dom/media/platforms/wrappers/MediaDataDecoderProxy.cpp:18:33 (libxul.so+0x83d09d3) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #8 mozilla::detail::ProxyFunctionRunnable<mozilla::MediaDataDecoderProxy::Init()::$_0, mozilla::MozPromise<mozilla::TrackInfo::TrackType, mozilla::MediaResult, true>>::Run() /builds/worker/workspace/obj-build/dist/include/mozilla/MozPromise.h:1696:29 (libxul.so+0x83d09d3)
    #9 mozilla::TaskQueue::Runner::Run() /builds/worker/checkouts/gecko/xpcom/threads/TaskQueue.cpp:259:20 (libxul.so+0x44a9639) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #10 nsThreadPool::Run() /builds/worker/checkouts/gecko/xpcom/threads/nsThreadPool.cpp:343:14 (libxul.so+0x44d3590) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #11 nsThread::ProcessNextEvent(bool, bool*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:1193:16 (libxul.so+0x44ca8f1) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #12 NS_ProcessNextEvent(nsIThread*, bool) /builds/worker/checkouts/gecko/xpcom/threads/nsThreadUtils.cpp:479:10 (libxul.so+0x44d0d96) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #13 mozilla::ipc::MessagePumpForNonMainThreads::Run(base::MessagePump::Delegate*) /builds/worker/checkouts/gecko/ipc/glue/MessagePump.cpp:300:20 (libxul.so+0x520289e) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #14 RunInternal /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:370:10 (libxul.so+0x5118368) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #15 RunHandler /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:363:3 (libxul.so+0x5118368)
    #16 MessageLoop::Run() /builds/worker/checkouts/gecko/ipc/chromium/src/base/message_loop.cc:345:3 (libxul.so+0x5118368)
    #17 nsThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/xpcom/threads/nsThread.cpp:391:10 (libxul.so+0x44c5f59) (BuildId: e8bc2e66320be3853e91c5fca6eea580ec86d29e)
    #18 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4fbf9) (BuildId: 16f66ac472409e46454d9cf3c1c22c7afa75bf96)
```

---

## Comment 1 by continuation@gmail.com
*2023-06-20T19:06:28Z*

It looks like a [number of IPDL actors, particularly in layers](https://searchfox.org/mozilla-central/search?q=mcansend%3B&path=), implement there own CanSend functionality. For a few years now, IPC itself has provided a CanSend() method, so assuming these match up closely enough you are probably better off using that. Maybe that would clear up this race? I'm not sure.

---

## Comment 2 by continuation@gmail.com
*2023-06-20T19:10:16Z*

I'd guess that this isn't very exploitable. I assume the worst that happens is that it tries to send when we can't and the IPC system just ignores it. Hopefully VideoBridgeChild doesn't depend on this being completely accurate for memory safety somehow.

---

## Comment 3 by continuation@gmail.com
*2023-06-20T19:31:25Z*

Nika pointed out that this random thread (some MPEG decoder?) is reading the actor via a global variable which can be cleared by a shutdown method, so it could potentially lead to a UAF, so I'll increase the rating. Maybe the complex layer shutdown stuff avoids that somehow?

---

## Comment 4 by mozilla@intuitionlibrary.com
*2023-06-20T21:28:41Z*

Sotaro, would this be something for us or the media team?

---

## Comment 5 by sotaro.ikeda.g@gmail.com
*2023-06-23T01:21:22Z*

I take the bug.

It seems that [VideoBridgeChild::GetSingleton()](https://searchfox.org/mozilla-central/rev/d307d4d9f06dab6d16e963a4318e5e8ff4899141/gfx/layers/ipc/VideoBridgeChild.cpp#56) needs to be similar to [ImageBridgeChild::GetSingleton()](https://searchfox.org/mozilla-central/rev/d307d4d9f06dab6d16e963a4318e5e8ff4899141/gfx/layers/ipc/ImageBridgeChild.cpp#293)

---

## Comment 6 by sotaro.ikeda.g@gmail.com
*2023-06-23T04:55:13Z*

Created attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

---

## Comment 7 by sotaro.ikeda.g@gmail.com
*2023-06-23T05:13:33Z*

Comment on attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: It is hard.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: 52
* **If not all supported branches, which bug introduced the flaw?**: Bug 1316221
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: It is easy.
* **How likely is this patch to cause regressions; how much testing does it need?**: It is not likely to cause a regression. Since fix is borrowed from ImageBridgeChild::GetSingleton(). Automation tests in CI with nightly seem enough.
* **Is Android affected?**: No

---

## Comment 8 by tom@mozilla.com
*2023-07-05T17:11:31Z*

Comment on attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

Approved to uplift and land

---

## Comment 9 by sotaro.ikeda.g@gmail.com
*2023-07-06T00:06:44Z*

Comment on attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

### Beta/Release Uplift Approval Request
* **User impact if declined**: potentially lead to a UAF.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: none
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Implementation is borrowed from  ImageBridgeChild::GetSingleton().
* **String changes made/needed**: none
* **Is Android affected?**: Yes

---

## Comment 10 by ryanvm@gmail.com
*2023-07-06T04:13:33Z*

https://hg.mozilla.org/mozilla-central/rev/67bb53c9cb10

---

## Comment 11 by dsmith@mozilla.com
*2023-07-06T15:35:41Z*

Comment on attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

Approved for 116.0b2

---

## Comment 12 by dsmith@mozilla.com
*2023-07-06T15:52:10Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/0121005c5f0d

---

## Comment 13 by ryanvm@gmail.com
*2023-07-07T16:18:03Z*

Comment on attachment 9340634
Bug 1839235 - Protect VideoBridgeChild's singleton with a StaticMutex

Approved for 115.1esr and 102.14esr.

---

## Comment 14 by pulsebot@bmo.tld
*2023-07-07T16:20:32Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/28afebdab572

---

## Comment 15 by pulsebot@bmo.tld
*2023-07-07T17:19:15Z*

https://hg.mozilla.org/releases/mozilla-esr102/rev/7fe9c6957c76

---
