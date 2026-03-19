# Comments for MOZILLA-1754554

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-02-09T20:15:03Z*

**Filed by:** alissy [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=367288514&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/YC4o1p7-TGeNp73N0RGfyg/runs/0/artifacts/public/logs/live_backing.log

---
```

```

---

## Comment 1 by lissyx+mozillians@lissyx.dyndns.org
*2022-02-09T20:16:13Z*

```

---

## Comment 2 by continuation@gmail.com
*2022-02-09T20:28:58Z*

This looks like a race on the memory reporting in ThreadsReporter::CollectReports().

---

## Comment 3 by lissyx+mozillians@lissyx.dyndns.org
*2022-02-09T21:04:41Z*

Created attachment 9263154
log

---

## Comment 4 by orangefactor@bots.tld
*2022-02-14T06:37:36Z*

1 failures in 3711 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754554&startday=2022-02-07&endday=2022-02-13&tree=all

---

## Comment 5 by orangefactor@bots.tld
*2023-01-23T06:10:10Z*

1 failures in 3717 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754554&startday=2023-01-16&endday=2023-01-22&tree=all

---

## Comment 6 by orangefactor@bots.tld
*2023-02-27T06:40:44Z*

1 failures in 3643 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1754554&startday=2023-02-20&endday=2023-02-26&tree=all

---

## Comment 7 by ryanvm@gmail.com
*2023-04-23T23:21:59Z*

Any chance this is related to bug 1808343?

---

## Comment 8 by continuation@gmail.com
*2023-04-24T12:46:26Z*

No. It looks like this race is related to ThreadEventQueue.

If the line numbers haven't changed since the last failure, the memory reporter is on this line:
`n += mBaseQueue->SizeOfIncludingThis(aMallocSizeOf);`

Bug 1749610 added a lock for mNestedQueues but not mBaseQueue in this function, for whatever reason.

---

## Comment 9 by continuation@gmail.com
*2023-04-24T12:47:03Z*

Created attachment 9329962
TSan report from February 2023

---

## Comment 10 by continuation@gmail.com
*2023-04-24T12:48:52Z*

Randell, this might be of interest to you if you are looking for more lock annotations to do, though it looks rather rare.

---

## Comment 11 by rjesup@jesup.org
*2023-05-15T15:22:55Z*

> If the line numbers haven't changed since the last failure, the memory reporter is on this line:
> `n += mBaseQueue->SizeOfIncludingThis(aMallocSizeOf);`
> 
> Bug 1749610 added a lock for mNestedQueues but not mBaseQueue in this function, for whatever reason.

It make mBaseQueue a const, so how can there be a data race on it?   It's never set outside of the constructor

---

## Comment 12 by rjesup@jesup.org
*2023-05-15T15:28:43Z*

It looks more like a race on mHead in Queue.h:233
So the data pointed to by mBaseQueue is getting raced on, not mBaseQueue itself.   We can move it inside the lock I think

---

## Comment 13 by rjesup@jesup.org
*2023-05-15T15:41:22Z*

Created attachment 9333690
Bug 1754554: Resolve TSAN issue with mBaseQueue in memory reporting r=mccr8

---

## Comment 14 by pulsebot@bmo.tld
*2023-05-15T17:12:52Z*

Pushed by rjesup@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ddee226cc4d2
Resolve TSAN issue with mBaseQueue in memory reporting r=mccr8

---

## Comment 15 by ctuns@mozilla.com
*2023-05-16T04:26:25Z*

https://hg.mozilla.org/mozilla-central/rev/ddee226cc4d2

---
