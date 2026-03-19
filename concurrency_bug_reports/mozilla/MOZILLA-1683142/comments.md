# Comments for MOZILLA-1683142

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-12-17T16:55:59Z*

**Filed by:** rmaries [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=324836457&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/QzaxBhBUSdGoaI8xLO5fBg/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2020-12-17T16:45:33.886Z] 16:45:33     INFO - TEST-START | dom/serviceworkers/test/test_fetch_event_with_thirdpartypref.html
[task 2020-12-17T16:45:38.007Z] 16:45:38     INFO - GECKO(3597) |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c60)
[task 2020-12-17T16:45:38.007Z] 16:45:38     INFO - GECKO(3597) |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c60)
[task 2020-12-17T16:45:38.007Z] 16:45:38     INFO - GECKO(3597) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1310:12 in mozilla::net::CacheEntry::OpenOutputStreamInternal(long, nsIOutputStream**)
[task 2020-12-17T16:45:38.008Z] 16:45:38     INFO - GECKO(3597) | ==================
[task 2020-12-17T16:45:38.024Z] 16:45:38     INFO - GECKO(3597) | Exiting due to channel error.
[task 2020-12-17T16:45:38.024Z] 16:45:38     INFO - GECKO(3597) | Exiting due to channel error.
[task 2020-12-17T16:45:38.024Z] 16:45:38     INFO - GECKO(3597) | Exiting due to channel error.
[task 2020-12-17T16:45:38.025Z] 16:45:38     INFO - GECKO(3597) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=51.7052) Exiting due to channel error.
[task 2020-12-17T16:45:39.045Z] 16:45:39     INFO - GECKO(3597) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=43.7812) Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=52.5024)
[task 2020-12-17T16:45:39.080Z] 16:45:39     INFO - TEST-INFO | Main app process: killed by SIGIOT
[task 2020-12-17T16:45:39.080Z] 16:45:39     INFO - Buffered messages finished
[task 2020-12-17T16:45:39.081Z] 16:45:39    ERROR - TEST-UNEXPECTED-FAIL | dom/serviceworkers/test/test_fetch_event_with_thirdpartypref.html | application terminated with exit code -6
[task 2020-12-17T16:45:39.081Z] 16:45:39     INFO - runtests.py | Application ran for: 0:01:02.003810
[task 2020-12-17T16:45:39.081Z] 16:45:39     INFO - zombiecheck | Reading PID log: /tmp/tmphcOJQepidlog
[task 2020-12-17T16:45:39.081Z] 16:45:39     INFO - ==> process 3597 launched child process 3612
[task 2020-12-17T16:45:39.081Z] 16:45:39     INFO - ==> process 3597 launched child process 3669
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - ==> process 3597 launched child process 3694
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - ==> process 3597 launched child process 3750
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - ==> process 3597 launched child process 3782
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - zombiecheck | Checking for orphan process with PID: 3782
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - zombiecheck | Checking for orphan process with PID: 3612
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - zombiecheck | Checking for orphan process with PID: 3669
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - zombiecheck | Checking for orphan process with PID: 3694
[task 2020-12-17T16:45:39.082Z] 16:45:39     INFO - zombiecheck | Checking for orphan process with PID: 3750```

---

## Comment 1 by orangefactor@bots.tld
*2020-12-21T06:27:14Z*

8 failures in 3421 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 7
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683142&startday=2020-12-14&endday=2020-12-20&tree=all

---

## Comment 2 by a.beingessner@gmail.com
*2020-12-21T21:22:43Z*

Should be fixed by Bug 1682948.

---

## Comment 3 by orangefactor@bots.tld
*2020-12-28T06:01:57Z*

8 failures in 1450 pushes (0.006 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 6
* try: 2

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683142&startday=2020-12-21&endday=2020-12-27&tree=all

---

## Comment 4 by orangefactor@bots.tld
*2021-01-04T06:09:10Z*

4 failures in 525 pushes (0.008 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 3
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683142&startday=2020-12-28&endday=2021-01-03&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2021-01-11T06:03:02Z*

8 failures in 2956 pushes (0.003 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5
* mozilla-central: 2
* try: 1

Platform breakdown:
* linux1804-64-tsan: 8

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683142&startday=2021-01-04&endday=2021-01-10&tree=all

---

## Comment 6 by aryx.bugmail@gmx-topmail.de
*2021-01-11T18:06:35Z*

No failures for the past 3 days.

---
