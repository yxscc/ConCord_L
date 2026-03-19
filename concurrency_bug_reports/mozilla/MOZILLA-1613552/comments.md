# Comments for MOZILLA-1613552

## Comment 0 by wptsync@mozilla.bugs
*2020-02-06T01:11:36Z*

Sync web-platform-tests PR 21618 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/web-platform-tests/wpt/pull/21618
Details from upstream follow.

Patrick Shaughnessy <pshaughn@comcast.net> wrote:
>  Fix timeout vs. task-queue race conditions in promise rejection tests
>  
>  Reviewed in https://github.com/servo/servo/pull/25698.

---

## Comment 1 by wptsync@mozilla.bugs
*2020-02-10T16:07:41Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=0ffb213cd8b032b62663c73c5bb18f3ea7673fc7

---

## Comment 2 by wptsync@mozilla.bugs
*2020-02-10T16:56:18Z*

# CI Results

Ran 13 Firefox configurations based on mozilla-central, and Firefox, Chrome, and Safari on GitHub CI

Total 48 tests

## Status Summary

### Firefox
OK   : 5
PASS : 153[GitHub] 196[Gecko-android-em-7.0-x86_64-debug-geckoview, Gecko-android-em-7.0-x86_64-opt-geckoview, Gecko-linux1804-64-asan-opt, Gecko-linux1804-64-debug, Gecko-linux1804-64-opt, Gecko-linux1804-64-qr-debug, Gecko-linux1804-64-qr-opt, Gecko-windows10-64-debug, Gecko-windows10-64-opt, Gecko-windows10-64-qr-debug, Gecko-windows10-64-qr-opt, Gecko-windows7-32-debug, Gecko-windows7-32-opt]

### Chrome
OK   : 5
PASS : 153

### Safari
OK   : 4
PASS : 114
FAIL : 3
ERROR: 1

## Links
[Gecko CI (Treeherder)](https://treeherder.mozilla.org/#/jobs?repo=try&revision=0ffb213cd8b032b62663c73c5bb18f3ea7673fc7)
[GitHub PR Head](https://wpt.fyi/results/?sha=3eee5d4fd4e50a00a701b986565f135431465984&label=pr_head)
[GitHub PR Base](https://wpt.fyi/results/?sha=3eee5d4fd4e50a00a701b986565f135431465984&label=pr_base)

---

## Comment 3 by pulsebot@bmo.tld
*2020-02-14T19:17:29Z*

Pushed by wptsync@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/5619bf9ca536
[wpt PR 21618] - Fix timeout vs. task-queue race conditions in promise rejection tests, a=testonly

---

## Comment 4 by shindli@mozilla.com
*2020-02-15T10:00:59Z*

https://hg.mozilla.org/mozilla-central/rev/5619bf9ca536

---
