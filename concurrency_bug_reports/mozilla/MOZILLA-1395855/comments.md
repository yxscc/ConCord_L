# Comments for MOZILLA-1395855

## Comment 0 by suro001@gmail.com
*2017-09-01T08:02:24Z*

mOffset is a main thread only member but ChannelMediaResource::CopySegmentToCache() will run off the main thread when OMT data delivery is enabled.

---

## Comment 1 by suro001@gmail.com
*2017-09-01T08:02:45Z*

http://searchfox.org/mozilla-central/rev/51b3d67a5ec1758bd2fe7d7b6e75ad6b6b5da223/dom/media/MediaResource.cpp#460-461

---

## Comment 2 by suro001@gmail.com
*2017-09-01T08:26:59Z*

Since most accesses to mOffset happen on the main thread, we will dispatch a task to update mOffset on the main thread in ChannelMediaResource::CopySegmentToCache().

---

## Comment 3 by suro001@gmail.com
*2017-09-11T08:37:03Z*

It turns out that we can just remove the member to avoid the data race.

---

## Comment 4 by suro001@gmail.com
*2017-09-11T08:44:16Z*

Created attachment 8906518
Bug 1395855. P1 - remove ChannelMediaResource::mOffset so we have less data race to worry about.

We have MediaCacheStream::mChannelOffset to keep the download positon.
We don't need 2 variables for the same purpose.

Review commit: https://reviewboard.mozilla.org/r/178272/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/178272/

---

## Comment 5 by suro001@gmail.com
*2017-09-11T08:44:16Z*

Created attachment 8906519
Bug 1395855. P2 - store the offset of range request.

So we know what to pass to SetupChannelHeaders()
when the channel is redirected.

Review commit: https://reviewboard.mozilla.org/r/178274/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/178274/

---

## Comment 6 by chris@pearce.org.nz
*2017-09-11T21:58:12Z*

Comment on attachment 8906518
Bug 1395855. P1 - remove ChannelMediaResource::mOffset so we have less data race to worry about.

https://reviewboard.mozilla.org/r/178272/#review183536

---

## Comment 7 by chris@pearce.org.nz
*2017-09-11T21:58:52Z*

Comment on attachment 8906519
Bug 1395855. P2 - store the offset of range request.

https://reviewboard.mozilla.org/r/178274/#review183538

---

## Comment 8 by suro001@gmail.com
*2017-09-12T09:06:21Z*

Thanks!

---

## Comment 9 by pulsebot@bmo.tld
*2017-09-12T09:07:36Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/803f854237c1
P1 - remove ChannelMediaResource::mOffset so we have less data race to worry about. r=cpearce
https://hg.mozilla.org/integration/autoland/rev/951c770131ae
P2 - store the offset of range request. r=cpearce

---

## Comment 10 by aryx.bugmail@gmx-topmail.de
*2017-09-13T09:46:39Z*

https://hg.mozilla.org/mozilla-central/rev/803f854237c1
https://hg.mozilla.org/mozilla-central/rev/951c770131ae

---
