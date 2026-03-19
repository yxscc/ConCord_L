# Comments for MOZILLA-1935486

## Comment 0 by wptsync@mozilla.bugs
*2024-12-05T18:18:18Z*

Sync web-platform-tests PR 49546 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/web-platform-tests/wpt/pull/49546
Details from upstream follow.

Kevin Ellis <kevers@google.com> wrote:
>  Fix race condition in transition-behavior test
>  
>  Depending on whether the .test-case style was parsed in time for the
>  first style calculation we can get 1 or 3 transitions starting. Fix by ensure a style update ahead of setting the transition property.
>  
>  Bug: 381132303
>  Change-Id: If13c2a13cb93d4b6452aa2ed55551e0f782b4c1f
>  Reviewed-on: https://chromium-review.googlesource.com/6064022
>  WPT-Export-Revision: e80e840261abc00042d8929958c518ae6620a6fb

---

## Comment 1 by wptsync@mozilla.bugs
*2024-12-05T19:46:02Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=9070e8765e52f785e3dc8825f9f47a7e489928ef

---

## Comment 2 by wptsync@mozilla.bugs
*2024-12-05T22:25:54Z*

# CI Results

Ran 0 Firefox configurations based on mozilla-central, and Firefox, Chrome, and Safari on GitHub CI

Total 1 tests and 6 subtests

## Status Summary

### Firefox
`OK`  : 1
`PASS`: 6

### Chrome
`OK`  : 1
`PASS`: 6

### Safari
`OK`  : 1
`PASS`: 6

## Links
[GitHub PR Head](https://wpt.fyi/results/?sha=c212c9a3fbe17b657ed6cdac467781e2253a0a19&label=pr_head)
[GitHub PR Base](https://wpt.fyi/results/?sha=c212c9a3fbe17b657ed6cdac467781e2253a0a19&label=pr_base)

---

## Comment 3 by pulsebot@bmo.tld
*2024-12-10T10:25:36Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a92475a2412c
[wpt PR 49546] - Fix race condition in transition-behavior test, a=testonly

---

## Comment 4 by nfay@mozilla.com
*2024-12-10T16:43:08Z*

https://hg.mozilla.org/mozilla-central/rev/a92475a2412c

---
