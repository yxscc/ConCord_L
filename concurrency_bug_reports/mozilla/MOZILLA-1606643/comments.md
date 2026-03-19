# Comments for MOZILLA-1606643

## Comment 0 by choller@mozilla.com
*2020-01-02T14:43:22Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision d1ac49b9eb3e.

I see both a race [@ AddRef] vs. [@ Release] and a race [@ AddRef] vs. [@ AddRef]. This reference count is not thread-safe so both updates could cause one write to be dropped and get the reference count out of sync. Even if the reference count was atomic, the [@ AddRef] vs. [@ Release] could still cause a release before the new reference is added, potentially closing the stream below.

This could manifest as crashes in [@ ZipArchiveLogger::Write] because the internal `fd` is set to `nullptr` on release. In crash-stats, we have a few crashes matching this signature and they are all classified as startup crashes.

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
*2020-01-02T14:43:23Z*

Created attachment 9118339
Detailed Crash Information

---

## Comment 2 by michal.novotny@gmail.com
*2020-01-21T17:53:23Z*

Created attachment 9122095
Bug 1606643 - Race condition in ZipArchiveLogger

A global instance of ZipArchiveLogger is used on multiple threads when the logging is turned on. This patch adds a lock to synchronize the access.

---

## Comment 3 by pulsebot@bmo.tld
*2020-01-22T13:08:00Z*

Pushed by mnovotny@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2e978c50b962
Race condition in ZipArchiveLogger r=valentin

---

## Comment 4 by csabou@mozilla.com
*2020-01-22T21:55:36Z*

https://hg.mozilla.org/mozilla-central/rev/2e978c50b962

---
