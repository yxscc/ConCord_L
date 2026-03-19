# Comments for MOZILLA-1682948

## Comment 0 by a.beingessner@gmail.com
*2020-12-16T20:03:00Z*

Created attachment 9193594
tsan-backtrace-dec-2020.txt

Found [while bringing up wpt under tsan](https://treeherder.mozilla.org/jobs?repo=try&revision=88817a23677a10ba02835a0b4380071027af10e9&selectedTaskRun=aBYjvgIPRh-BL8IZk5oPeA.1).

This is another instance of bitfield-aliasing. [These bitfields](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/netwerk/cache2/CacheEntry.h#342-358) need to be wrapped in MOZ_ATOMIC_BITFIELDS.

Permalink to problematic lines:

[CacheEntry::GetSecurityInfo](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/netwerk/cache2/CacheEntry.cpp#1343)

[CacheEntry::GetIsForcedValid](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/netwerk/cache2/CacheEntry.cpp#1103)

## General information about TSan reports

### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by a.beingessner@gmail.com
*2020-12-21T16:22:01Z*

Created attachment 9194234
Bug 1682948 - properly hold the CacheEntry's lock when accessing mPinned. r?dragana

---

## Comment 2 by a.beingessner@gmail.com
*2021-01-08T17:15:37Z*

Created attachment 9196116
Bug 1682948 - supress issue found while enabling full shutdown. r?decoder



Depends on D100948

---

## Comment 3 by a.beingessner@gmail.com
*2021-01-08T17:19:46Z*

suppressing temporarily so we can turn on the test suite while valentin's on pto

---

## Comment 4 by pulsebot@bmo.tld
*2021-01-08T20:13:05Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e53790b72c61
supress issue found while enabling full shutdown. r=decoder

---

## Comment 5 by btara@mozilla.com
*2021-01-09T09:28:05Z*

https://hg.mozilla.org/mozilla-central/rev/e53790b72c61

---

## Comment 6 by pulsebot@bmo.tld
*2021-01-18T13:59:02Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/edf883020f61
properly hold the CacheEntry's lock when accessing mPinned. r=necko-reviewers,dragana,decoder

---

## Comment 7 by malexandru@mozilla.com
*2021-01-19T03:34:17Z*

https://hg.mozilla.org/mozilla-central/rev/edf883020f61

---
