# Comments for MOZILLA-1807157

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-22T21:03:11Z*

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=400519728&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/UAKmL0CES6K9L6kwNkiNYw/runs/0/artifacts/public/logs/live_backing.log

---
```
Encountered intermittently when running mochitest-devtools in TSAN mode.
```

---

## Comment 1 by ryanvm@gmail.com
*2022-12-22T21:04:59Z*

Created attachment 9309625
tsan log

Doesn't look like the same race as bug 1806936, but feel free to dupe it over if it is.

---

## Comment 2 by orangefactor@bots.tld
*2022-12-26T06:41:11Z*

3 failures in 2999 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 3

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2022-12-19&endday=2022-12-25&tree=all

---

## Comment 3 by ncsoregi@mozilla.com
*2022-12-31T23:28:20Z*

First occurrence so far on mozilla-central: [push](https://treeherder.mozilla.org/jobs?repo=mozilla-central&searchStr=Linux%2C18.04%2Cx64%2CWebRender%2Ctsan%2Copt%2CMochitests%2Cwithout%2Ce10s%2Cor%2Cfission%2Ctest-linux1804-64-tsan-qr%2Fopt-mochitest-chrome-1proc%2Cc4&tochange=c03e05cad1390acfdb74e1085503396522b8cbbb&fromchange=1de20be14b0d2c1f6897654fe57c659bcfdf5df6&group_state=expanded&selectedTaskRun=MKrqqcEISZGDtUvaMEM4tg.1)

---

## Comment 4 by orangefactor@bots.tld
*2023-01-02T06:09:50Z*

3 failures in 1328 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 2
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2022-12-26&endday=2023-01-01&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2023-01-09T06:06:19Z*

6 failures in 2607 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 6
  * opt: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2023-01-02&endday=2023-01-08&tree=all

---

## Comment 6 by tihuang@mozilla.com
*2023-01-12T21:16:25Z*

Created attachment 9312056
Bug 1807157 - Add a mUpdateObserverLock in nsUrlClassifierDBService to protect mUpdateObserver. r?dimi!


The member variable mUpdateObserver of nsUrlClassifierDBService can be
accessed by both the main thread and the worker thread. This patch adds
a lock to protect it from race condition.

---

## Comment 7 by orangefactor@bots.tld
*2023-01-16T06:04:07Z*

3 failures in 3530 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 3
  * opt: 3

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2023-01-09&endday=2023-01-15&tree=all

---

## Comment 8 by pulsebot@bmo.tld
*2023-01-18T12:54:40Z*

Pushed by tihuang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4b3c3c2c4825
Add a mUpdateObserverLock in nsUrlClassifierDBService to protect mUpdateObserver. r=dimi

---

## Comment 9 by sstanca@mozilla.com
*2023-01-19T04:50:23Z*

https://hg.mozilla.org/mozilla-central/rev/4b3c3c2c4825

---

## Comment 10 by orangefactor@bots.tld
*2023-01-23T06:01:50Z*

6 failures in 3717 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 6
  * opt: 6

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2023-01-16&endday=2023-01-22&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2023-01-30T06:11:53Z*

1 failures in 3914 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2023-01-23&endday=2023-01-29&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2023-02-06T06:42:49Z*

1 failures in 3606 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1807157&startday=2023-01-30&endday=2023-02-05&tree=all

---
