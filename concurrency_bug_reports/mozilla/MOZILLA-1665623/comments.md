# Comments for MOZILLA-1665623

## Comment 0 by kershaw@mozilla.com
*2020-09-17T12:11:27Z*

I've accidentally hit the code [here](https://searchfox.org/mozilla-central/rev/f4b4008f5ee00f5afa3095f48c54f16828e4b22b/netwerk/protocol/http/nsHttpTransaction.cpp#1483-1493) and found the error message below.
```
 0:05.88 pid:8592 ###!!! ERROR: Potential deadlock detected:
 0:05.88 pid:8592 === Cyclical dependency starts at
 0:05.88 pid:8592 --- RecursiveMutex : nsHttpRequestHead.mRecursiveMutex calling context
 0:05.88 pid:8592   [stack trace unavailable]
 0:05.88 pid:8592 --- Next dependency:
 0:05.88 pid:8592 --- Mutex : nsHttp.sLock (currently acquired)
 0:05.88 pid:8592  calling context
 0:05.88 pid:8592   [stack trace unavailable]
 0:05.88 pid:8592 === Cycle completed at
 0:05.88 pid:8592 --- RecursiveMutex : nsHttpRequestHead.mRecursiveMutex calling context
 0:05.88 pid:8592   [stack trace unavailable]
 0:05.88 pid:8592 Deadlock may happen for some other execution
 0:05.88 pid:8592 [8592, Socket Thread] WARNING: Potential deadlock detected:
 0:05.88 pid:8592 Cyclical dependency starts at
 0:05.88 pid:8592 RecursiveMutex : nsHttpRequestHead.mRecursiveMutex
 0:05.88 pid:8592 Next dependency:
 0:05.88 pid:8592 Mutex : nsHttp.sLock (currently acquired)
 0:05.88 pid:8592 Cycle completed at
 0:05.88 pid:8592 RecursiveMutex : nsHttpRequestHead.mRecursiveMutex
 0:05.88 pid:8592 Deadlock may happen for some other execution
```
Apparently, this is caused by calling `mRequestHead->SetHeader` when `nsHttp::GetLock()` is locked.

---

## Comment 1 by kershaw@mozilla.com
*2020-09-18T08:44:13Z*

Created attachment 9176508
Bug 1665623 - Remove the unnessary lock

---

## Comment 2 by pulsebot@bmo.tld
*2020-09-22T13:00:36Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/033c559df918
Remove the unnessary lock r=necko-reviewers,valentin

---

## Comment 3 by abutkovits@mozilla.com
*2020-09-23T10:05:39Z*

https://hg.mozilla.org/mozilla-central/rev/033c559df918

---
