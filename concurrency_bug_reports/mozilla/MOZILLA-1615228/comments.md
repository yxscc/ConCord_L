# Comments for MOZILLA-1615228

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-02-13T10:11:21Z*

**Filed by:** choller [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=288669467&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/EUAdt4BISguB1Oh5QymlSw/runs/0/artifacts/public/logs/live_backing.log

---

This looks like a problem in the `ipc/chromium` code itself, but it looks benign: Both the `Thread::Stop()` method and the `ThreadMain` code try to set `message_loop_` to `NULL`. I guess this happens intermittently because it requires a thread to be stopped while it is finishing already.

---

## Comment 1 by choller@mozilla.com
*2020-02-13T10:30:43Z*

Created attachment 9126368
Bug 1615228 - Suppress race with base::Thread::Stop(). r?froydnj

---

## Comment 2 by pulsebot@bmo.tld
*2020-02-13T14:51:37Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1ba10e349c0a
Suppress race with base::Thread::Stop(). r=froydnj

---

## Comment 3 by cbrindusan@mozilla.com
*2020-02-13T18:25:47Z*

https://hg.mozilla.org/mozilla-central/rev/1ba10e349c0a

---

## Comment 4 by orangefactor@bots.tld
*2020-02-17T06:28:35Z*

1 failures in 4690 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1615228&startday=2020-02-10&endday=2020-02-16&tree=all

---
