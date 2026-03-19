# Comments for MOZILLA-1490819

## Comment 0 by gijskruitbosch+bugs@gmail.com
*2018-09-12T21:03:25Z*

With the blank page stuff flipped in bug 1362774, I see Linux-only orange in the BrowserWindowTracker test.

Dão suggested that this has to do with activation events. Waiting for those, as we already do in the captive portal tests, seems to fix things, and can be landed separately, so I'm splitting it out.

---

## Comment 1 by gijskruitbosch+bugs@gmail.com
*2018-09-12T21:04:49Z*

Created attachment 9008538
Bug 1490819 - wait for windows to be active in browser_BrowserWindowTracker.js, r?dao

---

## Comment 2 by dao+bmo@mozilla.com
*2018-09-13T08:21:49Z*

Comment on attachment 9008538
Bug 1490819 - wait for windows to be active in browser_BrowserWindowTracker.js, r?dao

Dão Gottwald [::dao] has approved the revision.

---

## Comment 3 by pulsebot@bmo.tld
*2018-09-13T08:55:17Z*

Pushed by gijskruitbosch@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/da39be9798ad
wait for windows to be active in browser_BrowserWindowTracker.js, r=dao

---

## Comment 4 by nerli@mozilla.com
*2018-09-13T22:11:20Z*

https://hg.mozilla.org/mozilla-central/rev/da39be9798ad

---
