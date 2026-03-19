# Comments for MOZILLA-1642906

## Comment 0 by choller@mozilla.com
*2020-06-03T08:26:10Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try revision b17984833e2de5dc066fee19b886994cb35ce80e.

For detailed crash information, see attachment.

This looks like a variant of bug 1615014 and it pops up on try when I remove the left-over suppression for that bug. I assume the fix in bug 1615014 is somehow incomplete.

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
*2020-06-03T08:29:44Z*

Created attachment 9153757
tsan-9c1b2859111c.txt

---

## Comment 2 by me@perryjiang.com
*2020-07-07T03:14:46Z*

Created attachment 9161784
Bug 1642906 - initialize PerformanceCounter in WorkerPrivate initialization r?#dom-workers-and-storage-reviewers

- Fixes a data race where the member variable is being written to by
EnsurePerformanceCounter on the worker thread while being read on a separate
thread (via Worker.postMessage).
- Apply some pointer guildelines to the member variable getters.
- Constify some things that should be const.

---

## Comment 3 by me@perryjiang.com
*2020-07-07T07:20:02Z*

*** Bug 1642488 has been marked as a duplicate of this bug. ***

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-09T05:24:26Z*

Pushed by pjiang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/eff278f55e8e
initialize PerformanceCounter in WorkerPrivate initialization r=dom-workers-and-storage-reviewers,sg

---

## Comment 5 by apavel@mozilla.com
*2020-07-09T09:53:39Z*

https://hg.mozilla.org/mozilla-central/rev/eff278f55e8e

---

## Comment 6 by choller@mozilla.com
*2020-07-09T14:02:06Z*

Created attachment 9162476
Bug 1642906 - Updating TSan suppressions for performance counter fix. r?perry

---

## Comment 7 by pulsebot@bmo.tld
*2020-07-09T16:02:03Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6b347b526f7b
Updating TSan suppressions for performance counter fix. r=perry

---

## Comment 8 by abutkovits@mozilla.com
*2020-07-09T21:42:14Z*

https://hg.mozilla.org/mozilla-central/rev/6b347b526f7b

---

## Comment 9 by orangefactor@bots.tld
*2020-07-13T06:29:13Z*

2 failures in 5265 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2

Platform breakdown:
* linux1804-64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1642906&startday=2020-07-06&endday=2020-07-12&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2020-08-17T06:26:50Z*

1 failures in 3601 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-release: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1642906&startday=2020-08-10&endday=2020-08-16&tree=all

---
