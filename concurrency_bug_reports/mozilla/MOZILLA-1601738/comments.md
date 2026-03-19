# Comments for MOZILLA-1601738

## Comment 0 by choller@mozilla.com
*2019-12-05T19:17:42Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 6989fcd6bab3.

This is a fairly common race in tests and I'm not sure what the impact here is. However, racing between GC and cloning the script sounds like it should at least be investigated further.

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
*2019-12-05T19:17:43Z*

Created attachment 9113896
Detailed Crash Information

---

## Comment 2 by sdetar@mozilla.com
*2019-12-12T16:30:45Z*

Steve, do you think you could give this a quick investigation.  If you the wrong person could you help point to someone that would be good to look at this?

---

## Comment 3 by jorendorff@mozilla.com
*2019-12-12T16:33:47Z*

Well, it's a real data race. Probably benign.

GC happens main-thread. It's tracing selfhosted functions, which are also in use on other threads (I think this is expected; see [`JSRuntime::initSelfHosting`](https://searchfox.org/mozilla-central/rev/62a130ba0ac80f75175e4b65536290b52391f116/js/src/vm/SelfHosting.cpp#2714)).

[JSFunction::trace](https://searchfox.org/mozilla-central/rev/62a130ba0ac80f75175e4b65536290b52391f116/js/src/vm/JSFunction.cpp#773) writes back to `u.scripted.s.script_`, so TSan complains.

According to jonco we don't compact the selfhosting compartment, so this should not be a problem.

---

## Comment 4 by jcoppeard@mozilla.com
*2019-12-12T17:17:56Z*

Created attachment 9115522
Bug 1601738 - Don't update unchanged script fields when tracing to stop TSAN complaining r?sfink


We don't relocate anything in the self hosted compartment when compacting so we shouldn't actually be writing a differnt value here. Let's try making the write conditional.

---

## Comment 5 by pulsebot@bmo.tld
*2019-12-12T18:04:41Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6961e0fe5baf
Don't update unchanged script fields when tracing to stop TSAN complaining r=sfink

---

## Comment 6 by choller@mozilla.com
*2019-12-12T18:06:01Z*

If this causes you problems (performance-wise) we have `#ifdef MOZ_TSAN` at our disposal. Thanks for working on this!

---

## Comment 7 by csabou@mozilla.com
*2019-12-13T04:13:26Z*

https://hg.mozilla.org/mozilla-central/rev/6961e0fe5baf

---
