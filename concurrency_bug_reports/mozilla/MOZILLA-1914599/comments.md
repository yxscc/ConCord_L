# Comments for MOZILLA-1914599

## Comment 0 by jvarga@igalia.com
*2024-08-23T11:45:02Z*



---

## Comment 1 by jvarga@igalia.com
*2024-08-23T11:48:14Z*

Created attachment 9420516
Bug 1914599 - Make it more likely to observe a test failure; r=#dom-storage


This patch is not intended for landing.

---

## Comment 2 by jvarga@igalia.com
*2024-10-03T11:10:42Z*

Created attachment 9428782
Bug 1914599 - Fix a potential race between OpenDatabaseOp and GetDatabasesOp; r=#dom-storage

---

## Comment 3 by pulsebot@bmo.tld
*2024-10-09T18:22:42Z*

Pushed by jvarga@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2537905f1395
Fix a potential race between OpenDatabaseOp and GetDatabasesOp; r=dom-storage-reviewers,jari

---

## Comment 4 by ctuns@mozilla.com
*2024-10-09T21:48:28Z*

https://hg.mozilla.org/mozilla-central/rev/2537905f1395

---

## Comment 5 by ryanvm@gmail.com
*2024-10-11T00:19:52Z*

Please nominate this for Beta & ESR128 when you're comfortable doing so.

---

## Comment 6 by jvarga@igalia.com
*2024-10-17T13:44:14Z*

Comment on attachment 9428782
Bug 1914599 - Fix a potential race between OpenDatabaseOp and GetDatabasesOp; r=#dom-storage

### Beta/Release Uplift Approval Request
* **User impact if declined/Reason for urgency**: Applications that use indexedDB.databases() may sometimes still get incorrect results.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The patch is relatively small, and the feature has good coverage through WPT tests.
* **String changes made/needed**: None
* **Is Android affected?**: Yes

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Next major ESR 140 seems to be quite far off, and users could benefit from the fix sooner. The patch also carries minimal risk IMO.
* **User impact if declined**: Applications that use indexedDB.databases() may sometimes still get incorrect results.
* **Fix Landed on Version**: 133
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: The patch is relatively small, and the feature has good coverage through WPT tests.

---

## Comment 7 by ryanvm@gmail.com
*2024-10-17T15:21:33Z*

Comment on attachment 9428782
Bug 1914599 - Fix a potential race between OpenDatabaseOp and GetDatabasesOp; r=#dom-storage

Approved for 132.0b9 and 128.4esr.

---

## Comment 8 by pulsebot@bmo.tld
*2024-10-17T15:22:34Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/4bf6f32a792d

---

## Comment 9 by pulsebot@bmo.tld
*2024-10-17T15:29:25Z*

https://hg.mozilla.org/releases/mozilla-esr128/rev/2a7a12771c62

---
