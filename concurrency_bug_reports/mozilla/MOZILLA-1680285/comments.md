# Comments for MOZILLA-1680285

## Comment 0 by a.beingessner@gmail.com
*2020-12-02T16:24:35Z*

Created attachment 9190837
tsan-backtrace-dec-2020.txt

Found while bringing up tsan for the bc tests, needs investigation. Probably another false positive similar to Bug 1674770.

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
*2020-12-03T19:53:50Z*

The stack trace is actually a bit messed up, but here's my rough guess at archiving the two problem areas:

https://searchfox.org/mozilla-central/rev/6bb59b783b193f06d6744c5ccaac69a992e9ee7b/servo/components/style/traversal.rs#810-817

vs

https://searchfox.org/mozilla-central/rev/6bb59b783b193f06d6744c5ccaac69a992e9ee7b/servo/components/style/matching.rs#1026

---

## Comment 2 by a.beingessner@gmail.com
*2020-12-03T19:55:04Z*

Some initial discussion: https://chat.mozilla.org/#/room/#servo:mozilla.org/$kqaVvUZ8vxcyTgnz3iCbtuq0M55yi_c4olP1y2YgY-M

---

## Comment 3 by emilio@crisal.io
*2022-03-23T19:04:50Z*

Created attachment 9269115
Bug 1680285 - Simplify selector flag setting now that flag setting is atomic. r=nika


These bits are write-only, actually, and we don't even need to read
them.

Depends on D141829

---

## Comment 4 by pulsebot@bmo.tld
*2022-03-24T15:12:24Z*

Pushed by ealvarez@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8a43afd7faff
Simplify selector flag setting now that flag setting is atomic. r=nika,decoder

---

## Comment 5 by imoraru@mozilla.com
*2022-03-24T21:59:23Z*

https://hg.mozilla.org/mozilla-central/rev/8a43afd7faff

---
