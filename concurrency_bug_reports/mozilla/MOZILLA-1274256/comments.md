# Comments for MOZILLA-1274256

## Comment 0 by jseward@acm.org
*2016-05-19T13:03:58Z*

TSan reports a large number of data races (1781 different instances)
between the layers machinery, in particular
mozilla::layers::MappedYCbCrChannelData::CopyInto and code in the
media/ffvpx subtree; I am not really sure what.  In any case these
races are by far the most frequently occurring races detected by a
complete run of Mochitests on a TSan-enabled build; they are our #1
and #2 races and perhaps some more.

STR: Make a tsan-enabled build, then:

TSAN_OPTIONS=suppressions=/home/sewardj/MOZ/SUPPS/tsan-empty.txt \
   DISPLAY=:1.0 ./mach mochitest --keep-open=no  -f plain \
   dom/media/mediasource/test/test_BufferingWait.html 2>&1 \
     | tee spew-39-tsan-1

---

## Comment 1 by jseward@acm.org
*2016-05-19T13:07:42Z*

Created attachment 8754364
TSan complaints -- one of many

---

## Comment 2 by edwin.bugs@flores.geek.nz
*2016-05-19T13:52:46Z*

This is more of a media playback bug. Throwing it over the fence.

---

## Comment 3 by jya-moz@avenard.org
*2016-05-19T13:56:34Z*

Ronald, it looks like we have xchg_mb_border from media/ffvpx/libavcodec/vp8.c:1490 that continues to write in the buffer that FFmpeg avcodec_decode_video2 have just returned to us via the AVFrame.

It does this write in the FFmpeg's frame_worker_thread while we are copying the data into our own buffer (from our own thread).

How can it be that we have a ffmpeg thread still working with the returned AVFrame?

Would you have some ideas about what's going on? This is using ffvp8 from FFmpeg 3.0.2

---

## Comment 4 by rsbultje@gmail.com
*2016-05-19T14:31:42Z*

Howdy, I have no idea, this shouldn't happen, because if it did, md5s of output frames should be non-deterministic, which is not the case. Have you ever seen the md5 of an output AVFrame become non-deterministic?

---

## Comment 5 by jya-moz@avenard.org
*2016-05-20T14:26:42Z*

Then we can only assume that TSAN got it wrong and doesn't work :) this somehow seems unlikely to me.

Seeing that it's racy, not ever seeing the md5 being incorrect, doesn't mean the probability of the race to never happen is 0.

---

## Comment 6 by rsbultje@gmail.com
*2016-05-20T14:30:17Z*

Right, I don't think it's a race in the sense that we're writing after return, I think it's rather one of these handoff things where we haven't "synced" the threads post-handoff in a way that tsan considers "correct".

For these kind of bugs, the ideal thing to do would be to bring in someone that understands tsan's internals, and have them stare at the code and tell us what synchronization signal we're missing. The threading is clearly "generally correct", since md5s are deterministic as far as we can see.

---

## Comment 7 by jya-moz@avenard.org
*2016-05-20T14:37:05Z*

well, we clearly have a write in one thread (8 bytes) and a read in another, 3/4 of the way in the allocated buffer.

I too have never *seen*, visually that is, a corruption playing those vp8 videos.

---

## Comment 8 by jseward@acm.org
*2016-05-20T14:45:21Z*

