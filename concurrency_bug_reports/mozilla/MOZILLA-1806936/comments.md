# Comments for MOZILLA-1806936

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-22T02:17:23Z*

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=400434058&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/cm8dw35EQWGSTEH_Md8cwg/runs/0/artifacts/public/logs/live_backing.log

---
```

```

---

## Comment 1 by ryanvm@gmail.com
*2022-12-22T02:18:47Z*

Ran into this while getting the wdspec tests working in TSAN mode (bug 1806934).

---

## Comment 2 by ryanvm@gmail.com
*2022-12-22T21:01:17Z*

Created attachment 9309623
tsan log

---

## Comment 3 by orangefactor@bots.tld
*2022-12-26T06:37:05Z*

2 failures in 2999 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2022-12-19&endday=2022-12-25&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2023-01-02T06:29:11Z*

2 failures in 1328 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2022-12-26&endday=2023-01-01&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2023-01-09T06:03:09Z*

16 failures in 2607 pushes (0.006 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* mozilla-central: 2
* try: 8

Platform and build breakdown:
* linux1804-64-tsan-qr: 16
  * opt: 16

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2023-01-02&endday=2023-01-08&tree=all

---

## Comment 6 by tihuang@mozilla.com
*2023-01-12T13:30:26Z*

Created attachment 9311965
Bug 1806936 - Use Atomic on the mIsClosed in the Classifier. r?dimi!


This patch wrap the mIsClosed with Atomic to avoid race condition
between the main thread and the worker thread.

---

## Comment 7 by orangefactor@bots.tld
*2023-01-16T06:27:11Z*

9 failures in 3530 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* autoland: 7
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 9
  * opt: 9

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2023-01-09&endday=2023-01-15&tree=all

---

## Comment 8 by pulsebot@bmo.tld
*2023-01-17T09:27:20Z*

Pushed by tihuang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6090ae19f68c
Use Atomic on the mIsClosed in the Classifier. r=dimi

---

## Comment 9 by mlaza@mozilla.com
*2023-01-17T16:19:42Z*

https://hg.mozilla.org/mozilla-central/rev/6090ae19f68c

---

## Comment 10 by orangefactor@bots.tld
*2023-01-23T06:15:28Z*

4 failures in 3717 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 2
* mozilla-central: 1
* try: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2023-01-16&endday=2023-01-22&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2023-01-30T06:22:32Z*

2 failures in 3914 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 2

Platform and build breakdown:
* linux1804-64-tsan-qr: 2
  * opt: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2023-01-23&endday=2023-01-29&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2023-02-27T06:56:15Z*

1 failures in 3643 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-release: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1806936&startday=2023-02-20&endday=2023-02-26&tree=all

---
