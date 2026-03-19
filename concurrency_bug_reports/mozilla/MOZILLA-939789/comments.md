# Comments for MOZILLA-939789

## Comment 0 by choller@mozilla.com
*2013-11-18T15:05:48Z*

Created attachment 8333850
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision beddd6d4bcdf) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by choller@mozilla.com
*2013-11-18T15:53:39Z*

Forgot to set needinfo, based on hg blame.

---

## Comment 2 by continuation@gmail.com
*2013-11-18T15:56:00Z*

LikelyShortLivingObjectCreated is getting called from a worker.

---

## Comment 3 by smaug@mozilla.com
*2013-11-18T16:10:07Z*

Yeah, this we should fix. Luckily not a critical issue, since the method call just gives a hint.

---

## Comment 4 by smaug@mozilla.com
*2013-11-18T16:13:50Z*

Created attachment 8333884
patch

Just move the call a bit earlier in the method where we set mIsMainThreadEvent.

---

## Comment 5 by smaug@mozilla.com
*2013-11-18T17:05:41Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/f921dc945f7b

---

## Comment 6 by kwierso@gmail.com
*2013-11-19T02:36:20Z*

https://hg.mozilla.org/mozilla-central/rev/f921dc945f7b

---

## Comment 7 by u279076@disabled.tld
*2014-01-28T21:50:52Z*

De-prioritizing QA verification of this bug. Please remove the [qa-] whiteboard tag and add the verifyme keyword if you think this needs our attention before Firefox 28 is released.

---
