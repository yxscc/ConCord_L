# Comments for MOZILLA-1244252

## Comment 0 by terrence.d.cole@gmail.com
*2016-01-29T20:13:21Z*

Created attachment 8713760
tsan_objectgroup.txt

I think we probably need to use a non-generation-checking version when running OMT here.

---

## Comment 1 by bhackett1024@gmail.com
*2016-02-28T23:07:38Z*

Created attachment 8724599
patch

Yes, that would be better.  This is actually OK as is, since during IonBuilder we'll inspect the ObjectGroup and sweep it if needed, but that isn't something that can be relied on.

---

## Comment 2 by terrence.d.cole@gmail.com
*2016-02-29T16:56:43Z*

Comment on attachment 8724599
patch

Review of attachment 8724599:
-----------------------------------------------------------------

Thanks!

---

## Comment 3 by pulsebot@bmo.tld
*2016-02-29T19:00:35Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/7d0c95cfa2e0

---

## Comment 4 by cbook@mozilla.com
*2016-03-01T11:10:22Z*

https://hg.mozilla.org/mozilla-central/rev/7d0c95cfa2e0

---
