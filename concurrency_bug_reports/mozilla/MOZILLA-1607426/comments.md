# Comments for MOZILLA-1607426

## Comment 0 by choller@mozilla.com
*2020-01-07T11:38:12Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision bc5880b621d5.

Looks like a race on assigning `mPACMan->mLoader` vs. reading it.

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
*2020-01-07T11:38:14Z*

Created attachment 9119066
Detailed Crash Information

---

## Comment 2 by agrover@mozilla.com
*2020-01-08T22:42:11Z*

Kershaw, do you know anything about this code perhaps?

---

## Comment 3 by kershaw@mozilla.com
*2020-04-30T15:04:50Z*

Created attachment 9144716
Bug 1607426 - Add a mutex to protect nsPACMan::mLoader

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-03T13:41:12Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/24628212bbf2
Add a mutex to protect nsPACMan::mLoader r=mayhemer

---

## Comment 5 by dluca@mozilla.com
*2020-07-03T21:55:08Z*

https://hg.mozilla.org/mozilla-central/rev/24628212bbf2

---

## Comment 6 by a.beingessner@gmail.com
*2020-09-19T00:28:08Z*

Created attachment 9176706
Bug 1607426 - Remove supression for fixed issue. r?decoder

---

## Comment 7 by pulsebot@bmo.tld
*2020-09-22T16:31:58Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6728fcf97068
Remove supression for fixed issue. r=decoder

---

## Comment 8 by abutkovits@mozilla.com
*2020-09-23T10:04:24Z*

https://hg.mozilla.org/mozilla-central/rev/6728fcf97068

---
