# Comments for MOZILLA-1277473

## Comment 0 by suro001@gmail.com
*2016-06-02T07:51:00Z*

https://hg.mozilla.org/mozilla-central/file/4d63dde701b47b8661ab7990f197b6b60e543839/dom/media/AudioStream.cpp#l250

It is a data race to share gDumpedAudioCount among threads without synchronization. Chances are there are file name collisions when opening dump files by different AudioStream instances.

---

## Comment 1 by suro001@gmail.com
*2016-06-06T07:22:57Z*

Created attachment 8760140
Bug 1277473 - fix data race in gDumpedAudioCount. .

Review commit: https://reviewboard.mozilla.org/r/57858/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/57858/

---

## Comment 2 by kinetik@flim.org
*2016-06-06T22:00:40Z*

Comment on attachment 8760140
Bug 1277473 - fix data race in gDumpedAudioCount. .

https://reviewboard.mozilla.org/r/57858/#review54918

---

## Comment 3 by suro001@gmail.com
*2016-06-07T03:16:59Z*

Thanks!

---

## Comment 4 by pulsebot@bmo.tld
*2016-06-07T03:17:52Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/b093026fc747
fix data race in gDumpedAudioCount. r=kinetik.

---

## Comment 5 by cbook@mozilla.com
*2016-06-07T15:01:26Z*

https://hg.mozilla.org/mozilla-central/rev/b093026fc747

---
