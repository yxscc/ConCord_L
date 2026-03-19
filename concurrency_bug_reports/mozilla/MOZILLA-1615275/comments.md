# Comments for MOZILLA-1615275

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-02-13T13:45:11Z*

**Filed by:** choller [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=288706553&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/HMvu2BrZSG-0Ylo6xmC09w/runs/0/artifacts/public/logs/live_backing.log

---

This is a data race on the `mAxisLocked` member.

---

## Comment 1 by choller@mozilla.com
*2020-02-14T10:19:25Z*

Attaching the TSan trace for better readability and to preserve it. This is for autoland revision b61bb41f31d147a3fd1ba875bbf73abb56286e67.

---

## Comment 2 by choller@mozilla.com
*2020-02-14T10:19:26Z*

Created attachment 9126687
Detailed Crash Information

---

## Comment 3 by choller@mozilla.com
*2020-02-14T10:37:49Z*

Created attachment 9126689
Bug 1615275 - Add temporary suppression for GetVelocity data race. r?botond

---

## Comment 4 by pulsebot@bmo.tld
*2020-02-14T22:22:18Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/5525a5b1d1c6
Add temporary suppression for GetVelocity data race. r=mccr8

---

## Comment 5 by shindli@mozilla.com
*2020-02-15T10:03:59Z*

https://hg.mozilla.org/mozilla-central/rev/5525a5b1d1c6

---

## Comment 6 by orangefactor@bots.tld
*2020-02-17T06:29:23Z*

10 failures in 4690 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 9
* mozilla-central: 1

Platform breakdown:
* linux64-tsan: 10

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1615275&startday=2020-02-10&endday=2020-02-16&tree=all

---

## Comment 7 by botond@mozilla.com
*2020-02-21T17:07:55Z*

We should fix this properly and remove the suppression.

---

## Comment 8 by botond@mozilla.com
*2020-02-26T23:50:38Z*

Created attachment 9129335
Bug 1615275 - Hold the APZC lock while calling Axis::EndTouch(). r=kats

---

## Comment 9 by botond@mozilla.com
*2020-02-26T23:50:58Z*

Created attachment 9129336
Bug 1615275 - Remove the temporary suppression added previously. r=decoder



Depends on D64484

---

## Comment 10 by pulsebot@bmo.tld
*2020-02-28T15:50:01Z*

Pushed by bballo@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ea8b987cc1c9
Hold the APZC lock while calling Axis::EndTouch(). r=kats
https://hg.mozilla.org/integration/autoland/rev/a86295ff4cc6
Remove the temporary suppression added previously. r=decoder

---

## Comment 11 by cbrindusan@mozilla.com
*2020-02-29T04:08:00Z*

https://hg.mozilla.org/mozilla-central/rev/ea8b987cc1c9
https://hg.mozilla.org/mozilla-central/rev/a86295ff4cc6

---

## Comment 12 by botond@mozilla.com
*2020-03-02T15:52:38Z*

Whoops, forgot to remove the leave-open keyword.

---
