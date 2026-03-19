# Comments for MOZILLA-1601597

## Comment 0 by choller@mozilla.com
*2019-12-05T12:18:29Z*

The fix in bug 1600320 also needs to be applied to `set_len_pod`.

Patch coming up :)

---

## Comment 1 by choller@mozilla.com
*2019-12-05T12:22:48Z*

Created attachment 9113747
Bug 1601597 - Avoid writing into the empty array header. r?emilio

---

## Comment 2 by pulsebot@bmo.tld
*2019-12-05T12:31:55Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fcc0bb87328e
Avoid writing into the empty array header. r=emilio

---

## Comment 3 by nbeleuzu@mozilla.com
*2019-12-05T21:57:59Z*

https://hg.mozilla.org/mozilla-central/rev/fcc0bb87328e

---
