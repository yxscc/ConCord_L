# Comments for MOZILLA-1664802

## Comment 0 by choller@mozilla.com
*2020-09-14T13:22:58Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try (based on mozilla-central rev dc90a7a18c07).

For detailed crash information, see attachment.

Quick analysis: This is a read/write race on `mCurrentMousePosition`. Since the type of that field is a complex type, this can cause even more than just missing the update: It can cause mixtures of old and new data to be reported to the reader (e.g. a new X coordinate but an old Y coordinate).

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
*2020-09-14T13:22:59Z*

Created attachment 9175508
Detailed Crash Information

---

## Comment 2 by kats@bugmash.staktrace.com
*2020-09-15T12:38:04Z*

Looks like a legit race. The field is written from the APZ controller thread and read from the APZ sampler thread, without any locking. It's a simple field not bound with other stuff so we can probably just wrap it in a DataMutex and call it a day.

---

## Comment 3 by botond@mozilla.com
*2020-09-16T22:43:54Z*

Created attachment 9176178
Bug 1664802 - Avoid data race in accessing APZCTreeManager::mCurrentMousePosition. r=kats

---

## Comment 4 by pulsebot@bmo.tld
*2020-09-16T22:53:44Z*

Pushed by bballo@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/092dc1009fdf
Avoid data race in accessing APZCTreeManager::mCurrentMousePosition. r=kats

---

## Comment 5 by btara@mozilla.com
*2020-09-17T10:21:54Z*

https://hg.mozilla.org/mozilla-central/rev/092dc1009fdf

---
