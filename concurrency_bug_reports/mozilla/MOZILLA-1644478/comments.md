# Comments for MOZILLA-1644478

## Comment 0 by valentin.gosu@gmail.com
*2020-06-09T16:02:43Z*

Created attachment 9155333
datarace_stacl..txt

https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=305569607&repo=try&lineNumber=3689

It seems that we have a data race when setting a higher priority for the TRRService channel.

I assume the fix would be to make the priority Atomic.

Since the increased priority didn't actually fix the TRR  performance issue should we also remove [this code](https://searchfox.org/mozilla-central/rev/35b97af64a55d1d30caa4d6e9fabc1a7fbabc509/netwerk/protocol/http/nsHttpTransaction.cpp#1936-1942) ?

---

## Comment 1 by valentin.gosu@gmail.com
*2020-06-09T16:52:54Z*

Created attachment 9155356
Bug 1644478 - Make nsPipeInputStream::mPriority Atomic r=mayhemer

---

## Comment 2 by valentin.gosu@gmail.com
*2020-06-09T16:53:09Z*

Created attachment 9155358
Bug 1644478 - Don't increase priority for TRR service channel r=mayhemer


This was done before using a different thread for the TRR channel
and it didn't actually make a difference in performance, so
maybe we should remove this code.

Depends on D78938

---

## Comment 3 by pulsebot@bmo.tld
*2020-06-10T17:03:54Z*

Pushed by valentin.gosu@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/0d26c935c177
Make nsPipeInputStream::mPriority Atomic r=mayhemer
https://hg.mozilla.org/integration/autoland/rev/2ddc1c822b05
Don't increase priority for TRR service channel r=mayhemer,necko-reviewers

---

## Comment 4 by btara@mozilla.com
*2020-06-10T21:44:32Z*

https://hg.mozilla.org/mozilla-central/rev/0d26c935c177
https://hg.mozilla.org/mozilla-central/rev/2ddc1c822b05

---
