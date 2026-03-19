# Comments for MOZILLA-1600567

## Comment 0 by choller@mozilla.com
*2019-12-02T10:43:33Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 66531295716a.

Assuming the assertion at

https://hg.mozilla.org/mozilla-central/file/66531295716a/gfx/layers/apz/src/APZCTreeManager.cpp#l807 

holds, I guess this could be safe in terms of memory-safety (modulo any kind of unpredictable compiler behavior, e.g. making the assignment non-atomic in some way). But it would still cause random behavior here:

https://hg.mozilla.org/mozilla-central/file/66531295716a/gfx/layers/apz/src/APZCTreeManager.cpp#l3375

Hope this helps :)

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
*2019-12-02T10:43:36Z*

Created attachment 9112831
Detailed Crash Information

---

## Comment 2 by botond@mozilla.com
*2019-12-02T16:34:29Z*

Indeed, every access to `mRootNode` should technically be guarded by `mTreeLock`. It should be easy to tweak `SendSubtreeTransformsToChromeMainThread()` so that this holds.

---

## Comment 3 by botond@mozilla.com
*2019-12-02T17:14:43Z*

This is a regression from bug 1592435.

---

## Comment 4 by botond@mozilla.com
*2019-12-02T17:16:23Z*

Created attachment 9112911
Bug 1600567 - Avoid accessing APZCTreeManager::mRootNode without mTreeLock held in SendSubtreeTransformsToChromeMainThread(). r=tnikkel

---

## Comment 5 by pulsebot@bmo.tld
*2019-12-02T20:14:04Z*

Pushed by bballo@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2cfab514df88
Avoid accessing APZCTreeManager::mRootNode without mTreeLock held in SendSubtreeTransformsToChromeMainThread(). r=tnikkel

---

## Comment 6 by shindli@mozilla.com
*2019-12-03T09:54:50Z*

https://hg.mozilla.org/mozilla-central/rev/2cfab514df88

---

## Comment 7 by jcristau@mozilla.com
*2019-12-05T13:25:21Z*

Might be worth uplifting so we don't ship this?

---

## Comment 8 by botond@mozilla.com
*2019-12-06T17:44:13Z*

Comment on attachment 9112911
Bug 1600567 - Avoid accessing APZCTreeManager::mRootNode without mTreeLock held in SendSubtreeTransformsToChromeMainThread(). r=tnikkel

### Beta/Release Uplift Approval Request
* **User impact if declined**: Data race while accessing `APZCTreeManager::mRootNode`. I believe it's benign (can't cause any user-noticeable effect), but it's better not to ship it since we know about it.
* **Is this code covered by automated tests?**: Unknown
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: I'm not in a position to verify this, but Christian might be able to by re-running the TSan check on the new code.
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Very simple fix, just moves the access into a code block below that is covered by a lock.
* **String changes made/needed**:

---

## Comment 9 by jcristau@mozilla.com
*2019-12-09T14:33:59Z*

Comment on attachment 9112911
Bug 1600567 - Avoid accessing APZCTreeManager::mRootNode without mTreeLock held in SendSubtreeTransformsToChromeMainThread(). r=tnikkel

move a check under appropriate lock, new regression in 72, approved for 72.0b5

---

## Comment 10 by dvarga@mozilla.com
*2019-12-09T18:00:39Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/e2829f8c04c1

---
