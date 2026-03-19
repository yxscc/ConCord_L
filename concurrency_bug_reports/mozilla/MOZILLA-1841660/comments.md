# Comments for MOZILLA-1841660

## Comment 0 by nika@thelayzells.com
*2023-07-04T16:43:38Z*

In bug 1828265, the startup cache thread was changed to be a task on the background threadpool. In order to allow blocking on this, the code was changed to use a monitor to notify a waiting thread at the end of the function rather than joining the thread (https://searchfox.org/mozilla-central/rev/7907fd85f6fd1cee3acaddbaf27a76b23d6d9993/startupcache/StartupCache.cpp#722-724).

Unfortunately, this missed a hidden early return in the function, as `MMAP_FAULT_HANDLER_CATCH` can early return on both Linux and Windows if a mmap fault was caught (https://searchfox.org/mozilla-central/rev/7907fd85f6fd1cee3acaddbaf27a76b23d6d9993/mozglue/misc/MmapFaultHandler.h#21,105).

We should fix this to make sure we always signal the monitor when exiting this task, even if a mmap fault was caught.

---

## Comment 1 by nika@thelayzells.com
*2023-07-04T16:57:21Z*

Created attachment 9342247
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup


In a previous change to this logic, we missed a hidden early return in
the `MMAP_FAULT_HANDLER_CATCH()` macro which can early return on both
Linux and Windows. If this is hit, we could end up blocking at various
points waiting for the StartupCache to be prefetched.

This patch changes the logic to notify to happen in a ScopeExit instead,
ensuring that it'll happen on all return paths.

---

## Comment 2 by nika@thelayzells.com
*2023-07-04T18:06:44Z*

Marking this patch as blocking bug 1840665 as it could potentially be the cause of that issue.

---

## Comment 3 by nika@thelayzells.com
*2023-07-04T19:04:10Z*

Created attachment 9342261
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup


In a previous change to this logic, we missed a hidden early return in
the `MMAP_FAULT_HANDLER_CATCH()` macro which can early return on both
Linux and Windows. If this is hit, we could end up blocking at various
points waiting for the StartupCache to be prefetched.

This patch changes the logic to notify to happen in a ScopeExit instead,
ensuring that it'll happen on all return paths.

In addition, there was another potential deadlock due to the
ThreadedPrefetch thread acquiring mTableLock. This was fixed by passing
in the pointers in the runnable instead. This should be OK as we are
making sure to block on ThreadedPrefetch before we clear the startup
data already.

Original Revision: https://phabricator.services.mozilla.com/D182732

---

## Comment 4 by nika@thelayzells.com
*2023-07-04T19:08:12Z*

Comment on attachment 9342247
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

### Beta/Release Uplift Approval Request
* **User impact if declined**: Potential startup deadlock if StartupCache is corrupted
* **Is this code covered by automated tests?**: No
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Medium
* **Why is the change risky/not risky? (and alternatives if risky)**: Changes to startup cache are always at least somewhat risky due to how important they are, but this should fix a known issue with the browser hanging at startup when the startup cache file has been partially truncated.

Jesup has manually verified that this fix prevents the startup hang in that scenario on a local machine.
* **String changes made/needed**: None
* **Is Android affected?**: Yes

---

## Comment 5 by pulsebot@bmo.tld
*2023-07-04T19:20:15Z*

Pushed by nlayzell@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f745813dc108
Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

---

## Comment 6 by pulsebot@bmo.tld
*2023-07-04T19:50:47Z*

Pushed by ctuns@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/6801350ec5da
Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

---

## Comment 7 by ctuns@mozilla.com
*2023-07-04T19:51:14Z*

https://hg.mozilla.org/mozilla-central/rev/6801350ec5da

---

## Comment 8 by dmeehan@mozilla.com
*2023-07-04T20:45:13Z*

Comment on attachment 9342247
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

Approved for Desktop 116.0b2 and Fenix/Focus 116.0b1

---

## Comment 9 by dmeehan@mozilla.com
*2023-07-04T20:52:33Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/2251a5bd1148

---

## Comment 10 by dmeehan@mozilla.com
*2023-07-04T23:49:44Z*

Comment on attachment 9342247
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

Approved for Desktop 115.0 and Fenix/Focus 115.0.1

---

## Comment 11 by dmeehan@mozilla.com
*2023-07-04T23:59:08Z*

https://hg.mozilla.org/releases/mozilla-release/rev/d8b26f0caa1f

---

## Comment 12 by nerli@mozilla.com
*2023-07-05T04:08:44Z*

https://hg.mozilla.org/mozilla-central/rev/f745813dc108

---

## Comment 13 by rjesup@jesup.org
*2023-07-06T12:23:34Z*

Marking actual regressor as bug 1746447.   This user-level bug was caused by the deadlock introduced for corrupt startupcache files in that bug, and Nika's final patch (comment 3) solves both possible hangs.  The original patch only fixed hangs caused by an mmap failure trying to map the startupcache file, which we have no evidence for ever having happened in practice.

---

## Comment 14 by ryanvm@gmail.com
*2023-07-07T15:35:21Z*

Comment on attachment 9342247
Bug 1841660 - Fix potential deadlock waiting for StartupCache ThreadedPrefetch, r=jesup

Given that the primary impact in the wild was for Fenix, it doesn't seem like we need to rush this into a dot release for ESR. Approved for 115.1esr.

---

## Comment 15 by pulsebot@bmo.tld
*2023-07-07T15:46:06Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/f715298e9a6a

---

## Comment 16 by ryanvm@gmail.com
*2023-07-07T15:47:12Z*

https://hg.mozilla.org/releases/mozilla-esr115/rev/f715298e9a6a

---
