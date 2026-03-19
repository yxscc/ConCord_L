# Comments for MOZILLA-623813

## Comment 0 by philipp@weitershausen.de
*2011-01-07T03:57:09Z*

In order to preserve stack traces we should try to avoid rethrowing exceptions. Instead we can just catch them conditionally where possible.

---

## Comment 1 by philipp@weitershausen.de
*2011-01-07T03:57:43Z*

Created attachment 501908
v1

---

## Comment 2 by philipp@weitershausen.de
*2011-01-13T22:01:26Z*

https://hg.mozilla.org/services/fx-sync/rev/84504716782c

---
