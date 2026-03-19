# Comments for MOZILLA-1676257

## Comment 0 by choller@mozilla.com
*2020-11-09T20:32:33Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try based on m-c revision ffeebb5c7d51e7d63b60c225057717e46231d59c.

For detailed crash information, see attachment.

Marking s-s because there are some RefPtr signatures in one of the stacks. I quickly looked over this and I believe the race is on `mSnapshot`, but that's not the RefPtr going away here. In any case, it would be good if a developer looked over this before opening.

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
*2020-11-09T20:32:34Z*

Created attachment 9186745
Detailed Crash Information

---

## Comment 2 by dveditz@mozilla.com
*2020-11-11T22:13:23Z*

jimm: who should look into this? Potentially dangerous race but we need someone with expertise to double-check that.

---

## Comment 3 by lsalzman@mozilla.com
*2020-11-12T00:31:20Z*

This race is benign, as the DrawTargetSkia that is using the SourceSurfaceSkia is actually going away. It's essentially harmless whether or not it ends up using the value that is in contention here and possibly unlocking a mutex based on that value that is designed to protect against multiple users inside the SourceSkia. I will put up a patch to make this value an Atomic<DrawTargetSkia*> which should at least get rid of the warning and ensure the value is accessed in an atomic/deterministic fashion.

I think it would be fine to just leave this a sec-moderate since I don't expect this has any exploits.

---

## Comment 4 by lsalzman@mozilla.com
*2020-11-12T00:33:25Z*

Created attachment 9187274
Bug 1676257 - make SourceSurfaceSkia's draw target pointer atomic. r?mattwoodrow

---

## Comment 5 by dveditz@mozilla.com
*2020-11-12T04:54:12Z*

From your description it sounds non-exploitable, but I'll leave it hidden for now.

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2020-11-12T09:52:15Z*

https://hg.mozilla.org/integration/autoland/rev/048071ee01e0fbf0903d47b25b6d122f24c9ef7f
https://hg.mozilla.org/mozilla-central/rev/048071ee01e0

---
