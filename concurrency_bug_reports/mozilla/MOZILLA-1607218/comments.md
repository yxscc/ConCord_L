# Comments for MOZILLA-1607218

## Comment 0 by choller@mozilla.com
*2020-01-06T14:44:34Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision c0a6eb95b65c.

Looks like one thread is reading proxy info while another is setting it. Might be a missing lock if this is not supposed to race.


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
*2020-01-06T14:44:36Z*

Created attachment 9118836
Detailed Crash Information

---

## Comment 2 by agrover@mozilla.com
*2020-01-08T22:06:50Z*

Honza you reviewed the code where this was added. Does this just need a lock perhaps?

---

## Comment 3 by honzab.moz@firemni.cz
*2020-01-17T16:45:52Z*

I think this is fine to be atomic/relaxed.  The race here is likely benign.  I'll create a patch.

---

## Comment 4 by honzab.moz@firemni.cz
*2020-02-28T20:01:23Z*

Created attachment 9129852
Bug 1607218 - Make nsProxyInfo.mResolveFlags Atomic, r=michal

---

## Comment 5 by pulsebot@bmo.tld
*2020-03-19T15:38:05Z*

Pushed by honzab.moz@firemni.cz:
https://hg.mozilla.org/integration/autoland/rev/15522501b0f1
Make nsProxyInfo.mResolveFlags Atomic, r=michal

---

## Comment 6 by cbrindusan@mozilla.com
*2020-03-19T21:58:48Z*

https://hg.mozilla.org/mozilla-central/rev/15522501b0f1

---
