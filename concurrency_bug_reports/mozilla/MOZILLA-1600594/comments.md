# Comments for MOZILLA-1600594

## Comment 0 by choller@mozilla.com
*2019-12-02T12:41:39Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 66531295716a.

It looks like one thread is setting `mCurrentPerformanceCounter = nullptr;` while the other thread is reading it. I'm not sure if this can crash since `mCurrentPerformanceCounter` isn't dereferenced afterwards but I guess it is worth looking into it.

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
*2019-12-02T12:41:40Z*

Created attachment 9112848
Detailed Crash Information

---

## Comment 2 by orangefactor@bots.tld
*2020-04-20T06:14:26Z*

1 failures in 4528 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1600594&startday=2020-04-13&endday=2020-04-19&tree=all

---

## Comment 3 by a.beingessner@gmail.com
*2020-10-22T21:44:48Z*

Created attachment 9183287
Bug 1600594 - Remove supression for seemingly fixed issue. r?decoder

---

## Comment 4 by pulsebot@bmo.tld
*2020-10-27T16:25:20Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0687a7e0e000
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 5 by abutkovits@mozilla.com
*2020-10-28T09:29:46Z*

https://hg.mozilla.org/mozilla-central/rev/0687a7e0e000

---
