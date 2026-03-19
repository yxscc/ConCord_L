# Comments for MOZILLA-1722745

## Comment 0 by mak@mozilla.com
*2021-07-28T15:33:42Z*

There is a race condition where invoking pause() doesn't actually pause an ongoing display, it may still resolve and displayData after the view switched.

---

## Comment 1 by mak@mozilla.com
*2021-07-28T15:35:28Z*

Created attachment 9233537
Bug 1722745 - Fix an interactionsViewer race condition. r=Standard8

---

## Comment 2 by pulsebot@bmo.tld
*2021-07-29T14:39:51Z*

Pushed by mak77@bonardo.net:
https://hg.mozilla.org/integration/autoland/rev/a80e29b08e71
Fix an interactionsViewer race condition. r=Standard8

---

## Comment 3 by ncsoregi@mozilla.com
*2021-07-29T21:49:12Z*

https://hg.mozilla.org/mozilla-central/rev/a80e29b08e71

---
