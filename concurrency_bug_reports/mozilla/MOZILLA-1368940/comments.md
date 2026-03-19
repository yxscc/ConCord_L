# Comments for MOZILLA-1368940

## Comment 0 by dao+bmo@mozilla.com
*2017-05-31T07:26:03Z*

See bug 1368208 comment 44. adjustTabstrip is using basically the same pattern as _updateScrollButtonsDisabledState.

---

## Comment 1 by dao+bmo@mozilla.com
*2017-05-31T07:33:10Z*

Created attachment 8872884
Bug 1368940 - Avoid potential race condition in adjustTabstrip.

The early this.getAttribute("overflow") == "true" check + requestAnimationFrame + _closeButtonsUpdatePending can make us skip an adjustTabstrip call from the overflow event that would remove the overflow attribute.

Review commit: https://reviewboard.mozilla.org/r/144400/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/144400/

---

## Comment 2 by mconley@mozilla.com
*2017-05-31T13:35:32Z*

Comment on attachment 8872884
Bug 1368940 - Avoid potential race condition in adjustTabstrip.

https://reviewboard.mozilla.org/r/144400/#review148330

Seems okay. Thanks!

---

## Comment 3 by pulsebot@bmo.tld
*2017-05-31T13:48:03Z*

Pushed by dgottwald@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/82c13bf36119
Avoid potential race condition in adjustTabstrip. r=mconley

---

## Comment 4 by ryanvm@gmail.com
*2017-05-31T18:25:39Z*

https://hg.mozilla.org/mozilla-central/rev/82c13bf36119

---
