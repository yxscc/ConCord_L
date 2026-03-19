# Comments for MOZILLA-1615017

## Comment 0 by choller@mozilla.com
*2020-02-12T18:35:34Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 11c9c5ce3955.

The report misses the line number for the `::SetHash` call, but I believe this is racing on `mHashArraySize` being updated in `SetHash` while being read in `MemoryUsage`. Probably not critical in any way if we just compute the wrong/outdated memory usage, but would still be nice to fix this at some point.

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
*2020-02-12T18:35:35Z*

Created attachment 9126168
Detailed Crash Information

---

## Comment 2 by dd.mozilla@gmail.com
*2020-02-13T08:58:41Z*

Michal?

---

## Comment 3 by michal.novotny@gmail.com
*2020-02-13T15:07:23Z*

Created attachment 9126431
Bug 1615017 -  ThreadSanitizer: data race [@ mozilla::net::CacheFileMetadata::SetHash] vs. [@ MemoryUsage]

CacheFileMetadata's methods called from CacheFile are always called under CacheFile's lock. Let's use this lock to fix the data race in CacheFileMetadata::OnDataRead() and CacheFileMetadata::OnDataWritten().

---

## Comment 4 by michal.novotny@gmail.com
*2020-03-06T18:36:41Z*

Setting P2 priority for now because this one is not critical and I'm not sure what's the right fix here.

---

## Comment 5 by a.beingessner@gmail.com
*2020-10-22T21:28:16Z*

Created attachment 9183283
tsan-backtrace-oct-2020.txt

Triage: still an issue.

---

## Comment 6 by kershaw@mozilla.com
*2021-09-27T10:00:48Z*

Created attachment 9243011
Bug 1615017 - Use a wrapped lock to protect data in CacheFileMetadata, r=#necko

---

## Comment 7 by pulsebot@bmo.tld
*2021-09-27T22:27:02Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a4b0e37d3a8f
Use a wrapped lock to protect data in CacheFileMetadata, r=necko-reviewers,valentin

---

## Comment 8 by ctuns@mozilla.com
*2021-09-28T10:01:15Z*

https://hg.mozilla.org/mozilla-central/rev/a4b0e37d3a8f

---
