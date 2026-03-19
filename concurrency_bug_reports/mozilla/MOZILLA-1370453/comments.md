# Comments for MOZILLA-1370453

## Comment 0 by suro001@gmail.com
*2017-06-06T06:18:18Z*

http://searchfox.org/mozilla-central/rev/d441cb24482c2e5448accaf07379445059937080/xpcom/threads/MozPromise.h#953-958

MozPromiseRequestHolder is not thread-safe and it is possible for mReceiver->ThenInternal() to trigger resolve/reject callbacks before aRequestHolder.Track() is run.

We should call aRequestHolder.Track() before mReceiver->ThenInternal() to avoid the race condition.

---

## Comment 1 by suro001@gmail.com
*2017-06-07T03:00:52Z*

Created attachment 8875096
Bug 1370453 - fix potential race condition in ThenCommand<>::Track().

http://searchfox.org/mozilla-central/rev/d441cb24482c2e5448accaf07379445059937080/xpcom/threads/MozPromise.h#953-958

MozPromiseRequestHolder is not thread-safe and it is possible for
mReceiver->ThenInternal() to trigger resolve/reject callbacks before
aRequestHolder.Track() is run. We should call aRequestHolder.Track()
before mReceiver->ThenInternal() to avoid the race condition.

Review commit: https://reviewboard.mozilla.org/r/146478/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/146478/

---

## Comment 2 by mozbugz@squelart.com
*2017-06-07T03:16:07Z*

Comment on attachment 8875096
Bug 1370453 - fix potential race condition in ThenCommand<>::Track().

https://reviewboard.mozilla.org/r/146478/#review150468

---

## Comment 3 by suro001@gmail.com
*2017-06-07T03:49:17Z*

Thanks!

---

## Comment 4 by pulsebot@bmo.tld
*2017-06-07T03:50:17Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4d5d122b04ea
fix potential race condition in ThenCommand<>::Track(). r=gerald

---

## Comment 5 by cbook@mozilla.com
*2017-06-08T14:10:04Z*

https://hg.mozilla.org/mozilla-central/rev/4d5d122b04ea

---
