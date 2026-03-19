# Comments for MOZILLA-1607446

## Comment 0 by choller@mozilla.com
*2020-01-07T13:52:37Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision bc5880b621d5.

Looks like the `ImageIO` thread is resuming the channel while the main thread is suspending it at the same time. The implementation does not look thread-safe, so one of the updates to `mSuspendCount` can be trashed by this race.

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
*2020-01-07T13:52:39Z*

Created attachment 9119087
Detailed Crash Information

---

## Comment 2 by agrover@mozilla.com
*2020-01-08T22:48:04Z*

Seth wdyt?

---

## Comment 3 by a.beingessner@gmail.com
*2020-10-22T21:23:41Z*

Created attachment 9183282
tsan-backtrace-oct-2020.txt

Triage: still an issue

---

## Comment 4 by whole.grains@protonmail.com
*2020-12-01T03:28:02Z*

Created attachment 9190442
Bug 1607446 - Fix tsan-detected data race in nsJARChannel; r=

Simply use Atomic to avoid a data race.

---

## Comment 5 by pulsebot@bmo.tld
*2020-12-02T14:31:55Z*

Pushed by whole.grains@protonmail.com:
https://hg.mozilla.org/integration/autoland/rev/f85c365fc6bf
Fix tsan-detected data race in nsJARChannel; r=valentin,decoder

---

## Comment 6 by btara@mozilla.com
*2020-12-02T21:45:48Z*

https://hg.mozilla.org/mozilla-central/rev/f85c365fc6bf

---
