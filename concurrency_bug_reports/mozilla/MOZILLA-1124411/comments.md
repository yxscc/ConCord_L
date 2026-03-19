# Comments for MOZILLA-1124411

## Comment 0 by khuey@kylehuey.com
*2015-01-21T22:23:35Z*

Created attachment 8552700
Stacks

See the attachment for stacks.  The audio backend appears to have deadlocked itself during shutdown (see the two wasapi threads) and one of them was holding the decoder monitor so that eventually deadlocks the main thread.

---

## Comment 1 by suro001@gmail.com
*2015-01-22T01:11:27Z*

Which wasapi thread was holding the decoder monitor? I can't see it from the stack.

---

## Comment 2 by khuey@kylehuey.com
*2015-01-22T02:00:28Z*

The one calling wasapi_stream_stop.  http://hg.mozilla.org/mozilla-central/annotate/34e2d2bd7ec4/dom/media/AudioSink.cpp#l200

---

## Comment 3 by suro001@gmail.com
*2015-01-22T03:03:31Z*

wasapi_stream_render_loop() stuck in WaitForMultipleObjects while wasapi_stream_stop() stuck in |WaitForSingleObject(stm->thread, INFINITE);| which happened after |SetEvent(stm->shutdown_event);| which should notify wasapi_stream_render_loop()... this is weird.

---

## Comment 4 by khuey@kylehuey.com
*2015-01-22T04:49:00Z*

Yeah, I didn't really understand why the render_loop didn't quit.

---

## Comment 5 by chris@pearce.org.nz
*2015-02-03T21:26:11Z*

Paul/Matthew: Any ideas?

---

## Comment 6 by padenot@mozilla.com
*2015-02-09T14:17:31Z*

I've been re-reading this code, but it looks correct.

We could add a (rather high, like 1000ms) timeout to the WaitForMultipleObject (which is guaranteed to unblock at least every 30ms, and is on a very high priority thread), to see what happens. And maybe adding a assert somewhere where we could get the state of the stream in crash stats or something.

---

## Comment 7 by kinetik@flim.org
*2015-02-09T23:14:03Z*

Paul's idea sounds good to me.

---

## Comment 8 by padenot@mozilla.com
*2015-02-16T15:21:18Z*

Created attachment 8565052
Add timeout when calling WaitForMultipleObjects to wallpaper over a deadlock. r=

---

## Comment 9 by kinetik@flim.org
*2015-02-19T03:13:17Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=07fa6a27780a

---

## Comment 10 by kinetik@flim.org
*2015-02-19T06:35:44Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/c841c87a7791

---

## Comment 11 by ryanvm@gmail.com
*2015-02-20T00:02:11Z*

https://hg.mozilla.org/mozilla-central/rev/c841c87a7791

---
