# Comments for MOZILLA-1664803

## Comment 0 by choller@mozilla.com
*2020-09-14T13:28:07Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try (based on mozilla-central revision dc90a7a18c07).

For detailed crash information, see attachment.

Quick analysis: Looks like `Sampler::sSigHandlerCoordinator` should probably be atomic if we are using it from multiple threads.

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
*2020-09-14T13:28:09Z*

Created attachment 9175509
Detailed Crash Information

---

## Comment 2 by choller@mozilla.com
*2020-10-14T14:31:35Z*

Created attachment 9181553
Bug 1664803 - Add temporary suppression. r?gankro



Depends on D93507

---

## Comment 3 by pulsebot@bmo.tld
*2020-10-15T09:57:49Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d0b56d19affe
Add temporary suppression. r=Gankro

---

## Comment 4 by nbeleuzu@mozilla.com
*2020-10-15T21:54:53Z*

https://hg.mozilla.org/mozilla-central/rev/d0b56d19affe

---
