# Comments for MOZILLA-1704227

## Comment 0 by twsmith@mozilla.com
*2021-04-10T00:25:50Z*

Created attachment 9214846
Detailed Crash Information

The attached crash information was detected by ThreadSanitizer while fuzzing build mozilla-central 20210409-7bc2dd06085f. Unfortunately a test case is not available.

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

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by continuation@gmail.com
*2021-04-20T14:33:03Z*

From the stacks, it looks like WebRenderBridgeParent::RecvShutdownSync() is causing WebRenderBridgeParent::ClearResources() to run on the compositor thread, and that's racing with some actual use of a WebRender data structure on a WRScene~ilder#6 thread.

---

## Comment 2 by aosmond@mozilla.com
*2021-04-22T21:50:36Z*

The scene builder thread really shouldn't be calling that API to get the CompositorBridgeParent. I suspect we can defer to this the compositor thread and avoid the race.

---

## Comment 3 by aosmond@mozilla.com
*2021-04-22T21:58:07Z*

We have a similar issue at the other call site at https://searchfox.org/mozilla-central/rev/f018480dfed4fc583703a5770a6db9ab9dc0fb99/gfx/webrender_bindings/RenderThread.cpp#1214

---

## Comment 4 by aosmond@mozilla.com
*2021-04-22T22:05:21Z*

Created attachment 9217909
Bug 1704227.

---

## Comment 5 by continuation@gmail.com
*2021-04-22T22:20:50Z*

This is a shutdown race, so I'm going to mark it as sec-moderate.

---

## Comment 6 by aosmond@mozilla.com
*2021-04-22T23:06:20Z*

Comment on attachment 9217909
Bug 1704227.

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: Given how simple the function we should be calling on the compositor thread is, I imagine they can figure out there is a race with CompositorBridgeParent/WebRenderAPI somewhat easily.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: All, disabled in ESR by default
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: Same patch should apply
* **How likely is this patch to cause regressions; how much testing does it need?**: Minimal chance of regressions

---

## Comment 7 by aosmond@mozilla.com
*2021-04-22T23:25:59Z*

FWIW, I believe a similar race could occur when a window is closed, not just shutdown.

---

## Comment 8 by continuation@gmail.com
*2021-04-22T23:29:05Z*

Thanks for the clarification. I think I'll just leave it as sec-moderate as it still seems tricky to exploit, but maybe it should be sec-high.

---

## Comment 9 by tom@mozilla.com
*2021-04-26T19:36:31Z*

Comment on attachment 9217909
Bug 1704227.

Approved to land and uplift

---

## Comment 10 by aryx.bugmail@gmx-topmail.de
*2021-04-27T10:10:28Z*

https://hg.mozilla.org/integration/autoland/rev/a9690e74a6bdfa95138c5a489ece78e72d718af7
https://hg.mozilla.org/mozilla-central/rev/a9690e74a6bd

---

## Comment 11 by pascalc@gmail.com
*2021-04-27T16:10:03Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/3f0da71b532518202a0e79eb9b73efddeee9a712

---

## Comment 12 by aosmond@mozilla.com
*2021-04-30T14:04:28Z*

Comment on attachment 9217909
Bug 1704227.

### Beta/Release Uplift Approval Request
* **User impact if declined**: Potential vulnerability and related crash at low rates observed in the wild
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The scene builder thread is posting a message to the compositor thread to do some work. We just move more of the work to the compositor thread, which is normally where that sort of thing is done which by its very nature avoids all sorts of potential races.
* **String changes made/needed**:

---

## Comment 13 by ryanvm@gmail.com
*2021-05-03T15:11:14Z*

Comment on attachment 9217909
Bug 1704227.

Approved for 88.0.1.

---

## Comment 14 by ryanvm@gmail.com
*2021-05-03T15:14:28Z*

https://hg.mozilla.org/releases/mozilla-release/rev/71818a6aa1fd

---

## Comment 15 by aosmond@mozilla.com
*2021-05-19T21:37:49Z*

*** Bug 1693765 has been marked as a duplicate of this bug. ***

---
