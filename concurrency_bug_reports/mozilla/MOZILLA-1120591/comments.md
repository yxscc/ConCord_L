# Comments for MOZILLA-1120591

## Comment 0 by froydnj+bz@gmail.com
*2015-01-12T19:56:36Z*

Created attachment 8547735
tsan-js-gc-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by froydnj+bz@gmail.com
*2015-01-12T20:00:35Z*

Created attachment 8547738
tsan-js-gc-race2.txt

Same read location, but different write location, for flavor.

---

## Comment 2 by continuation@gmail.com
*2015-01-12T20:02:42Z*

This is gcTriggerBytes_ stuff it looks like.

---

## Comment 3 by jcoppeard@mozilla.com
*2015-01-13T15:38:12Z*

We should be able to move the call to updateAfterGC() to avoid this race.

---

## Comment 4 by jcoppeard@mozilla.com
*2015-01-16T18:20:40Z*

Created attachment 8550402
bug1120591-tsan-gcTriggerBytes

If we do the update before starting background sweeping we will avoid this race.

---

## Comment 5 by terrence.d.cole@gmail.com
*2015-01-16T19:23:47Z*

Comment on attachment 8550402
bug1120591-tsan-gcTriggerBytes

Review of attachment 8550402:
-----------------------------------------------------------------

Yup, makes sense.

---

## Comment 6 by jcoppeard@mozilla.com
*2015-01-19T17:28:29Z*

This change provoked an intermittent test failure of the Debugger-debuggees-28.js jit-test in zeal mode 14 that is fixed by bug 1123394.

---

## Comment 7 by jcoppeard@mozilla.com
*2015-01-21T17:17:02Z*

This change also causes the failure in bug 1121944.

---

## Comment 8 by jcoppeard@mozilla.com
*2015-01-22T09:57:01Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2c6305279bd6

---

## Comment 9 by kwierso@gmail.com
*2015-01-22T22:34:35Z*

https://hg.mozilla.org/mozilla-central/rev/2c6305279bd6

---
