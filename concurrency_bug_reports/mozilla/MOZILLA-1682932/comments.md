# Comments for MOZILLA-1682932

## Comment 0 by a.beingessner@gmail.com
*2020-12-16T19:38:37Z*

Created attachment 9193582
tsan-backtrace-dec-2020.txt

Found while bringing up wpt under tsan. 

It looks like sAutoMemoryCacheCapacity is an "Initialize Once" static, but doesn't use the adequate machinery for multiple threads racing to run the initializer. Just needs to be wrapped up in one of our Once abstractions. (PR_CallOnce?)

Probably benign since there aren't side-effects and every thread should agree on what value to compute.

[Permalink to problematic lines](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/netwerk/cache2/CacheObserver.cpp#98,123).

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
*2020-12-17T16:19:55Z*

Created attachment 9193754
Bug 1682932 - ensure sAutoMemoryCacheCapacity is properly synchronized. r?valentin

---

## Comment 2 by a.beingessner@gmail.com
*2020-12-17T16:26:23Z*

Opted to use this new pattern because PR_CallOnce [has issues with tsan](https://bugzilla.mozilla.org/show_bug.cgi?id=1606803#c15).

---

## Comment 3 by pulsebot@bmo.tld
*2020-12-21T17:17:10Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e7bfdae0223e
ensure sAutoMemoryCacheCapacity is properly synchronized. r=valentin,necko-reviewers

---

## Comment 4 by malexandru@mozilla.com
*2020-12-22T09:39:19Z*

https://hg.mozilla.org/mozilla-central/rev/e7bfdae0223e

---
