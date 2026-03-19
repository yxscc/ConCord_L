# Comments for MOZILLA-1607202

## Comment 0 by choller@mozilla.com
*2020-01-06T13:56:32Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 6989fcd6bab3.

The revision for this log is older (from December) but I am still seeing this in current runs, just one of the two stacks is missing in my recent logs.

This is a concurrent write with `std::move` semantics and that makes me think this could be a serious issue.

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
*2020-01-06T13:56:33Z*

Created attachment 9118811
Detailed Crash Information

---

## Comment 2 by jcoppeard@mozilla.com
*2020-01-06T14:19:33Z*

This looks like a race writing to chunkAllocationSinceLastGC, which appears to be unused.

---

## Comment 3 by jcoppeard@mozilla.com
*2020-01-06T14:20:39Z*

Created attachment 9118829
Bug 1607202 - Remove unused GCRuntime::chunkAllocationSinceLastGC field r?allstarschh

---

## Comment 4 by pulsebot@bmo.tld
*2020-01-07T09:38:41Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/bee0ee9d17a2
Remove unused GCRuntime::chunkAllocationSinceLastGC field r=allstarschh

---

## Comment 5 by nbeleuzu@mozilla.com
*2020-01-07T16:28:04Z*

https://hg.mozilla.org/mozilla-central/rev/bee0ee9d17a2

---
