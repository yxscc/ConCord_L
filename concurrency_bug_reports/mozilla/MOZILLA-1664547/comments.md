# Comments for MOZILLA-1664547

## Comment 0 by choller@mozilla.com
*2020-09-11T18:58:28Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try (parent revision is mozilla-central dc90a7a18c07)

For detailed crash information, see attachment.

This looks bad, we are writing `mCacheInvalidated` and at the same time checking it to decide if we should sleep for 10 seconds or not while there is a comment about shutdown hangs right next to it.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by choller@mozilla.com
*2020-09-11T18:58:29Z*

Created attachment 9175272
Detailed Crash Information

---

## Comment 2 by choller@mozilla.com
*2020-09-11T19:08:06Z*

Kris, could you take a look at this?

---

## Comment 3 by cpeterson@mozilla.com
*2020-09-25T22:42:29Z*

S2

---

## Comment 4 by kmaglione+bmo@mozilla.com
*2020-09-30T20:21:35Z*

Created attachment 9178838
Bug 1664547: Hold mSaveMonitor while changing mCacheInvalidated. r=mccr8

---

## Comment 5 by pulsebot@bmo.tld
*2020-10-05T20:01:46Z*

Pushed by maglione.k@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/c4a61051bef8
Hold mSaveMonitor while changing mCacheInvalidated. r=mccr8

---

## Comment 6 by cbrindusan@mozilla.com
*2020-10-06T04:13:07Z*

https://hg.mozilla.org/mozilla-central/rev/c4a61051bef8

---

## Comment 7 by choller@mozilla.com
*2020-10-06T06:54:34Z*

Kris, could this have resulted in shutdown hangs or any other bad side effects?

---

## Comment 8 by kmaglione+bmo@mozilla.com
*2020-10-15T19:19:35Z*

(In reply to Christian Holler (:decoder) from comment #7)
> Kris, could this have resulted in shutdown hangs or any other bad side effects?

Unlikely.

---
