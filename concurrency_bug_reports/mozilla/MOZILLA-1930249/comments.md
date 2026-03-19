# Comments for MOZILLA-1930249

## Comment 0 by wptsync@mozilla.bugs
*2024-11-08T20:30:01Z*

Sync web-platform-tests PR 49075 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/web-platform-tests/wpt/pull/49075
Details from upstream follow.

Kevin Ellis <kevers@google.com> wrote:
>  Fix race condition in pointerevent_pointerId_scope
>  
>  The load event waits for resources such as images and stylesheets to
>  load, but does not guarantee that child iframes have loaded. This
>  test was flaking on debug and MSAN builds which are inherently slower
>  and susceptible to race conditions. This patch addresses the race
>  condition by deferring loading the iframe until we can trap the signal
>  that loading is complete, and is a speculative fix for the flake.
>  
>  Several other tests in this directory also use iframes and may have
>  the same race condition. Deferring adding a common resource tool
>  for a frame load promise pending further investigation of these other
>  tests.
>  
>  Bug: 352327319
>  Change-Id: I7a815916a62b00ac78ed1fbdc884a61c9c8de152
>  
>  Reviewed-on: https://chromium-review.googlesource.com/6000632
>  WPT-Export-Revision: 16c33e9cc9eab8193cb5c4129785ef0df8bff7f5

---

## Comment 1 by wptsync@mozilla.bugs
*2024-11-11T16:39:46Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=120a1db95c2237455cd604da212ea7d2ec3c4880

---

## Comment 2 by wptsync@mozilla.bugs
*2024-11-11T17:45:02Z*

# CI Results

Ran 0 Firefox configurations based on mozilla-central, and Firefox, Chrome, and Safari on GitHub CI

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
[GitHub PR Head](https://wpt.fyi/results/?sha=1451e16cfea1ec0fcf868b6a6a933c2d0701c75c&label=pr_head)
[GitHub PR Base](https://wpt.fyi/results/?sha=1451e16cfea1ec0fcf868b6a6a933c2d0701c75c&label=pr_base)

---

## Comment 3 by pulsebot@bmo.tld
*2024-11-13T09:25:54Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/be6f4b213f22
[wpt PR 49075] - Fix race condition in pointerevent_pointerId_scope, a=testonly

---

## Comment 4 by smolnar@mozilla.com
*2024-11-13T16:15:05Z*

https://hg.mozilla.org/mozilla-central/rev/be6f4b213f22

---
