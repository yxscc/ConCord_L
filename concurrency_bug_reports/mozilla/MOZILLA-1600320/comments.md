# Comments for MOZILLA-1600320

## Comment 0 by choller@mozilla.com
*2019-11-29T15:02:49Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 66531295716a.

This race looks very similar to bug 1533521 with the exception that the writing code here is in the Rust function `set_len` instead of the `SetLength` C++ counterpart. Not sure if we can apply the same or a similar fix like we did in bug 1533521. Fixing this race is highly desirable because it is by far one of the most frequent races we currently have in tests (over 500 times in Mochitests alone).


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
*2019-11-29T15:02:52Z*

Created attachment 9112557
Detailed Crash Information

---

## Comment 2 by emilio@crisal.io
*2019-11-29T15:12:36Z*

Sure thing.

---

## Comment 3 by emilio@crisal.io
*2019-11-29T15:16:41Z*

Created attachment 9112560
Bug 1600320 - Avoid writing into the empty array header. r=#style,jfkthame


The only way for this to happen is calling set_len(0) on an already-empty array.

We should be replacing these bindings by the `ThinVec` crate, but this is easier
for now.

---

## Comment 4 by pulsebot@bmo.tld
*2019-11-30T11:59:10Z*

Pushed by ealvarez@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/70dac52cf66e
Avoid writing into the empty array header. r=jwatt

---

## Comment 5 by shindli@mozilla.com
*2019-11-30T21:42:19Z*

https://hg.mozilla.org/mozilla-central/rev/70dac52cf66e

---
