# Comments for MOZILLA-1682861

## Comment 0 by a.beingessner@gmail.com
*2020-12-16T14:51:47Z*

Created attachment 9193506
tsan-backtrace-dec-2020.txt

Found [while bringing up wpt under tsan](https://treeherder.mozilla.org/jobs?repo=try&revision=88817a23677a10ba02835a0b4380071027af10e9&selectedTaskRun=J7pqZJgLRW-oeE_u2MjK9A.0). It looks like it doesn't like us grabbing both canvas' surfaces' locks at the same time?

We have [a lot of false positives around locks on the same thread](https://searchfox.org/mozilla-central/rev/8883276967d39918e2ce64e873afdd432fb406ca/mozglue/build/TsanOptions.cpp#81-104), so it wouldn't be surprising that this is another instance.

[Permalink to expected problem lines](https://searchfox.org/mozilla-central/rev/8883276967d39918e2ce64e873afdd432fb406ca/dom/base/nsDOMWindowUtils.cpp#1368-1369).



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
*2021-01-19T15:32:24Z*

Created attachment 9197965
Bug 1682861 - Add supression for likely false-positive. r?decoder



Depends on D102316

---

## Comment 2 by pulsebot@bmo.tld
*2021-01-22T14:25:23Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b7bc8225a559
Add supression for likely false-positive. r=decoder

---

## Comment 3 by apavel@mozilla.com
*2021-01-22T21:32:56Z*

https://hg.mozilla.org/mozilla-central/rev/b7bc8225a559

---
