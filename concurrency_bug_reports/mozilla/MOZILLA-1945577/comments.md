# Comments for MOZILLA-1945577

## Comment 0 by bvandersloot@mozilla.com
*2025-02-03T17:32:03Z*

We don't want to support this.

---

## Comment 1 by bvandersloot@mozilla.com
*2025-03-11T15:23:01Z*

Created attachment 9471110
Bug 1945577 - Remove all traces of the Metadata endpoint and its uses - r=#anti-tracking!

---

## Comment 2 by pulsebot@bmo.tld
*2025-03-25T14:28:18Z*

Pushed by bvandersloot@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/bad19f7c69d8
Remove all traces of the Metadata endpoint and its uses - r=anti-tracking-reviewers,webidl,emilio,timhuang

---

## Comment 3 by amarc@mozilla.com
*2025-03-25T16:14:47Z*

Backed out for causing junit failures @ PromptDelegateTest
* [Backout link](https://hg.mozilla.org/integration/autoland/rev/f126f14582e485dc66f7f974a65ece30c3dc9ded)
* [Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&duplicate_jobs=visible&group_state=expanded&resultStatus=testfailed%2Cbusted%2Cexception%2Crunnable&revision=ac306661cb214c5c27e69912f7171fc5d61d5009&searchStr=junit) 
* [Failure Log](https://treeherder.mozilla.org/logviewer?job_id=500896764&repo=autoland&lineNumber=13452) 
* [Failure Log -> TV failure](https://treeherder.mozilla.org/logviewer?job_id=500895870&repo=autoland&lineNumber=2872)

---

## Comment 4 by bvandersloot@mozilla.com
*2025-03-31T14:50:07Z*

Need to fix a GeckoView test!

---

## Comment 5 by pulsebot@bmo.tld
*2025-04-10T11:44:52Z*

Pushed by bvandersloot@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f4e3d6003f0b
Remove all traces of the Metadata endpoint and its uses - r=anti-tracking-reviewers,webidl,emilio,timhuang,geckoview-reviewers,m_kato

---

## Comment 6 by ctuns@mozilla.com
*2025-04-10T16:39:19Z*

https://hg.mozilla.org/mozilla-central/rev/f4e3d6003f0b

---
