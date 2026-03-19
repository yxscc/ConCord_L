# Comments for MOZILLA-1870173

## Comment 0 by apehrson@mozilla.com
*2023-12-14T23:52:01Z*

[`FFmpegVideoEncoder::Shutdown`](https://searchfox.org/mozilla-central/rev/ddde3bbcafabe0fc8a36c660b3b673507d3e3874/dom/media/platforms/ffmpeg/FFmpegVideoEncoder.cpp#234,239) shuts down its `mTaskQueue`. But this `TaskQueue` was injected via the ctor, and in the WebRTC case it is [owned by `WebrtcMediaDataEncoder`](https://searchfox.org/mozilla-central/rev/ddde3bbcafabe0fc8a36c660b3b673507d3e3874/dom/media/webrtc/libwebrtcglue/WebrtcMediaDataEncoderCodec.cpp#105) who created it. What causes the deadlock is that `WebrtcMediaDataEncoder` tries to [use the `TaskQueue` after `FFmpegVideoEncoder` has shut it down](https://searchfox.org/mozilla-central/rev/ddde3bbcafabe0fc8a36c660b3b673507d3e3874/dom/media/webrtc/libwebrtcglue/WebrtcMediaDataEncoderCodec.cpp#311).

---

## Comment 1 by cchang@mozilla.com
*2023-12-14T23:53:40Z*

Created attachment 9368781
Bug 1870173 - Don't shut task queue down in FFmpegVideoEncoder


Since FFmpegVideoEncoder doesn't own the mTaskQueue, it shouldn't shut
it down.

---

## Comment 2 by cchang@mozilla.com
*2023-12-15T00:37:23Z*

Created attachment 9368791
Bug 1870173 - Move ffmpeg version check to ctor



Depends on D196504

---

## Comment 3 by cchang@mozilla.com
*2023-12-15T00:37:27Z*

Created attachment 9368792
Bug 1870173 - Add thread check and log in ProcessReconfigure



Depends on D196514

---

## Comment 4 by pulsebot@bmo.tld
*2023-12-15T20:40:42Z*

Pushed by cchang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4c13e38877f2
Don't shut task queue down in FFmpegVideoEncoder r=media-playback-reviewers,pehrsons,padenot
https://hg.mozilla.org/integration/autoland/rev/66a6c6315f15
Move ffmpeg version check to ctor r=media-playback-reviewers,pehrsons,padenot
https://hg.mozilla.org/integration/autoland/rev/6bfe17b7b9cc
Add thread check and log in ProcessReconfigure r=media-playback-reviewers,pehrsons,padenot

---

## Comment 5 by abutkovits@mozilla.com
*2023-12-16T09:59:48Z*

https://hg.mozilla.org/mozilla-central/rev/4c13e38877f2
https://hg.mozilla.org/mozilla-central/rev/66a6c6315f15
https://hg.mozilla.org/mozilla-central/rev/6bfe17b7b9cc

---
