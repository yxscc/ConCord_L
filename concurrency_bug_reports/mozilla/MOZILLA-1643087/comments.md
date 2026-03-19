# Comments for MOZILLA-1643087

## Comment 0 by kjacobs.bugzilla@gmail.com
*2020-06-03T17:49:30Z*

Bug 1614605 whitelisted a TSAN false positive in SanctionsTestServer and OCSPStaplingServer (more specifically, in the TLSServer library that they both use). 

The latest NSS uplift [1] is somehow causing this false positive to show up via BadCertAndPinningServer (which also uses this library). The same thing happens locally, though only with a brand new cert9.db. If the test is repeated, TSAN no longer detects it and the test completes successfully. 

Extending the same suppression fixes the issue [2]. 

[1] https://treeherder.mozilla.org/#/jobs?repo=try&revision=7454be159a07c6a52c3a15bc79e66a035525606c&selectedTaskRun=LBp6I_hfRgOlzNh4CPDajg-0
[2] https://treeherder.mozilla.org/#/jobs?repo=try&revision=2028ae770332c58c236c768fd04c32295a8bdfa7

---

## Comment 1 by kjacobs.bugzilla@gmail.com
*2020-06-03T17:54:15Z*

Created attachment 9153912
Bug 1643087 - Extend TSAN false-positive suppression to BadCertAndPinningServer.

---

## Comment 2 by pulsebot@bmo.tld
*2020-06-03T19:15:44Z*

Pushed by ccoroiu@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d90b13b1635f
Extend TSAN false-positive suppression to BadCertAndPinningServer. r=keeler

---

## Comment 3 by dluca@mozilla.com
*2020-06-04T04:21:52Z*

https://hg.mozilla.org/mozilla-central/rev/d90b13b1635f

---
