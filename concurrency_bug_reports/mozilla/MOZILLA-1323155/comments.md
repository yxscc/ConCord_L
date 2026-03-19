# Comments for MOZILLA-1323155

## Comment 0 by suro001@gmail.com
*2016-12-13T08:48:18Z*

thenValue->mCompletionPromise [1] might be changed in DoResolveOrReject() [2] on another thread before ThenPromise() returns.

[1] http://searchfox.org/mozilla-central/rev/5ee2bd8800b007d6c120d9521d5bf01131885afb/xpcom/threads/MozPromise.h#634

[2] http://searchfox.org/mozilla-central/rev/5ee2bd8800b007d6c120d9521d5bf01131885afb/xpcom/threads/MozPromise.h#409

---

## Comment 1 by suro001@gmail.com
*2016-12-13T09:02:54Z*

Created attachment 8818213
Bug 1323155 - fix data race in mCompletionPromise.

Review commit: https://reviewboard.mozilla.org/r/98354/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/98354/

---

## Comment 2 by mozbugz@squelart.com
*2016-12-13T10:18:20Z*

Comment on attachment 8818213
Bug 1323155 - fix data race in mCompletionPromise.

https://reviewboard.mozilla.org/r/98354/#review98568

---

## Comment 3 by suro001@gmail.com
*2016-12-13T12:49:00Z*

Thanks!

---

## Comment 4 by pulsebot@bmo.tld
*2016-12-13T12:49:59Z*

Pushed by jwwang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ac3e78fed369
fix data race in mCompletionPromise. r=gerald

---

## Comment 5 by philringnalda@gmail.com
*2016-12-14T03:27:05Z*

https://hg.mozilla.org/mozilla-central/rev/ac3e78fed369

---
