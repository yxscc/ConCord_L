# Comments for MOZILLA-1461496

## Comment 0 by wptsync@mozilla.bugs
*2018-05-14T22:03:23Z*

Sync web-platform-tests PR 10997 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/w3c/web-platform-tests/pull/10997
Details from upstream follow.

Kristoffer Erlandsson <kerl@google.com> wrote:
>  Add test to verify a particular PeerConnection setup does not deadlock
>  
>  Does the connection setup in a specific sequence that historically
>  triggered a deadlock (https://crbug.com/736725). The test simply
>  verifies this specific sequence completes without errors or timeout.
>  
>  Verified it fails on the deadlock by running the test on the parent commit
>  (2485344d4e8792bc4f9716deadda41fbc0d89ad9) of the original bug fix.
>  
>  BUG=chromium:840737
>  
>  Change-Id: I93d9d8cb50cad9629268971520de489450d8649b
>  
>  Reviewed-on: https://chromium-review.googlesource.com/1057249
>  WPT-Export-Revision: ea46f5166337cbe0b48fb65f1803fb1a0319985d

---

## Comment 1 by wptsync@mozilla.bugs
*2018-05-14T22:11:23Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=a0b253460ed9cccd7f5b6bb6e4e9e3d4553f318f

---

## Comment 2 by wptsync@mozilla.bugs
*2018-05-14T23:51:37Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=bd3c8c5a5dc8eb9c4451f65acc5b0765d9726ffc

---

## Comment 3 by wptsync@mozilla.bugs
*2018-05-19T21:29:03Z*

Ran 1 tests and 1 subtests
OK     : 1
PASS   : 1

---

## Comment 4 by pulsebot@bmo.tld
*2018-05-20T19:24:52Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/4a5ab590207d
[wpt PR 10997] - Add test to verify a particular PeerConnection setup does not deadlock, a=testonly

---

## Comment 5 by apavel@mozilla.com
*2018-05-21T09:58:15Z*

https://hg.mozilla.org/mozilla-central/rev/4a5ab590207d

---
