# Comments for MOZILLA-1161416

## Comment 0 by jya-moz@avenard.org
*2015-05-05T05:53:44Z*

Should the decoder failed to be created, the SharedDecoderManager will never attempt to recreate the decoder.

The next call to SharedDecoderManager::SetIdle will deadlock waiting for a DrainComplete() to occur (when it can never arrive)

---

## Comment 1 by jya-moz@avenard.org
*2015-05-05T06:06:58Z*

Created attachment 8601301
Don't wait for a drain complete that will never happen

Two problems here: if MediaDataDecoder::Init() failed we will never attempt to recreate a decoder ever. And if an error occurred in MediaDataDecoder::Drain() SharedDecoderManager::SetIdle still wait for DrainComplete(). This situation can happen when inside a H264/AVC wrapper and platforms where Drain() can return an error.

---

## Comment 2 by suro001@gmail.com
*2015-05-05T06:34:08Z*

When could MediaDataDecoder::Init() fail?

---

## Comment 3 by jya-moz@avenard.org
*2015-05-05T06:38:47Z*

One example is when the decoder is wrapped in an H264Converter. Init() will only be called once we have an SPS which for avc3 content may be delayed.

Additionally, on mac or ffmpeg: init will fail with an incorrect init segment.

Or per bug 1160321, with the user disabling windows media foundation.

---

## Comment 4 by jya-moz@avenard.org
*2015-05-05T06:45:56Z*

I have reproduced the dead lock with youtube. They send two init segments ; the first one cause the decoder 's Init() to fail. In this case we issue error/updateend event to the source buffer. They re-send a new init segment. This time SharedDecoderManager::CreateVideoDecoder() will succeed (as it thinks it already has a decoder) and return a video decoder (though incorrect as it's never been initialized).

From that point on, all call to the video decoder returned by the SharedDecoderManager will fail. If you refresh the page right at that time, on mac (and ffmpeg) SharedDecoderManager::SetIdle() will be called which will wait forever on DrainComplete() -> deadlock.

---

## Comment 5 by jya-moz@avenard.org
*2015-05-05T06:47:13Z*

The deadlock is due to the HTMLMediaElement calling MediaDecoder::NotifyOwnerActivityChanged() , attempt to grab the monitor, which is held by the SharedDecoderManager which is waiting for SetIdle() to complete

---

## Comment 6 by pulsebot@bmo.tld
*2015-05-06T00:00:40Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/5898ca2888e5

---

## Comment 7 by cbook@mozilla.com
*2015-05-06T10:05:12Z*

https://hg.mozilla.org/mozilla-central/rev/5898ca2888e5

---

## Comment 8 by chris@pearce.org.nz
*2015-05-25T10:32:07Z*

*** Bug 1152150 has been marked as a duplicate of this bug. ***

---
