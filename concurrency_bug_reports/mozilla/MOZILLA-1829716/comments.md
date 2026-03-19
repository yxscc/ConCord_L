# Comments for MOZILLA-1829716

## Comment 0 by jcoppeard@mozilla.com
*2023-04-24T17:53:24Z*

While looking at benchmarks I noticed some bimodal results.  It turns out that there's a race condition when updating the number of marking threads that have work to do.  

This counter is used to detect termination, and when it hits zero any threads that are not marking will exit.  One place this is incremented on a marking thread when it is resumed after receiving new work to do.  This is too late, as its value may reach zero before the thread runs and other threads may incorrectly determine that there is no more work and exit.

---

## Comment 1 by jcoppeard@mozilla.com
*2023-04-24T17:59:51Z*

Created attachment 9330029
Bug 1829716 - Increment parallel marking active task counter before returning from donation r?sfink


This fixes a race condition where the task had been given work to do but the
counter was not updated until the task ran.

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2023-04-24T18:31:57Z*

Set release status flags based on info from the regressing bug 1819126

---

## Comment 3 by pulsebot@bmo.tld
*2023-04-27T09:07:21Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/109901ec3e61
Increment parallel marking active task counter before returning from donation r=sfink

---

## Comment 4 by nfay@mozilla.com
*2023-04-27T21:34:59Z*

https://hg.mozilla.org/mozilla-central/rev/109901ec3e61

---

## Comment 5 by ryanvm@gmail.com
*2023-04-30T20:01:47Z*

Jon, did you want to nominate this for Beta approval before we build the RC for Fx113? Please do so ASAP if yes.

---

## Comment 6 by jcoppeard@mozilla.com
*2023-05-02T07:51:05Z*

(In reply to Ryan VanderMeulen [:RyanVM] from comment #5)
Parallel marking is not enabled by default yet, so no need to uplift this.

---
