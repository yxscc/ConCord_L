# Comments for MOZILLA-1754608

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-02-10T00:20:07Z*

**Filed by:** ctuns [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=367309030&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/fGGfbhiOTb-oD-fAizjDiQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2022-02-09T23:27:01.739Z] 23:27:01     INFO -  TEST-PASS | security/manager/ssl/tests/unit/test_validity.js | took 2984ms
[task 2022-02-09T23:27:01.742Z] 23:27:01     INFO -  Retrying tests that failed when run in parallel.
[task 2022-02-09T23:27:01.744Z] 23:27:01     INFO -  TEST-START | netwerk/test/unit/test_trr.js
[task 2022-02-09T23:27:31.916Z] 23:27:31  WARNING -  TEST-UNEXPECTED-FAIL | netwerk/test/unit/test_trr.js | xpcshell return code: -6
[task 2022-02-09T23:27:31.916Z] 23:27:31     INFO -  TEST-INFO took 30171ms
[task 2022-02-09T23:27:31.916Z] 23:27:31     INFO -  >>>>>>>
[task 2022-02-09T23:27:31.918Z] 23:27:31     INFO -  PID 22240 | start!
[task 2022-02-09T23:27:31.918Z] 23:27:31     INFO -  TEST-PASS | netwerk/test/unit/test_trr.js | setup - [setup : 10] "33846" != null
```

---

## Comment 1 by fbraun@mozilla.com
*2022-02-10T05:51:10Z*

Created attachment 9263218
tsan-log.txt

Drive-by comment, extracting the tsan log from the treeherder file (which is bound to expire eventually)

---

## Comment 2 by jstutte@mozilla.com
*2022-02-10T10:59:48Z*

The stack seems to point to [`TRRService::Observe`](https://searchfox.org/mozilla-central/rev/38652b98c6dd3bf42403eeb8c5305902b9a6e938/netwerk/dns/TRRService.cpp#522) and [`TRRService::ConfirmationContext`](https://searchfox.org/mozilla-central/rev/38652b98c6dd3bf42403eeb8c5305902b9a6e938/netwerk/dns/TRRService.h#193).

---

## Comment 3 by continuation@gmail.com
*2022-02-10T17:28:02Z*

From the line numbers, it looks like a race on TRRService::ConfirmationContext::mTask.

---

## Comment 4 by dd.mozilla@gmail.com
*2022-02-11T09:07:12Z*

Valentin, can you take a look?

---

## Comment 5 by valentin.gosu@gmail.com
*2022-02-17T09:43:55Z*

This is indeed a race on mTask caused by us using the [address of the task object](https://searchfox.org/mozilla-central/rev/9bed2623831804ac086bbb80cb666e5c3b00416a/netwerk/dns/TRRService.h#260) to check if we should [trigger a new confirmation](https://searchfox.org/mozilla-central/rev/9bed2623831804ac086bbb80cb666e5c3b00416a/netwerk/dns/TRRService.cpp#527,534).
We should either lock `mTask` or figure out a better way of doing this that doesn't rely on `mTask` at all. Either way, I don't see any ways this could turn into a vulnerability.

---

## Comment 6 by kershaw@mozilla.com
*2022-09-06T12:03:57Z*

This bug seems to be fixed by bug 1755877.
I think we can close this one.

---

## Comment 7 by orangefactor@bots.tld
*2025-09-29T06:23:44Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux1804-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-09-22&endday=2025-09-28&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2025-10-13T06:34:59Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-10-06&endday=2025-10-12&tree=all

---

## Comment 9 by orangefactor@bots.tld
*2025-10-20T06:50:24Z*

2 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1
* mozilla-beta: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-10-13&endday=2025-10-19&tree=all

---

## Comment 10 by orangefactor@bots.tld
*2025-11-03T06:33:28Z*

2 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 2

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-10-27&endday=2025-11-02&tree=all

---

## Comment 11 by orangefactor@bots.tld
*2025-11-10T06:29:41Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-11-03&endday=2025-11-09&tree=all

---

## Comment 12 by orangefactor@bots.tld
*2025-11-17T06:33:07Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754608&startday=2025-11-10&endday=2025-11-16&tree=all

---
