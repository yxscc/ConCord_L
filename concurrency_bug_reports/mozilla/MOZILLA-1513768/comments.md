# Comments for MOZILLA-1513768

## Comment 0 by wptsync@mozilla.bugs
*2018-12-13T03:11:21Z*

Sync web-platform-tests PR 14487 into mozilla-central (this bug is closed when the sync is complete).

PR: https://github.com/web-platform-tests/wpt/pull/14487
Details from upstream follow.

Mike Pennisi <mike@mikepennisi.com> wrote:
>  [resource-timing] Avoid race condition
>  
>  Depending on the scheduling of resource retrieval, performance entries
>  for the test harness files may be observable by this test. That behavior
>  is beyond the focus of this test, so such entries should be ignored if
>  present.

---

## Comment 1 by wptsync@mozilla.bugs
*2018-12-13T03:21:51Z*

Pushed to try https://treeherder.mozilla.org/#/jobs?repo=try&revision=9d4faa9d0f8806337502b47ce5a53232371bd70c

---

## Comment 2 by wptsync@mozilla.bugs
*2018-12-13T09:27:45Z*

Pushed to try (stability) https://treeherder.mozilla.org/#/jobs?repo=try&revision=352d4f38f19c62273e7d46b2e058196c14919265

---

## Comment 3 by wptsync@mozilla.bugs
*2018-12-13T09:37:07Z*

Ran 1 tests and 1 subtests
OK     : 1
PASS   : 1

---

## Comment 4 by pulsebot@bmo.tld
*2019-01-23T11:18:13Z*

Pushed by james@hoppipolla.co.uk:
https://hg.mozilla.org/integration/mozilla-inbound/rev/4b9de17fc693
[wpt PR 14487] - [resource-timing] Avoid race condition, a=testonly

---

## Comment 5 by aryx.bugmail@gmx-topmail.de
*2019-01-23T17:00:53Z*

https://hg.mozilla.org/mozilla-central/rev/4b9de17fc693

---
