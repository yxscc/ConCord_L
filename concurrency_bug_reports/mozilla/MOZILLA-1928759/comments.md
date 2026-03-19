# Comments for MOZILLA-1928759

## Comment 0 by wptsync@mozilla.bugs
*2024-11-01T22:28:48Z*

Sync web-platform-tests PR 48939 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/web-platform-tests/wpt/pull/48939
Details from upstream follow.

Kevin Ellis <kevers@google.com> wrote:
>  Fix race condition and expectations for retargeted transition test
>  
>  Ironically, this test never actually tested transition retargeting
>  but passes only if the initial style change is bundled into the first
>  style update.
>  
>  Fixed by forcing a style update before transform is set. This way,
>  the change to make the transformation 3D is actually a transition
>  retargeting. Naturally, expectations needed to be changed.
>  
>  Verified on content_shell, headless_shell, Chrome, and Firefox.
>  
>  Bug: 375286840
>  Change-Id: I1b1095b294e2c769b9a9d6c7802ef52648ccf56b
>  
>  Reviewed-on: https://chromium-review.googlesource.com/5984973
>  WPT-Export-Revision: 92acecae7d534c8bdf408b9db03939d190ff3f54

---

## Comment 1 by wptsync@mozilla.bugs
*2024-11-04T14:46:49Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=d96bd6f5245c0de9b512828e172e705ddccbee05

---

## Comment 2 by wptsync@mozilla.bugs
*2024-11-04T15:45:17Z*

# CI Results

Ran 9 Firefox configurations based on mozilla-central, and Firefox, Chrome, and Safari on GitHub CI

Total 1 tests and 1 subtests

## Status Summary

### Firefox
`OK`  : 1
`PASS`: 1

### Chrome
`OK`  : 1
`PASS`: 1

### Safari
`OK`  : 1
`PASS`: 1

## Links
[Gecko CI (Treeherder)](https://treeherder.mozilla.org/#/jobs?repo=try&revision=d96bd6f5245c0de9b512828e172e705ddccbee05)
[GitHub PR Head](https://wpt.fyi/results/?sha=8ad80ce443fe9c492c515145fbacc90cd867e444&label=pr_head)
[GitHub PR Base](https://wpt.fyi/results/?sha=8ad80ce443fe9c492c515145fbacc90cd867e444&label=pr_base)

---

## Comment 3 by pulsebot@bmo.tld
*2024-11-05T04:59:58Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/db2a5c49fec2
[wpt PR 48939] - Fix race condition and expectations for retargeted transition test, a=testonly

---

## Comment 4 by amarc@mozilla.com
*2024-11-05T09:33:12Z*

https://hg.mozilla.org/mozilla-central/rev/db2a5c49fec2

---
