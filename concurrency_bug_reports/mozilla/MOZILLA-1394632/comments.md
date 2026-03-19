# Comments for MOZILLA-1394632

## Comment 0 by bwerth@mozilla.com
*2017-08-29T00:06:10Z*

layout/inspector/tests/chrome/test_parseStyleSheetObservers.html is vulnerable to the same race condition that manifested in Bug 1378577.

---

## Comment 1 by bwerth@mozilla.com
*2017-08-29T02:09:27Z*

Created attachment 8902076
Bug 1394632: Fix await race condition which could cause timeouts in layout/inspector/tests/chrome/test_parseStyleSheetObservers.html.

Review commit: https://reviewboard.mozilla.org/r/173486/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/173486/

---

## Comment 2 by emilio@crisal.io
*2017-08-29T09:59:50Z*

Comment on attachment 8902076
Bug 1394632: Fix await race condition which could cause timeouts in layout/inspector/tests/chrome/test_parseStyleSheetObservers.html.

https://reviewboard.mozilla.org/r/173486/#review178988

r=me, with the same gotchas as the other bug.

Thanks!

---

## Comment 3 by pulsebot@bmo.tld
*2017-08-29T15:03:42Z*

Pushed by bwerth@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/dbf3f883ef65
Fix await race condition which could cause timeouts in layout/inspector/tests/chrome/test_parseStyleSheetObservers.html. r=emilio

---

## Comment 4 by kwierso@gmail.com
*2017-08-29T22:39:40Z*

https://hg.mozilla.org/mozilla-central/rev/dbf3f883ef65

---
