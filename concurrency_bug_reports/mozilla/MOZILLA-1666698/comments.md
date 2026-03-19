# Comments for MOZILLA-1666698

## Comment 0 by jya-moz@avenard.org
*2020-09-23T06:46:19Z*

Saw this while working on bug 1595994.

When running the test media-source/mediasource-changetype-play-without-codecs-parameter.html and with the Windows H264 decodering running in the RDD process we will crash as locking the texture will timeout.

The reason for this is a combination of factors where when running outside of the GPU process we will always use a SyncObjectClient to synchronise the structures, and reusing the same device across all decoders.

While following bug 1595994 the h264 decoding will be done in the RDD, today it is possible for the decoding to be done in the content process.
This will be the case on system where the GPU process is disabled such as with Windows 8 and earlier.

The reason for this is that when copying the decoded surface into a new one, we use a SyncObjectClient that will lock the device. All those SyncObjectClient use the same HANDLE.
So with AMD, we will lock the same device, using the same HANDLE across multiple thread and multiple processes.

And we see deadlocks.

---

## Comment 1 by jya-moz@avenard.org
*2020-09-23T07:55:22Z*

Created attachment 9177303
Bug 1666698 - Only synchronise textures after a copy serially. r?mattwoodrow


Attempt to lock textures from the same D3D11 devices on multiple threads at once can lead to deadlocks as observed with AMD cards.

---

## Comment 2 by pulsebot@bmo.tld
*2020-09-24T02:18:29Z*

Pushed by jyavenard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1e467d7ca5ff
Only synchronise textures after a copy serially. r=mattwoodrow

---

## Comment 3 by dluca@mozilla.com
*2020-09-24T09:39:31Z*

https://hg.mozilla.org/mozilla-central/rev/1e467d7ca5ff

---
