# Comments for MOZILLA-1686158

## Comment 0 by twsmith@mozilla.com
*2021-01-12T02:18:56Z*

Created attachment 9196521
Detailed Crash Information

The attached crash information was detected by ThreadSanitizer while fuzzing with build mozilla-central 20210111-7643eaee62a3. The fuzzers have hit this issue multiple times but no reliable test case is available at this time.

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

## Comment 1 by a.beingessner@gmail.com
*2021-01-13T16:01:48Z*

This code is pretty explicitly atomic but for whatever reason it looks like max_bands slipped through the cracks and wasn't made atomic.

------

Permalink to problematic lines:

[SwCompositeGraphNode::reset](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/gfx/webrender_bindings/src/swgl_bindings.rs#608)

vs

[SwCompositeGraphNode::take_band](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/gfx/webrender_bindings/src/swgl_bindings.rs#636)

---

## Comment 2 by a.beingessner@gmail.com
*2021-01-13T22:48:59Z*

Created attachment 9196936
Bug 1686158 - make max_bands atomic. r?lsalzman

---

## Comment 3 by pulsebot@bmo.tld
*2021-01-14T09:25:08Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/044f8b594c71
make max_bands atomic. r=lsalzman

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2021-01-15T09:56:22Z*

https://hg.mozilla.org/mozilla-central/rev/044f8b594c71

---
