# Comments for MOZILLA-1823925

## Comment 0 by gtatum@mozilla.com
*2023-03-22T14:24:36Z*

The identify language has a race condition where the `identifyLanguage` call is not waiting on constructor, which leads to errors on the first detection.

---

## Comment 1 by gtatum@mozilla.com
*2023-03-22T15:18:12Z*

Created attachment 9324434
Bug 1823925 - Fix race condition with language id engine creation; r?nordzilla!



Depends on D171616

---

## Comment 2 by gtatum@mozilla.com
*2023-03-22T15:18:16Z*

Created attachment 9324435
Bug 1823925 - Drive by fix transient about:translations test errors; r?nordzilla!


The tests were always outputing language id errors, since it couldn't
start the engine. This makes it so that tests always have a mock of some
kind.

Depends on D173288

---

## Comment 3 by pulsebot@bmo.tld
*2023-03-24T00:05:24Z*

Pushed by gtatum@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/a62d77bfac0b
Fix race condition with language id engine creation; r=nordzilla
https://hg.mozilla.org/integration/autoland/rev/841d7b8b856b
Drive by fix transient about:translations test errors; r=nordzilla

---

## Comment 4 by abutkovits@mozilla.com
*2023-03-24T04:41:20Z*

Backed out for causing failures at browser_full_page.js.

Backout link: https://hg.mozilla.org/integration/autoland/rev/824c14ab68396152de37a562f09df8ce71f924bf

Push where failures started: https://treeherder.mozilla.org/jobs?repo=autoland&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel&revision=457474e589d4544345a1f55d4343a4b70ded1d1e&selectedTaskRun=Hrqjdo8ESFSvywMOFoyoyw.0

Failure log: https://treeherder.mozilla.org/logviewer?job_id=410034037&repo=autoland&lineNumber=11999

---

## Comment 5 by pulsebot@bmo.tld
*2023-03-24T20:35:11Z*

Pushed by gtatum@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2d3bd9407130
Fix race condition with language id engine creation; r=nordzilla
https://hg.mozilla.org/integration/autoland/rev/e8e2efcca2e1
Drive by fix transient about:translations test errors; r=nordzilla

---

## Comment 6 by smolnar@mozilla.com
*2023-03-25T09:06:51Z*

https://hg.mozilla.org/mozilla-central/rev/2d3bd9407130
https://hg.mozilla.org/mozilla-central/rev/e8e2efcca2e1

---
