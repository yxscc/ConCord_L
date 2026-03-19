# Comments for MOZILLA-1492196

## Comment 0 by gijskruitbosch+bugs@gmail.com
*2018-09-18T16:28:09Z*

In the drop_opens_popup.js, we attempt to simulate a drag from "somewhere else" to the search bar, and test whether the drop causes the popup to appear.

Unfortunately, the drag manager code ( https://searchfox.org/mozilla-central/rev/6c82481caa506a240a626bb44a2b8cbe0eedb3a0/dom/events/EventStateManager.cpp#1837-1846 ) bails out of generating a drag (from the mousedown + mousemove events that EventUtils.js generates) if there's a selection frame that it thinks might be handling dragging. Because the previous test focuses the URL bar, sometimes that happens here and breaks the test, especially after flipping the uriIsAboutBlank switch in bug 1362774.

---

## Comment 1 by bgrinstead@mozilla.com
*2018-09-18T17:10:24Z*

This test is the last orange I'm seeing with <searchbar> converted to a CE. I don't think this race is the reason, but going to keep an eye on this anyway.

---

## Comment 2 by gijskruitbosch+bugs@gmail.com
*2018-09-18T17:15:02Z*

Created attachment 9010008
Bug 1492196 - fix browser_searchbar_openpopup.js so we don't accidentally try to drag content in the URL bar, r?florian

---

## Comment 3 by florian@mozilla.com
*2018-09-19T10:15:44Z*

Comment on attachment 9010008
Bug 1492196 - fix browser_searchbar_openpopup.js so we don't accidentally try to drag content in the URL bar, r?florian

Florian Quèze [:florian] has approved the revision.

---

## Comment 4 by pulsebot@bmo.tld
*2018-09-19T13:31:40Z*

Pushed by gijskruitbosch@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/bda9ea2048f2
fix browser_searchbar_openpopup.js so we don't accidentally try to drag content in the URL bar, r=florian

---

## Comment 5 by nbeleuzu@mozilla.com
*2018-09-19T16:51:02Z*

https://hg.mozilla.org/mozilla-central/rev/bda9ea2048f2

---
