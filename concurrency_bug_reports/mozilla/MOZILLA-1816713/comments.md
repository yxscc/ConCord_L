# Comments for MOZILLA-1816713

## Comment 0 by jkratzer@mozilla.com
*2023-02-14T16:21:51Z*

The attached crash information was detected while fuzzing with ThreadSanitizer on mozilla-central revision 20230214-f45ac8766b61.

For detailed crash information, see attachment.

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

## Comment 1 by jkratzer@mozilla.com
*2023-02-14T16:21:54Z*

Created attachment 9317669
Detailed Crash Information

---

## Comment 2 by choller@mozilla.com
*2023-02-14T16:23:14Z*

This is likely a false-positive, the second stack has an uninstrumented dso (`libvulkan_lvp.so`) that we probably need to add to the suppression dso list.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2023-02-20T12:15:54Z*

This bug prevents fuzzing from making progress; however, it has low severity. It is important for fuzz blocker bugs to be addressed in a timely manner (see [here](https://firefox-source-docs.mozilla.org/tools/fuzzing/index.html#fuzz-blockers) why?).
:jimb, could you increase the severity?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#fuzz_blockers.py).

---

## Comment 4 by jimb@mozilla.com
*2023-02-20T21:24:25Z*

Marking S3 because WebGPU is not yet enabled.
Marking P1 because fuzzblockers are bad for enabling WebGPU.

---

## Comment 5 by choller@mozilla.com
*2023-02-21T09:49:25Z*

(In reply to Christian Holler (:decoder) from comment #2)
> This is likely a false-positive, the second stack has an uninstrumented dso (`libvulkan_lvp.so`) that we probably need to add to the suppression dso list.

Jason, can you make a patch based on this? Just add the relevant DSO to the `called_from_lib` list in https://searchfox.org/mozilla-central/source/mfbt/TsanOptions.h

---

## Comment 6 by jkratzer@mozilla.com
*2023-02-27T18:56:14Z*

Created attachment 9320091
Bug 1816713 - Add libvulkan to thread sanitizer suppression list r=decoder

---

## Comment 7 by pulsebot@bmo.tld
*2023-02-28T17:11:29Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fe8b2fd55315
Add libvulkan to thread sanitizer suppression list r=decoder

---

## Comment 8 by mlaza@mozilla.com
*2023-03-01T04:01:03Z*

https://hg.mozilla.org/mozilla-central/rev/fe8b2fd55315

---
