# Comments for MOZILLA-845372

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T16:39:41Z*

Created attachment 718462
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-03-12T20:02:32Z*

We lock around decrementing the value, but not around reading it or increasing it. (currentCount).  This appears to be used only for cprGetDepth(), which avoids admitting a new call if the value is > 60.

---

## Comment 2 by ethanhugg@gmail.com
*2013-03-12T22:47:54Z*


I'm tempted to get rid of maxCount from cpr_msg_queue_t.  It is not even set on the Windows version and only viewable through the cprShowMessageQueueStats which is never called and only exists on OSX and Android.  Its only use would be while in the debugger.  I could remove it and make the OS versions a bit more similar.  Thoughts?

---

## Comment 3 by ethanhugg@gmail.com
*2013-03-12T23:48:54Z*

Created attachment 724206
remove some debug stats from Signaling code

---

## Comment 4 by rjesup@jesup.org
*2013-03-13T14:32:51Z*

Comment on attachment 724206
remove some debug stats from Signaling code

Review of attachment 724206:
-----------------------------------------------------------------

r+, but I'm not sure it removes all unlocked cross-thread accesses to currentCount

---

## Comment 5 by ethanhugg@gmail.com
*2013-03-13T16:31:55Z*


Running a try to check builds - https://tbpl.mozilla.org/?tree=Try&rev=4b9b08fadc43

---

## Comment 6 by ethanhugg@gmail.com
*2013-03-13T19:40:48Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/6e8b0f074720

---

## Comment 7 by emorley@mozilla.com
*2013-03-14T12:28:38Z*

https://hg.mozilla.org/mozilla-central/rev/6e8b0f074720

---
