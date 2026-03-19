# Comments for MOZILLA-1715524

## Comment 0 by aosmond@mozilla.com
*2021-06-09T12:20:30Z*

The following is not thread safe, and when we rasterize blob recordings on WR worker threads, we can conflict:

https://searchfox.org/mozilla-central/rev/79d73b4aff88dd4a0f06dd3789e1148c49b0de60/gfx/2d/FilterNodeSoftware.cpp#1774

This trips tsan failures although since all the threads are writing the same thing, it should be reasonably safe. We need to fix this to green the tree.

---

## Comment 1 by aosmond@mozilla.com
*2021-06-10T20:00:44Z*

Do you have any opinions on how this should be fixed? Mutex? (jrmuizel suggested you)

---

## Comment 2 by mstange.moz@gmail.com
*2021-06-11T14:26:55Z*

Mutex sounds good, yes. Or maybe it should just be written out in its entirety, it's only 256 values. Then it can be put into static storage and doesn't need to be initialized manually.
This is some silly code, really.

---

## Comment 3 by aosmond@mozilla.com
*2021-06-11T15:20:00Z*

Oh good point. We already reserved the static store memory. I'll prep the table in advance. Thanks!

---

## Comment 4 by aosmond@mozilla.com
*2021-06-11T15:21:01Z*

Created attachment 9226543
Bug 1715524 - Make FilterNodeComponentTransferSoftware::GenerateLookupTable identify table dynamic.

---

## Comment 5 by pulsebot@bmo.tld
*2021-06-15T16:25:29Z*

Pushed by aosmond@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a9e81cc4ad25
Make FilterNodeComponentTransferSoftware::GenerateLookupTable identify table dynamic. r=jrmuizel

---

## Comment 6 by csabou@mozilla.com
*2021-06-16T03:41:39Z*

https://hg.mozilla.org/mozilla-central/rev/a9e81cc4ad25

---
