# Comments for MOZILLA-1181913

## Comment 0 by suro001@gmail.com
*2015-07-09T03:32:53Z*

1. mWritten is written at [1] on the audio thread without decoder monitor held.
2. mWritten is read at [2] on the state machine thread with decoder monitor held.

[1] https://hg.mozilla.org/mozilla-central/file/e7e69cc8c07b/dom/media/AudioSink.cpp#l217
[2] https://hg.mozilla.org/mozilla-central/file/e7e69cc8c07b/dom/media/AudioSink.cpp#l119

---

## Comment 1 by suro001@gmail.com
*2015-07-09T05:39:16Z*

Try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=0ab6968a63bf

---

## Comment 2 by suro001@gmail.com
*2015-07-10T01:35:37Z*

Created attachment 8631935
1181913_fix_mWritten_data_race_v1.patch

Make mWritten an Atomic<int64_t>.

---

## Comment 3 by suro001@gmail.com
*2015-07-10T02:19:27Z*

Thanks for the review!

---

## Comment 4 by pulsebot@bmo.tld
*2015-07-10T05:19:54Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2e5a81baa18b

---

## Comment 5 by cbook@mozilla.com
*2015-07-10T10:21:09Z*

https://hg.mozilla.org/mozilla-central/rev/2e5a81baa18b

---
