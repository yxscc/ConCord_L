# Comments for MOZILLA-1655518

## Comment 0 by jkratzer@mozilla.com
*2020-07-27T17:30:23Z*

Created attachment 9166326
log_ffp_asan_18574.log.18864.txt

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 20200727-798bdad605b9.

For detailed crash information, see attachment.
General information about TSan reports
Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.
Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.
False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by jkratzer@mozilla.com
*2020-07-27T17:30:44Z*

Created attachment 9166327
testcase.html

---

## Comment 2 by padenot@mozilla.com
*2020-07-28T13:12:27Z*

Created attachment 9166555
Bug 1655518 - Make two bool in ReverbConvolver atomic. r?karlt


The code structure is strange. This will be enough to make this safe without
fear of changing the behaviour.

---

## Comment 3 by karlt@mozbugz.karlt.net
*2020-07-29T00:03:47Z*

[Write](https://searchfox.org/mozilla-central/rev/d9f92154813fbd4a528453c33886dc3a74f27abb/dom/media/webaudio/blink/ReverbConvolver.cpp#165) to `m_wantsToExit` in `~ReverbConvolver`: 
[Read](https://searchfox.org/mozilla-central/rev/d9f92154813fbd4a528453c33886dc3a74f27abb/dom/media/webaudio/blink/ReverbConvolver.cpp#207) from `m_wantsToExit` in `backgroundThreadEntry()`.

---

## Comment 4 by pulsebot@bmo.tld
*2020-07-31T13:57:49Z*

Pushed by padenot@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8f55969cc058
Make two bool in ReverbConvolver atomic. r=karlt

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2020-08-01T09:56:44Z*

https://hg.mozilla.org/mozilla-central/rev/8f55969cc058

---
