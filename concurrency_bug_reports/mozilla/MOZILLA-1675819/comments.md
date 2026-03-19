# Comments for MOZILLA-1675819

## Comment 0 by ytausky@mozilla.com
*2020-11-06T17:15:38Z*

Due to those race conditions it fails intermittently, so it should be fixed.

---

## Comment 1 by ytausky@mozilla.com
*2020-11-06T18:30:55Z*

Created attachment 9186319
Bug 1675819 - Remove code duplication and race conditions from test r=#dom-workers-and-storage-reviewers


Before this commit, this test suite had race conditions between an
iframe sending a message to its parent and the parent installing a
listener for the message. This caused a lot of intermittent test
failures. This commit attempts to solve the problem while removing
duplicated code as well.

---

## Comment 2 by pulsebot@bmo.tld
*2020-11-13T00:51:07Z*

Pushed by ytausky@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0d266f3af742
Remove code duplication and race conditions from test r=dom-workers-and-storage-reviewers,asuth

---

## Comment 3 by wptsync@mozilla.bugs
*2020-11-13T01:01:32Z*

Created web-platform-tests PR https://github.com/web-platform-tests/wpt/pull/26516 for changes under testing/web-platform/tests

---

## Comment 4 by wptsync@mozilla.bugs
*2020-11-13T10:07:52Z*

Upstream PR merged by moz-wptsync-bot

---

## Comment 5 by dluca@mozilla.com
*2020-11-13T10:16:28Z*

https://hg.mozilla.org/mozilla-central/rev/0d266f3af742

---
