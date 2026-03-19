# Comments for MOZILLA-813399

## Comment 0 by kinetik@flim.org
*2012-11-20T02:22:17Z*

Since we're removing the audio remoting code in bug 812937, we can remove the workarounds for sync main thread deadlocks added in bug 592833 (patch 10).  This is almost a direct revert of bug 592833 patch 10.

---

## Comment 1 by kinetik@flim.org
*2012-11-20T02:24:35Z*

Created attachment 683408
patch v0

Try push: https://tbpl.mozilla.org/?tree=Try&rev=d9b89ccd2f32

---

## Comment 2 by kinetik@flim.org
*2012-11-21T00:51:04Z*

Comment on attachment 683408
patch v0

Er, apparently I attached the wrong patch.  That was the one from bug 812937.

---

## Comment 3 by kinetik@flim.org
*2012-11-21T00:52:10Z*

Created attachment 683807
patch v0

Correct patch.  This is what was pushed to try earlier.

---

## Comment 4 by kinetik@flim.org
*2012-11-21T02:56:20Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/89e9709c9178

---

## Comment 5 by emorley@mozilla.com
*2012-11-21T15:34:39Z*

https://hg.mozilla.org/mozilla-central/rev/89e9709c9178

---
