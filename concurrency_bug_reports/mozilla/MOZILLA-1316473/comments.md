# Comments for MOZILLA-1316473

## Comment 0 by dvander@alliedmods.net
*2016-11-10T02:10:44Z*

When a process dies, any outstanding endpoints that have not been opened will fail to be opened by IPDL. However, it still creates a transport object, and so we get a MessageChannel that assumes no error has occurred. The result is that no messages are ever sent, and the first sync message will cause a deadlock (as we'll wait for a reply that never comes).

---

## Comment 1 by dvander@alliedmods.net
*2016-11-10T02:12:00Z*

Created attachment 8809241
fix

This patch fixes MessageLink so that if the Transport is dead on arrivel, we fire off an error notification. I added a new OnChannelError function since the old one has an assert that would otherwise trigger. It might be okay to just remove that assert though.

---

## Comment 2 by pulsebot@bmo.tld
*2016-11-14T22:54:54Z*

Pushed by danderson@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/10f112105ab2
Fix MessageChannel when constructed with a broken Transport. (bug 1316473, r=billm)

---

## Comment 3 by cbook@mozilla.com
*2016-11-15T11:38:41Z*

https://hg.mozilla.org/mozilla-central/rev/10f112105ab2

---