(In reply to Ronald S. Bultje from comment #6)
> I think it's rather one of these handoff things where we haven't
> "synced" the threads post-handoff in a way that tsan considers "correct".

I re-tested this with Helgrind, a different race-detection tool that uses
algorithms vaguely similar to, though different from, TSan.  It also reports the
races, except it reports them earlier since it can "see" inside handwritten
assembly, unlike TSan.

It reports the a conflicting write at 
  at 0x21FF34DC: ff_vp8_v_loop_filter16y_mbedge_ssse3
                 (MC-RACE/media/ffvpx/libavcodec/x86/vp8dsp_loopfilter.asm:1577)
  by 0x21F390E3: vp78_decode_mb_row_sliced 
                 (MC-RACE/media/ffvpx/libavcodec/vp8.c:2498)

and a later conflicting read by memcpy, the same as TSan reports
  at 0x4A106EE: memcpy@@GLIBC_2.14 
                (/home/sewardj/VgTRUNK/trunk/helgrind/../shared/vg_replace_strmem.c:1018)
  by 0x643B5C7: mozilla::layers::MappedYCbCrChannelData::CopyInto(mozilla::layers::
                MappedYCbCrChannelData&) (MC-RACE/gfx/layers/client/TextureClient.cpp:1161)

> For these kind of bugs, the ideal thing to do would be to bring
> in someone that understands tsan's internals, and have them
>  stare at the code and tell us what synchronization signal we're
> missing. The threading is clearly "generally correct", since
> md5s are deterministic as far as we can see.

Fair enough.  The critical thing that I need to know is: what is the
synchronisation mechanism by which the thread that does the decoding
tells the graphics thread that the decode is now complete, and so it
can read the decoded buffer.  Can you point me at that?

---

## Comment 9 by jya-moz@avenard.org
*2016-05-20T14:50:49Z*

(In reply to Julian Seward [:jseward] from comment #8)

> Fair enough.  The critical thing that I need to know is: what is the
> synchronisation mechanism by which the thread that does the decoding
> tells the graphics thread that the decode is now complete, and so it
> can read the decoded buffer.  Can you point me at that?

it doesn't work that way.

You call avcodec_decode_video2 with a pointer to a structure and a pointer to an int, when it returns this structure has been set with a pointer to the decoded frame, and the int has been set to a value different to 0.

https://dxr.mozilla.org/mozilla-central/source/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp#234

There is nothing to synchronise, you call a C function, if it has something decoded you do what you need to do with it.

What FFmpeg is doing internally is totally obfuscated to the client.

Also note that there is no graphic thread at play here. While there is gfx related code in the backtrace, it's just because the decoder calls a utility routine to copy the YUV frame.

---

## Comment 10 by jya-moz@avenard.org
*2016-05-20T14:56:22Z*

Note sure this is relevant, but just in case; Ron, I just noticed that the race occurs while we're draining the decoder (this happens when we reach the end of the stream and we have no longer any frames to decode)

Draining is done be calling avcodec_decode_video2 with an AVPacket that has data set to NULL and size set to 0.

All other members of the AVPacket (but the dts) are set to 0.

---

## Comment 11 by jya-moz@avenard.org
*2016-05-20T15:00:11Z*

Julian could you confirm that the race always indicates that we're in the middle of a call to FFmpegVideoDecoder<46465650>::ProcessDrain?

(46465650 is ASCII for FFVP)

---

## Comment 12 by jseward@acm.org
*2016-05-20T15:01:07Z*

(In reply to Jean-Yves Avenard [:jya] from comment #9)
> it doesn't work that way. [..]

Well, ok, maybe I didn't ask quite the right question.  It appears that
somewhere in this -- internally in FFmpeg -- there are two threads 
involved in the decoding, and either there really is a race (which sounds
doubtful, from Ronald's comments about md5sums) or there is no race, but
neither thread checker can observe the synchronisation mechanism that 
these two threads use.

So what I would like to know is, what is that synchronisation mechanism?

---

## Comment 13 by jya-moz@avenard.org
*2016-05-20T15:05:09Z*

I don't know what FFmpeg uses internally, their thread is a typical pthread.

The other thread however is "ours" by that I mean we created it. it's a XPCOM TaskQueue https://dxr.mozilla.org/mozilla-central/source/xpcom/threads/TaskQueue.h which runs over a thread pool.

---

## Comment 14 by rsbultje@gmail.com
*2016-05-20T15:16:15Z*

With frame threading, the application thread is the master thread. It spawns N child threads, each of which takes one frame worth of bitstream data from a input queue. Each thread decodes this frame individually, and this frame (after reconstruction finishes) is placed in a output pointer which is checked by the master. When this value is filled (non-NULL), reconstruction must have completed.

Relevant code: https://ffmpeg.org/doxygen/trunk/pthread__frame_8c_source.html

Relevant functions: master thread: submit_packet (line 310 and on) for input handling, and ff_thread_decode_frame:425 and onwards for output handling.

worker thread: frame_worker_thread (line 128 and on).

I'm seeing your point about flush handling, it's certainly possible there's some incredibly weird interaction between vp8 invisible frames (which don't return output data) and flushing (where we iterate over all worker threads to find remaining output data). I'm not immediately seeing a bug, but that doesn't mean there isn't one. :).

---

## Comment 15 by jseward@acm.org
*2016-05-20T15:22:58Z*

(In reply to Jean-Yves Avenard [:jya] from comment #11)
> Julian could you confirm that the race always indicates that we're in the
> middle of a call to FFmpegVideoDecoder<46465650>::ProcessDrain?

It is hard to be sure (there is a lot of data) but I think (tentatively)
you can assume "yes" on that one.

---

## Comment 16 by jseward@acm.org
*2016-05-21T11:16:17Z*

With the same test case, TSan also reports a number of other races in
pthread_frame.c.  They may or may not be related to the race discussed
above, but they may also be easier to diagnose.  I have not investigated
much other than to identify what structure fields are being raced on.

See at the end for the list of mutexes (the Mxxxxx numbers).

----------------

pthread_frame.c:556:15 in ff_frame_thread_free

Previous read of size 4 at 0x7d1800077f84 by thread T38 (mutexes: write M39433):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:137:60

Write of size 4 at 0x7d1800077f84 by thread T40 (mutexes: write M39087):
  #0 ff_frame_thread_free media/ffvpx/libavcodec/pthread_frame.c:556:15

Race is on fctx->die

----------------

pthread_frame.c:495:22 in ff_thread_await_progress

Previous write of size 4 at 0x7d08000fbfa0 by thread T42 (mutexes: write M39778, write M39779):
  #0 ff_thread_report_progress media/ffvpx/libavcodec/pthread_frame.c:485:21

Read of size 4 at 0x7d08000fbfa0 by thread T41 (mutexes: write M39776):
  #0 ff_thread_await_progress media/ffvpx/libavcodec/pthread_frame.c:495:22

Race is on progress[field]

----------------

pthread_frame.c:485:21 in ff_thread_report_progress

Previous read of size 4 at 0x7d08000fae80 by thread T42 (mutexes: write M39778):
  #0 ff_thread_await_progress media/ffvpx/libavcodec/pthread_frame.c:495:22

Write of size 4 at 0x7d08000fae80 by thread T41 (mutexes: write M39776, write M39777):
  #0 ff_thread_report_progress media/ffvpx/libavcodec/pthread_frame.c:485:21

Race is on progress[field]

----------------

pthread_frame.c:449:22 in ff_thread_decode_frame

Previous write of size 4 at 0x7d5c0009f380 by thread T42 (mutexes: write M39778):
  #0 vp78_decode_frame media/ffvpx/libavcodec/vp8.c:2673:20

Write of size 4 at 0x7d5c0009f380 by thread T40:
  #0 ff_thread_decode_frame media/ffvpx/libavcodec/pthread_frame.c:449:22


Race is on p->got_frame

----------------

pthread_frame.c:440:16 in ff_thread_decode_frame

Previous write of size 4 at 0x7d5c0009f384 by thread T42 (mutexes: write M39778):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:147:19

Read of size 4 at 0x7d5c0009f384 by thread T40:
  #0 ff_thread_decode_frame media/ffvpx/libavcodec/pthread_frame.c:440:16

Race is on p->result

----------------

pthread_frame.c:326:26 in submit_packet

Previous write of size 4 at 0x7d5c0009f388 by thread T42 (mutexes: write M39778, write M39779):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:166:18

Read of size 4 at 0x7d5c0009f388 by thread T40 (mutexes: write M39776):
  #0 submit_packet media/ffvpx/libavcodec/pthread_frame.c:326:26

Race is on p->state

----------------

pthread_frame.c:263:19 in update_context_from_user

Previous read of size 4 at 0x7d64001371fc by thread T41 (mutexes: write M39776):
  #0 ff_thread_report_progress media/ffvpx/libavcodec/pthread_frame.c:481:19

Write of size 4 at 0x7d64001371fc by thread T40:
  #0 update_context_from_user media/ffvpx/libavcodec/pthread_frame.c:263:19

Race is f->owner->debug vs dst->debug

----------------

pthread_frame.c:166:18 in frame_worker_thread

Previous read of size 4 at 0x7d5c0009f1e8 by thread T40:
  #0 submit_packet media/ffvpx/libavcodec/pthread_frame.c:356:19

Write of size 4 at 0x7d5c0009f1e8 by thread T41 (mutexes: write M39776, write M39777):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:166:18

Race is on p->state

----------------
----------------

Mutex M39087 (0x7d2c00078df0) created at:
  #0 pthread_mutex_init
  #1 PR_NewLock nsprpub/pr/src/pthreads/ptsynch.c:145:14
  #2 OffTheBooksMutex ff-O1-linux64-tsan/dist/include/mozilla/Mutex.h:49:13
  #3 mozilla::StaticMutex::Mutex() ff-O1-linux64-tsan/dist/include/mozilla/StaticMutex.h:66
  #4 Lock ff-O1-linux64-tsan/dist/include/mozilla/StaticMutex.h:44:5
  #5 BaseAutoLock ff-O1-linux64-tsan/dist/include/mozilla/Mutex.h:164
  #6 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:57
  #7 mozilla::FFmpegVideoDecoder<46465650>::Init() dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:121:7

Mutex M39433 (0x7d5c0009f4a8) created at:
  #0 pthread_mutex_init
  #1 ff_frame_thread_init media/ffvpx/libavcodec/pthread_frame.c:651:9
  #2 ff_thread_init media/ffvpx/libavcodec/pthread.c:77:16
  #3 avcodec_open2 media/ffvpx/libavcodec/utils.c:1333:15

Mutex M39776 (0x7d5c0009f128) created at:
  #0 pthread_mutex_init
  #1 ff_frame_thread_init media/ffvpx/libavcodec/pthread_frame.c:651:9
  #2 ff_thread_init media/ffvpx/libavcodec/pthread.c:77:16
  #3 avcodec_open2 media/ffvpx/libavcodec/utils.c:1333:15
  #4 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:82:7
 
Mutex M39777 (0x7d5c0009f150) created at:
  #0 pthread_mutex_init
  #1 ff_frame_thread_init media/ffvpx/libavcodec/pthread_frame.c:652:9
  #2 ff_thread_init media/ffvpx/libavcodec/pthread.c:77:16
  #3 avcodec_open2 media/ffvpx/libavcodec/utils.c:1333:15
  #4 mozilla::FFmpegDataDecoder<46465650>::InitDecoder() dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:82:7

Mutex M39778 (0x7d5c0009f2c8) created at:
  #0 pthread_mutex_init
  #1 ff_frame_thread_init media/ffvpx/libavcodec/pthread_frame.c:651:9
  #2 ff_thread_init media/ffvpx/libavcodec/pthread.c:77:16
  #3 avcodec_open2 media/ffvpx/libavcodec/utils.c:1333:15

Mutex M39779 (0x7d5c0009f2f0) created at:
  #0 pthread_mutex_init
  #1 ff_frame_thread_init media/ffvpx/libavcodec/pthread_frame.c:652:9
  #2 ff_thread_init media/ffvpx/libavcodec/pthread.c:77:16
  #3 avcodec_open2 media/ffvpx/libavcodec/utils.c:1333:15

---

## Comment 17 by rsbultje@gmail.com
*2016-05-21T11:30:48Z*

@jseward: I've seen some of these before. I consider them false positives.

---

## Comment 18 by jseward@acm.org
*2016-05-21T11:58:20Z*

(In reply to Ronald S. Bultje from comment #17)
> @jseward: I've seen some of these before. I consider them false positives.

Well, C++11 and C11 say that racey code as has undefined behaviour,
meaning that implementations (compiler and hardware) can assume correct code
is race free.  And so they may produce arbitrary results for code with
races.

https://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 19 by jseward@acm.org
*2016-05-21T12:35:14Z*

I made a bit more analysis of three of them.

----------------

pthread_frame.c:440:16 in ff_thread_decode_frame

Previous write of size 4 at 0x7d5c0009f384 by thread T42 (mutexes: write M39778):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:147:19

Read of size 4 at 0x7d5c0009f384 by thread T40:
  #0 ff_thread_decode_frame media/ffvpx/libavcodec/pthread_frame.c:440:16

Race is on p->result

Writer holds p->mutex
Reader holds no lock

Writer:
   p->result = codec->decode(avctx, p->frame, &p->got_frame, &p->avpkt);
Reader:
   if (p->result < 0)
       err = p->result;

How do we know the reader does not see two different values for p->result here
if the writer's write appears in between the two reads of it?

----------------

pthread_frame.c:495:22 in ff_thread_await_progress

Previous write of size 4 at 0x7d08000fbfa0 by thread T42 (mutexes: write M39778, write M39779):
  #0 ff_thread_report_progress media/ffvpx/libavcodec/pthread_frame.c:485:21

Read of size 4 at 0x7d08000fbfa0 by thread T41 (mutexes: write M39776):
  #0 ff_thread_await_progress media/ffvpx/libavcodec/pthread_frame.c:495:22

Race is on progress[field]

Writer holds p->mutex and p->progess_mutex for some PerThreadContext
Reader holds p->mutex for some other PerThreadContext

No lock consistently protects progress[field].

----------------

pthread_frame.c:556:15 in ff_frame_thread_free

Previous read of size 4 at 0x7d1800077f84 by thread T38 (mutexes: write M39433):
  #0 frame_worker_thread media/ffvpx/libavcodec/pthread_frame.c:137:60

Write of size 4 at 0x7d1800077f84 by thread T40 (mutexes: write M39087):
  #0 ff_frame_thread_free media/ffvpx/libavcodec/pthread_frame.c:556:15

Race is on fctx->die

Reader holds p->mutex whilst accessing p->parent->die
Writer holds FFmpegDataDecoder<LIBAV_VER>::mon (perhaps) whilst accessing
             avctx->internal->thread_ctx->die

No lock consistently protects FrameThreadContext::die.

----------------

---

## Comment 20 by rsbultje@gmail.com
*2016-05-21T12:58:41Z*

@jseward with all due respect, I recommend you read past exchanges on this subject (each of these has been reported before) on ffmpeg-devel@, including those with members of the tsan developer team.

The most direct way to convince me that it is a real bug is to give me any media file that gives an non-deterministic md5 with frame-threading enabled. Any compiler, any platform, any number of threads is fine. Absent non-determinism, there is no bug worth investigating, and quite likely no bug at all. I will certainly not look into it without evidence of non-determinism.

FYI the patch that the tsan developers provided to "fix" one of the "bugs" from your list, incidentally disabled frame-threading altogether. When I brought that up, he said he'd investigate, and he never followed up ever since. If you'd like to work on this: a proper patch can do whatever you want it to do, including fix any warning with any analyzer tool (such as tsan), as long as the code doesn't become substantially more complicated and it doesn't get slower.

Anyway, since you ask. Let's go over p->result. The variable does not _need_ to be protected, since access to the _code_ that accesses the variable is in itself protected by a mutex. So it works like this: thread A waits for B to be ready to decode a frame, then gives it a packet. Then it waits for B to finish decoding it. Thread B decodes packet->frame and holds no mutex while doing so. It stores the result code in p->result. Then it signals it finished decoding and waits for the next packet to come in. Meanwhile, thread A wakes up, releases mutex and reads frame and p->result and returns to the application. When the next packet comes in, it wakes up thread B to start decoding the next one (i.e. this is in a subsequent call to avcodec_decode_video2()) which re-enters its main decoding loop which overwrites p->result. Ergo: no race, even though we hold no lock around p->result. This is very typical code flow and I'm confused why tsan doesn't understand it.

---

## Comment 21 by ajones@mozilla.com
*2016-07-06T04:29:21Z*

Mass change P2 -> P3

---

## Comment 22 by jseward@acm.org
*2016-07-06T14:40:49Z*

(In reply to Ronald S. Bultje from comment #20)
@ Ronald S. Bultje:

I'm trying to understand why TSan complains about this.  Let me ask something
simple.  As far as I can see from looking at pthread_frame.c, the synchronisation
mechanism is constructed entirely from the primitives

  pthread_mutex_{lock,unlock}
  pthread_cond_{wait,signal,broadcast}

and from no others.  In particular, as far as I can see, the code makes no use of,
or mention of, memory fences/barriers or C++11 atomics.

Do I understand correctly?

---

## Comment 23 by rsbultje@gmail.com
*2016-07-06T14:44:21Z*

Yes, but once synchronization has been confirmed, we access variables outside pthread_mutex_lock/unlock blocks (knowing that other threads do not access data at that point). It's a basic producer/consumer pattern, and it seems that in this case, tsan doesn't interpret it correctly.

---

## Comment 24 by jseward@acm.org
*2016-07-06T14:53:44Z*

Well, all I wanted to know was: are those the only primitives involved?
And the answer seems to be "yes".

The reason I ask is that I *believe* that TSan correctly tracks
happens-before dependencies created by uses of pthread_mutex_t
and pthread_cond_t.  If it didn't track ownership handoffs created
by pthread_cond_{signal,wait,broadcast} then it would complain 
immensely about any such producer-consumer patterns that are
created via the pthread_cond_ functions.

---

## Comment 25 by rsbultje@gmail.com
*2016-07-06T14:57:34Z*

Right, but we have asserted very early on that there is no actual bug given the lack of a md5 change in any test, as well as manual analysis of the code. So I think the right thing to do here (for tsan maintainers/developers) is to figure out why it complains about the producer/consumer pattern here.

Without understanding which part of the producer/consumer pattern's thread safety tsan/ffmpeg disagree about, it is impossible to properly fix the bug without changing the intention of the code, be that a bug in ffmpeg or in tsan, right?

---

## Comment 26 by jseward@acm.org
*2016-07-06T15:04:38Z*

I will continue to investigate.

Working with the ffvpx copy in the Firefox tree is cumbersome and slow.
Is there a way that I can take a standalone copy of the library and throw
some test cases through that?  Is there somewhere a guide about how to 
do that?

---

## Comment 27 by rsbultje@gmail.com
*2016-07-07T21:13:05Z*

I think you're asking if you can work with something like ffmpeg (not firefox) configured with something like "--disable-all --enable-ffmpeg --enable-demuxer=ivf (or matroska) --enable-decoder=vp9 --enable-protocol=file --enable-parser=vp9" and then run your tests through ffmpeg the commandline utility, but maybe I'm misunderstanding?

---

## Comment 28 by jseward@acm.org
*2016-07-07T21:31:56Z*

Yes, that's exactly what I'm asking.  In fact I managed to build a standalone
ffmpeg library and "make fate" with it, but I'm not sure if that really runs
many tests on the vp8/9 decoders.  I feel like I need to get some test inputs
from somewhere else and try with them.  Any hints?

---

## Comment 29 by rsbultje@gmail.com
*2016-07-07T21:40:15Z*

make fate-rsync
make fate-list|grep vp9

e.g.
make fate-vp9-2pass-akiyo

---

## Comment 30 by jseward@acm.org
*2016-07-08T10:33:28Z*

I was unable to get any vp9 results from "make fate-list|grep vp9".  But no
matter.  I managed to run it locally like this:

get a ffmpeg-3.0.2 tree, since that's what is in the FX tree

CFLAGS="-g -Og" CXXFLAGS="-g -Og" LDFLAGS="-g -Og" ./configure --prefix=`pwd`/Inst --disable-stripping
make -j8

/bin/rm tmptmp.avi && vTRUNK --tool=helgrind ./ffmpeg -i SAMPLES/vp9-test-vectors/vp90-2-2pass-akiyo.webm tmptmp.avi 2>&1 | tee spew-01-01-hg

This reports races in pthread_frame.c.  So does the DRD race detector (--tool=drd).
I'll investigate a bit more.

---

## Comment 31 by rsbultje@gmail.com
*2016-07-08T10:55:13Z*

For testing, you could also try this:

ffmpeg -threads 2 -i SAMPLES/vp9-test-vectors/vp90-2-2pass-akiyo.webm -f null -

That will omit the encoding portion of your command. By default, it'll use more threads which may complicate the interactions a bit.

---

## Comment 32 by jseward@acm.org
*2016-07-08T11:52:48Z*

(In reply to Ronald S. Bultje from comment #31)
> For testing, you could also try this: [..]

Thanks.  That does make it a bit simpler.

I looked a bit at the first race Helgrind reports.  It seems that
submit_packet in thread 1 reads prev_thread->state of thread 12
without holding either T12's mutex or T12's progress_mutex.

Here's a summary:


First event (this seems OK to me)
==4234== This conflicts with a previous write of size 4 by thread #12
==4234== Locks held: 2, at addresses 0x789A988 0x789A9B0
==4234==    at 0xB3CB5F: frame_worker_thread (libavcodec/pthread_frame.c:166)
165#endif
166        p->state = STATE_INPUT_READY;
167
Thread:  T12
Holds:   T12 p->mutex and T12 p->progress_mutex
Writing: T12 p->state


Second event (doesn't seem right; should we hold T12 p->mutex or T12
p->progress_mutex?)
==4234== Possible data race during read of size 4 at 0x789AA48 by thread #1
==4234== Locks held: 1, at address 0x789A7E8
==4234==    at 0xB3CF0C: submit_packet (libavcodec/pthread_frame.c:326)
325        int err;
326        if (prev_thread->state == STATE_SETTING_UP) {
327            pthread_mutex_lock(&prev_thread->progress_mutex);
Thread:  T1
Holds:   T1  p->mutex
Reading: T12 p->state


Does any of that make sense?

---

## Comment 33 by jseward@acm.org
*2016-07-08T12:00:01Z*

Ah, that is just double-checked locking in submit_packet.  Commenting it out
significantly reduces the number of reported races.

---

## Comment 34 by jseward@acm.org
*2016-07-08T13:29:52Z*

I detected 5 different races, of which I have tentative fixes for 4
so far.  They are:

[1] Double-checked locking in submit_packet

        if (prev_thread->state == STATE_SETTING_UP) {
            pthread_mutex_lock(&prev_thread->progress_mutex);
            while (prev_thread->state == STATE_SETTING_UP)

Fixed: I removed the if


[2] Double-checked locking in ff_thread_decode_frame

        if (p->state != STATE_INPUT_READY) {
            pthread_mutex_lock(&p->progress_mutex);
            while (p->state != STATE_INPUT_READY)

Fixed: I removed the if


[3] Shortcutting in ff_thread_await_progress, kind-of double-checked
    locking

This reads progress[field] without holding a lock, in an attempt to
avoid getting into the pthread_cond_wait loop at the bottom.  It also
uses 'volatile' -- presumably in an attempt to make the racy access
safe somehow.

Fixed: I removed the "|| progress[field] >= n" and got rid of the
volatile qualifier.


[4] Racing on AVCodecContext::debug.

Removing the use of it in ff_thread_await_progress fixes it, but that
changes the functionality.  I need to look more at this.


[5] Racing on FrameThreadContext::die

ff_frame_thread_free sets fctx->die to 1, and frame_worker_thread
has a pthread_cond_wait loop at the start, that looks at it.  Unfortunately
the mutex associated with the condition variable doesn't protect
|die|.  I rewrote the loop like this, so it does:

        while (p->state == STATE_INPUT_READY) {
            pthread_cond_wait(&p->input_cond, &p->mutex);
            if (fctx->die) break;
        }

With these 5 changes in place, neither Helgrind nor DRD reports any
races now.  I am pretty sure that TSan won't either.

---

## Comment 35 by jseward@acm.org
*2016-07-08T13:40:16Z*

Note also, with the above changes it runs clean on DRD and Helgrind with
default settings, but not with --free-is-write=yes.  That flag causes them
to regard calls to free() as writes to the block, which shows up races
where on thread is accessing a block that another thread is freeing.

These show up in a somewhat different part of the system though:

(implied write)
   vp9_decode_frame -> av_frame_unref -> av_buffer_unref 
                    -> buffer_replace -> free

vs read

   vp9_decode_frame -> av_frame_unref -> av_buffer_unref
                    -> buffer_replace

I'll look at that more.

---

## Comment 36 by rsbultje@gmail.com
*2016-07-08T13:40:58Z*

So to summarize:

(5) was fixed by http://git.videolan.org/?p=ffmpeg.git;a=commit;h=4845f0720e38c5baab7baad52bfce1451f1c1639 IIRC (fctx->die doesn't exist anymore) - this patch is from March 1st btw. Which version are you testing?

(4) shouldn't be an issue because debug never changes? It's only ever set during initialization.

(1-3) aren't issues because of the double checking, from my understanding. I agree that tsan may complain but as said before, we really only care about issues that are actual races, and these are confirmed to not be an issue.

So I'm still not sure if current git master has any issues. I'm sorry to be so pedantic about this, but I'm not very thrilled to accept patches to make threading tools happy about non-issues while it makes our code slower.

---

## Comment 37 by jseward@acm.org
*2016-07-08T13:58:19Z*

(In reply to Ronald S. Bultje from comment #36)
> (1-3) aren't issues because of the double checking, from my understanding. I
> agree that tsan may complain but as said before, we really only care about
> issues that are actual races, and these are confirmed to not be an issue.

What's your definition of an "actual race"?  What I report *are* actual
races per C11/C++11.

C11 and C++11 (by implication, not directly) simply disallow double-checked
locking in the case -- as here -- where there is no attempt to ensure correct
memory ordering by the uses of fences and/or atomics.

https://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
gives some background.

Do you know if those shortcuts (1-3) gain any performance?  Do you have a
worst-case scenario that I could test with?

---

## Comment 38 by rsbultje@gmail.com
*2016-07-08T14:10:36Z*

I'm pragmatic, so a race is anything that could - because of threading - cause incorrect decoding, where incorrect could be crashes, security issues, md5 changes or other obviously unwanted behaviour.

ffmpeg is not c11 so I'm not sure what any of that means.

---

## Comment 39 by rsbultje@gmail.com
*2016-07-08T14:34:03Z*

Btw, regarding making state atomic, we (ffmpeg)'ve had that discussion before (probably multiple times) and I don't think I have any objections to that. See e.g.:

https://ffmpeg.org/pipermail/ffmpeg-devel/2016-March/190531.html (and follow-up)

If you prefer state to be atomic (using libavutil's atomic API), then I'd probably accept that patch. However, I don't think it should acquire a lock/mutex. I understand most software projects would simply use the lock/mutex approach. However, I think when it comes to performance, ffmpeg *is* kind of different from most other software projects out there, so what's good for most software might not always be good for ffmpeg.

---

## Comment 40 by jseward@acm.org
*2016-07-08T15:25:54Z*

As far as the double checked locking on state goes, you don't need to use
atomics.  You just need to use the correct acquire and release fences
to ensure both cores involved have a coherent view, as described here:

http://preshing.com/20130930/double-checked-locking-is-fixed-in-cpp11/

That might compile into no-ops on x86, because x86 gives you a TSO
memory consistency model, in which case TSan will shut up and it'll be
fixed with no performance loss on x86.  On other targets -- ARM, in
particular -- I don't *think* you can get to C11 compliance without
a potential performance loss, because ARM gives you a weaker model
by default, and so those fences aren't necessarily going to be no-ops.

For the double checking on progress[field], I don't know.

At least in this aspect, C11 isn't something you can really opt out
of.  Prior to C11/C++11, there was no clear specification about the
meaning of racy code, meaning that the results were implementation
dependent.  Now at least it is specified that racy code is undefined
behaviour, so it's still implementation dependent, but now "officially
so".

Anyway, to get some real numbers, I ran 

./ffmpeg-fixed -threads 10 -i SAMPLES/vp9-test-vectors/vp90-2-2pass-akiyo.webm -f null -

(optimised build, I think, on x86_64 Fedora 23) and collected insn, mem access, 
branch, and global-bus-operation counts with Callgrind, with and without my
changes.  The global-bus-operation counts are the interesting bit.  What
I got is

Before:
   I   refs:      105,398,628
   D   refs:       47,417,957  (25,471,884 rd + 21,946,073 wr)
   Bus ops:           109,874

After
   I   refs:      106,327,828
   D   refs:       47,769,243  (25,683,100 rd + 22,086,143 wr)
   Bus ops:           145,497

So the fixed version is slower.  Peering at the profiles, the extra
million insns probably come from the extra ~40000 pthread_mutex_lock/unlock
calls.

What's interesting though is the change in global bus ops count for 
each of the 3 double-check cases:

  submit_packet + ff_thread_decode_frame: 190 -> 336  (I don't have separate numbers)
  ff_thread_report_progress:              0 -> 35696

What this says to me is that the double checking in submit_packet and
ff_thread_decode_frame gives almost no benefit.  It's the 
ff_thread_report/await_progress pairing where it is a win.

---

## Comment 41 by rsbultje@gmail.com
*2016-07-08T15:32:17Z*

That's probably because progress is checked per-block and updated per-block-line, whereas the others are called per-frame only (i.e. orders of magnitude less).

---

## Comment 42 by jseward@acm.org
*2016-07-11T13:22:19Z*

Created attachment 8769675
WIP patch, do not land

WIP patch that contains all the changes listed in comment 34.  Note that
[4] in comment 34 is a functionality change.  Not suitable for landing.

---

## Comment 43 by jseward@acm.org
*2016-07-11T13:29:18Z*

(In reply to Ronald S. Bultje from comment #41)
> That's probably because progress is checked per-block and updated
> per-block-line, whereas the others are called per-frame only (i.e. orders of
> magnitude less).

Given that, and the other numbers from comment #40, I suspect that 
the only race for which fixing it would cause any measurable performance
loss is on "progress[field]" (viz, [3] in comment 34.)

I wonder how to fix that.

Ronald, is it possible to check it at a reduced rate?  For example, once every
two blocks?

---

## Comment 44 by rsbultje@gmail.com
*2016-07-11T13:37:58Z*

Wouldn't the performance loss go away if you made it use atomics? (At least on x86.) And if you do that for progress anyway, might as well do that for state and then we're all happy? Or am I missing something?

You can check progress as often as you want, but if you check it less often, the performance gain from more threads goes down proportionally (not necessarily linear, though).

Another thing you could do is to "mirror" (i.e. copy) the progress field in a non-atomic variable that is only ever accessed from the worker thread, use that in the non-locked check and only use the thread-shared variable in the locked/atomic check (and copy it after every lock into the "mirror"). It adds some complexity/indirection but it's relatively minor so maybe it's OK.

---

## Comment 45 by jseward@acm.org
*2016-07-11T13:50:03Z*

(In reply to Ronald S. Bultje from comment #44)
> Wouldn't the performance loss go away if you made it use atomics? (At least
> on x86.) And if you do that for progress anyway, might as well do that for
> state and then we're all happy? Or am I missing something?

Well, atomics are not free.  They still imply delays due to monkeying with the
cache coherency protocols, depending what you are doing (loads? stores? arithmetic?)
In this case it's just loads and stores so maybe not so bad.  I'll try.

---

## Comment 46 by jseward@acm.org
*2016-07-18T10:12:31Z*

Created attachment 8771929
bug1274256-2.cset

Minimal patch that *appears* to stop TSan complaining:

* makes PerThreadContext::state atomic

* ff_thread_report_progress, ff_thread_await_progress: treats
  progress[] as an array of atomic ints, and uses
  load-acquire/store-release on them.

* in frame_worker_thread, moves the read of fctx->die so it is
  guarded by p->mutex

No other changes.

---

## Comment 47 by jseward@acm.org
*2016-07-18T10:19:17Z*

:jya, do we have any standard setup/config etc with which I can use Talos
to assess any possible performance loss of video playback in Firefox, 
with this patch?

---

## Comment 48 by jya-moz@avenard.org
*2016-07-18T10:50:51Z*

We do not. I have a bug opened to create tests based on the benchmark class. But no progress has been made.

---

## Comment 49 by rsbultje@gmail.com
*2016-07-18T17:42:42Z*

@jseward: please use libavutil's atomic.h (http://git.videolan.org/?p=ffmpeg.git;a=blob;f=libavutil/atomic.h;h=15906d24c9cb8ba573edf0b55e6eef335b2e59f8;hb=HEAD) API. (It may have to be extended.)

---

## Comment 50 by rsbultje@gmail.com
*2016-07-21T10:53:26Z*

Comment on attachment 8771929
bug1274256-2.cset

Sorry for the spam, I get daily email requests here to review this patch (which I already did) so I'm trying to figure out how to turn that off. To re-iterate the review, please use the libavutil atomic API instead of the C11 one.

---

## Comment 51 by jseward@acm.org
*2016-07-22T09:36:59Z*

Some initial comments on the libavutil atomic API:

[1] It provides atomic store/load for 32-bit ints at sequential
    consistency.  I believe the races on progress[field] can be
    fixed with a weaker and therefore cheaper model, acquire/release.
    Given that the progress[field] cross-thread communication is
    by far the most frequent here, using acq/rel seems to me to 
    be important.

    I could extend the API to provide acq/rel loads and stores
    on gcc targets, but am not sure how to do so for Windows.

    The memory order stuff is pretty confusing.  This is an
    excellent summary:
    https://gcc.gnu.org/wiki/Atomic/GCCMM/AtomicSync

[2] It doesn't provide any replacement for the C11 _Atomic(int)
    type.  That means that all rd+wr points of PerThreadContext::state
    will need to be changed to use avpriv_atomic_int_{get,set}
    (or a variant that is correct for the width of that enum)

    That's doable but inelegant.  Given the performance numbers regarding
    PerThreadContext::state at the end of comment 40, I think making
    PerThreadContext::state is pointless because the double-checked
    locking associated with it buys an unmeasurably small perf gain,
    basically avoiding three global memory operations per decoded
    frame.  And so the simple fix is to remove the DCL.

---

## Comment 52 by rsbultje@gmail.com
*2016-07-22T11:46:44Z*

For (2): why don't you send a patch that does that (and just that) to the ffmpeg-devel mailinglist and we'll see how people respond. Make sure the patch has performance data to back up your claims, i.e. include measurements (average decoding time + stderr over 10+ runs for a video of N frames) on very small video files (320x240 or 176x144) where the global overhead is relatively larger, before+after patch, as well as the analysis you did earlier on expected overhead of removing the double-checking. We'll see what the rest of the maintainers say.

For (1): you can initially implement acq/rel on windows by defining them as the sequential ones and adding a FIXME to the code for anyone interested in that in the future. Then, you can add an additional atomic implementation using C11. Then, compile ffmpeg (ffvpx) for mozilla as C11 and this shouldn't affect you. (I agree this is a bit of work, but as you've pointed out before, it does give a small performance gain so this is worth it.)

---

## Comment 53 by jseward@acm.org
*2016-08-19T13:57:27Z*

Created attachment 8782899
bug1274256-3.cset

:jya, it appears that upstream will eventually fix these and other
races themselves [1][2].  However, it will take some time for those
changes to land, to move into their stable tree, and for us to sync
with it.  In the meantime, how do you feel about taking the attached
patch for our tree?  It does the same as [1] and [2] and also removes
some double-checked locking that has no performance win that I could detect.

From my point of view this would be helpful.  Per comment #0,
these races make it quite a lot more difficult to assess/triage
Mochitest Fx runs on TSan, because they are reported so many times.

[1] https://lists.libav.org/pipermail/libav-devel/2016-July/078480.html
[2] https://lists.libav.org/pipermail/libav-devel/2016-July/078486.html

---

## Comment 54 by jya-moz@avenard.org
*2016-08-21T19:47:54Z*

would have to add sufficient info to easily revert that change once we merge we upstream and get their version.

but for now I think this is fine.

---

## Comment 55 by jseward@acm.org
*2016-09-12T14:44:20Z*

Created attachment 8790281
bug1274256-6.cset

Hmm, even assembling a stopgap patch isn't so easy.  Here's one that
builds on win32, Linux with gcc, Linux with clang, and OSX.

* For all platforms, it adds avpriv_atomic_int_get_acquire
  (load-acquire) and avpriv_atomic_int_set_release (store-release)
  functions.

* For win32/MSVC (media/ffvpx/libavutil/atomic_win32.h) it implements
  them by routing through to atomic_int_{get,set}_win32, which is
  overkill in the memory-fence sense, but should be correct.

* For gcc, the situation is more complex because we need to be able to
  build with gcc-4.8, but 4.8 doesn't offer the necessary atomic
  primitives, and this copy of the library has been configured
  accordingly: HAVE_ATOMICS_NATIVE and HAVE_ATOMIC_COMPARE_EXCHANGE
  are unset.

  To work around that, I had to install a nasty kludge at the top
  of media/ffvpx/libavutil/atomic.h, which overrides the configured
  values for gcc > 4.8 and for clang, but leaves the generated code
  unchanged for gcc <= 4.8.

  This routes avpriv_atomic_int_{get_acquire,set_release} through to
  the real load_acquire/store_release GCC __builtins for gcc > 4.8 and
  clang, and uses the existing scheme via __sync_synchronize() and
  nonatomic loads/stores for gcc <= 4.8.

I verified that this builds with gcc 4.8, 4.9 and 5.3, clang 3.8.0 and
the "house" MSVC version -- 2015 I think.  Here's a try run:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=afa814d521e2

---

## Comment 56 by jya-moz@avenard.org
*2016-09-16T07:53:21Z*

Comment on attachment 8790281
bug1274256-6.cset

Review of attachment 8790281:
-----------------------------------------------------------------

I can only comment on the C part. I'm not fluent enough in gcc atomic operations to comment... maybe froydnj as he wrote our Atomics.h

::: media/ffvpx/libavcodec/pthread_frame.c
@@ +324,5 @@
>      release_delayed_buffers(p);
>  
>      if (prev_thread) {
>          int err;
> +        pthread_mutex_lock(&prev_thread->progress_mutex);

state is now an atomic, why change this code? it would avoid a round of locking/unlocking when state is not STATE_SETTING_IP

@@ +427,5 @@
>      do {
>          p = &fctx->threads[finished++];
>  
> +        pthread_mutex_lock(&p->progress_mutex);
> +        while (p->state != STATE_INPUT_READY)

same as above... why remove the quick test first?

@@ +482,5 @@
>      if (f->owner->debug&FF_DEBUG_THREADS)
>          av_log(f->owner, AV_LOG_DEBUG, "%p finished %d field %d\n", progress, n, field);
>  
>      pthread_mutex_lock(&p->progress_mutex);
> +    avpriv_atomic_int_set_release(&progress[field], n);

this could be done outside the holding of the mutex, reducing the time during which the mutex is held

---

## Comment 57 by jseward@acm.org
*2016-09-20T18:50:02Z*

Created attachment 8793004
bug1274256-7.cset

Here's a different approach.  This is an ultra-minimal patch that
merely aims to stop TSan-enabled builds complaining, and has no effect
on any other targets.  The intention is that this is a stopgap patch
that will be removed when we resync with a TSan-clean upstream.

The patch changes only pthread_frame.c.  It does not change any
control flow or logic.  It merely changes PerThreadContext::state
and the progress[] array in ff_thread_{report,await}_progress, so
that they are genuine atomic ints when build with MOZ_TSAN enabled
and volatile int in all other circumstances.

---

## Comment 58 by jseward@acm.org
*2016-09-21T13:25:02Z*

(In reply to Julian Seward [:jseward] from comment #57)
> Created attachment 8793004
> bug1274256-7.cset

:jya, would you be more happy with an approach like this?

---

## Comment 59 by jya-moz@avenard.org
*2016-09-21T14:36:38Z*

I didn't see anything wrong with your first approach. Just unnecessary locking that you could do without him. 

But if all you need is tonne TSan to be more quiet. Why not

---

## Comment 60 by jseward@acm.org
*2016-09-23T07:11:27Z*

Created attachment 8794086
bug1274256-8.cset

---

## Comment 61 by jseward@acm.org
*2016-09-26T15:22:29Z*

(In reply to Julian Seward [:jseward] from comment #60)
> Created attachment 8794086
> bug1274256-8.cset

Try results: https://treeherder.mozilla.org/#/jobs?repo=try&revision=396cf091b76a

---

## Comment 62 by jya-moz@avenard.org
*2016-09-27T11:49:54Z*

Comment on attachment 8794086
bug1274256-8.cset

Review of attachment 8794086:
-----------------------------------------------------------------

r=me seeing i have my doubt there's an actual problem here...

::: media/ffvpx/libavcodec/pthread_frame.c
@@ +479,5 @@
>  
>  void ff_thread_report_progress(ThreadFrame *f, int n, int field)
>  {
>      PerThreadContext *p;
> +    atomic_int *progress = f->progress ? (atomic_int*)f->progress->data : NULL;

so you have an array of atomics???

how does that work?

That seems to me only papering so that it tricks ASAN in believing it's thread safe...

---

## Comment 63 by rsbultje@gmail.com
*2016-09-27T11:53:52Z*

The array of atomics is for the field-coding that some codecs (notably h264) use. Each field has its own progress integer. Other codecs (like vp8, vp9, which you care about) only ever use the first.

---

## Comment 64 by pulsebot@bmo.tld
*2016-10-06T09:28:31Z*

Pushed by jseward@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/01bf91bcaeb2
TSan: data race gfx/layers/client/TextureClient.cpp:1161 in mozilla::layers::MappedYCbCrChannelData::CopyInto.  r=jyavenard@mozilla.com.

---

## Comment 65 by pulsebot@bmo.tld
*2016-10-06T12:05:00Z*

Backout by cbook@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/0a6dfc47275b
Backed out changeset 01bf91bcaeb2 for reftest crashes

---

## Comment 66 by jya-moz@avenard.org
*2016-10-06T12:36:00Z*

At a guess, making the state structure member a volatile int isn't playing nice with win7

---

## Comment 67 by jseward@acm.org
*2016-10-06T14:59:26Z*

On irc, Carsten said he believes the failure may be unrelated, and instead
due to an incomplete backout of something else earlier in the day.  So I
will re-push it as-is.

---

## Comment 68 by pulsebot@bmo.tld
*2016-10-06T15:50:57Z*

Pushed by jseward@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/f69e779a1903
TSan: data race gfx/layers/client/TextureClient.cpp:1161 in mozilla::layers::MappedYCbCrChannelData::CopyInto.  r=jyavenard@mozilla.com.

---

## Comment 69 by philringnalda@gmail.com
*2016-10-07T03:07:11Z*

https://hg.mozilla.org/mozilla-central/rev/f69e779a1903

---
