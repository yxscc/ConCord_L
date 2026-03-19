# Comments for MOZILLA-1607704

## Comment 0 by choller@mozilla.com
*2020-01-08T11:14:13Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision bc5880b621d5.

This is a race of opening the database and assigning `mClassifier` vs. checking if the database is opened and triggering `FlushAndDisableAsyncUpdate` at `nsUrlClassifierDBService::Shutdown`. This can cause the shutdown code to not run despite the database being opened.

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
*2020-01-08T11:14:14Z*

Created attachment 9119342
Detailed Crash Information

---

## Comment 2 by dlee@mozilla.com
*2020-06-25T18:35:21Z*

Created attachment 9159412
Bug 1607704 - Add a lock to prevent race condition between assigning classifier and check classfier existence

---

## Comment 3 by a.beingessner@gmail.com
*2020-10-27T15:56:35Z*

Created attachment 9184017
Bug 1607704 - Remove supression for seemingly fixed issue. r?decoder



Depends on D94853

---

## Comment 4 by pulsebot@bmo.tld
*2020-10-28T13:58:01Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/574c702bebbd
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 5 by malexandru@mozilla.com
*2020-10-28T21:50:34Z*

https://hg.mozilla.org/mozilla-central/rev/574c702bebbd

---
