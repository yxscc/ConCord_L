# Comments for MOZILLA-2005092

## Comment 0 by aosmond@mozilla.com
*2025-12-09T23:55:57Z*

The fix in bug 1973418 was insufficient. We can still race because if this promise when setting up the decoding/encoding process is not ready:
https://searchfox.org/firefox-main/rev/87a1e2a5ca9e692e21e6589ecbbcb29caab79b5f/dom/media/ipc/RemoteMediaManagerChild.cpp#644-656

Then this `Construct` call is not just one dispatch away, it could be indefinite:
https://searchfox.org/firefox-main/rev/87a1e2a5ca9e692e21e6589ecbbcb29caab79b5f/dom/media/ipc/RemoteMediaManagerChild.cpp#683

So when we synchronously create an encoder, we might just call `Init` right away, and `mConstructPromise` is empty because we haven't started constructing yet:
https://searchfox.org/firefox-main/rev/87a1e2a5ca9e692e21e6589ecbbcb29caab79b5f/dom/media/ipc/RemoteMediaDataEncoderChild.cpp#146

Which means we will fail here:
https://searchfox.org/firefox-main/rev/87a1e2a5ca9e692e21e6589ecbbcb29caab79b5f/dom/media/ipc/RemoteMediaDataEncoderParent.cpp#80

---

## Comment 1 by aosmond@mozilla.com
*2025-12-09T23:56:52Z*

This has been causing WebRTC test failures on Android which uses the remote encoders.

---

## Comment 2 by aosmond@mozilla.com
*2025-12-10T00:02:53Z*

Created attachment 9531905
Bug 2005092 - Wait for RemoteMediaDataEncoderChild::Construct to resolve before handling Init.


Construct must be called first, then Init. For synchronously created
encoders, Init may get called first. It is supposed to wait until
Construct is finished, but if Construct hasn't started yet because the
encoding process has yet to be launched, then we will send out the Init
message early, causing us to fail to setup the encoder properly.

This patch makes it so that we never send the Init message until the
response has been received for the Construct message.

---

## Comment 3 by pulsebot@bmo.tld
*2025-12-10T16:00:53Z*

Pushed by aosmond@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/1c2b6611749e
https://hg.mozilla.org/integration/autoland/rev/3bc86c8a35a2
Wait for RemoteMediaDataEncoderChild::Construct to resolve before handling Init. r=media-playback-reviewers,karlt

---

## Comment 4 by imoraru@mozilla.com
*2025-12-10T21:38:40Z*

https://hg.mozilla.org/mozilla-central/rev/3bc86c8a35a2

---
