# Comments for MOZILLA-1436637

## Comment 0 by eoger@mozilla.com
*2018-02-08T04:00:09Z*

In Service#observe(), we are awaiting on sync() to finish [0].
In Service#sync(), we are awaiting on observe() to finish [1].
You can see the problem: if we receive two push notifications at the same time that notify of "sync:collection_changed", we might end up in a deadlock and sync will not work until Firefox is restarted.


[0] https://searchfox.org/mozilla-central/rev/84cea84b12145d752e50ddca6be5462c38510e35/services/sync/modules/service.js#432
[1] https://searchfox.org/mozilla-central/rev/84cea84b12145d752e50ddca6be5462c38510e35/services/sync/modules/service.js#1102

Patch to follow.

---

## Comment 1 by eoger@mozilla.com
*2018-02-08T04:20:12Z*

Created attachment 8949273
Bug 1436637 - Revert back to a sync observer in Service.

Review commit: https://reviewboard.mozilla.org/r/218636/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/218636/

---

## Comment 2 by eoger@mozilla.com
*2018-02-08T06:05:02Z*

Comment on attachment 8949273
Bug 1436637 - Revert back to a sync observer in Service.

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/218636/diff/1-2/

---

## Comment 3 by markh@mozilla.com
*2018-02-08T06:08:27Z*

Comment on attachment 8949273
Bug 1436637 - Revert back to a sync observer in Service.

https://reviewboard.mozilla.org/r/218636/#review224438

Awesome, thanks!

---

## Comment 4 by pulsebot@bmo.tld
*2018-02-08T06:10:56Z*

Pushed by eoger@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/7cbfec3bb94e
Revert back to a sync observer in Service. r=markh

---

## Comment 5 by cbrindusan@mozilla.com
*2018-02-08T19:05:59Z*

https://hg.mozilla.org/mozilla-central/rev/7cbfec3bb94e

---

## Comment 6 by jmccracken@mozilla.com
*2018-02-13T22:35:23Z*

*** Bug 1436573 has been marked as a duplicate of this bug. ***

---
