# Comments for MOZILLA-1399247

## Comment 0 by bas@basschouten.com
*2017-09-12T20:45:37Z*

Currently we hold the D3D11 lock excessively long in D3D11TextureData::Create. This causes to have it held while we grab the D2D lock in some cases, since D2D internally grabs these locks in a different order this can cause a race condition.

---

## Comment 1 by bas@basschouten.com
*2017-09-12T21:01:21Z*

Created attachment 8907283
Bug 1399247: Limit the scope of D3D11MTAutoEnter in order to avoid holding it while grabbing the D2D lock.

Review commit: https://reviewboard.mozilla.org/r/178950/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/178950/

---

## Comment 2 by mchang@mozilla.com
*2017-09-12T21:18:20Z*

Comment on attachment 8907283
Bug 1399247: Limit the scope of D3D11MTAutoEnter in order to avoid holding it while grabbing the D2D lock.

https://reviewboard.mozilla.org/r/178950/#review184048

---

## Comment 3 by pulsebot@bmo.tld
*2017-09-13T01:23:33Z*

Pushed by mchang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a98262b2acc1
Limit the scope of D3D11MTAutoEnter in order to avoid holding it while grabbing the D2D lock. r=mchang

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2017-09-13T11:45:34Z*

https://hg.mozilla.org/mozilla-central/rev/a98262b2acc1

---
