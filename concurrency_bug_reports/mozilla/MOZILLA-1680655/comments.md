# Comments for MOZILLA-1680655

## Comment 0 by kjacobs.bugzilla@gmail.com
*2020-12-04T02:04:23Z*

Another test server using PSM's TLSServer.cpp is triggering the same TSAN false-positive as in bug 1643087 and bug 1614605. Let's suppress this one too...

---

## Comment 1 by kjacobs.bugzilla@gmail.com
*2020-12-04T15:25:26Z*

Created attachment 9191311
Bug 1680655 - Extend TSAN false-positive suppression to EncryptedClientHelloServer. r?keeler

---

## Comment 2 by pulsebot@bmo.tld
*2020-12-04T16:35:56Z*

Pushed by abutkovits@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/70ecd3ad81ec
Extend TSAN false-positive suppression to EncryptedClientHelloServer. r=decoder

---

## Comment 3 by btara@mozilla.com
*2020-12-05T09:43:47Z*

https://hg.mozilla.org/mozilla-central/rev/70ecd3ad81ec

---
