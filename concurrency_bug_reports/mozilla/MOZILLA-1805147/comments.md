# Comments for MOZILLA-1805147

## Comment 0 by jstutte@mozilla.com
*2022-12-12T09:07:48Z*

From https://treeherder.mozilla.org/logviewer?job_id=398938924&repo=autoland&lineNumber=8890 it seems that we:

- [lock `mMutex` on the main thread before calling shutdown](https://searchfox.org/mozilla-central/rev/2d24d893669ad0fe8d76b0427b25369d35fcc19b/xpcom/base/AvailableMemoryWatcherLinux.cpp#254,256) which then wants to shutdown the MemoryPoller thread
- [try to lock the same `mMutex` inside `nsAvailableMemoryWatcher::MaybeHandleHighMemory`](https://searchfox.org/mozilla-central/rev/2d24d893669ad0fe8d76b0427b25369d35fcc19b/xpcom/base/AvailableMemoryWatcherLinux.cpp#215) on the MemoryPoller thread while processing the last events there, causing a deadlock

I wonder why the shutdown method needs to lock that mutex at all?

---

## Comment 1 by jstutte@mozilla.com
*2022-12-12T13:09:15Z*

Created attachment 9307799
Bug 1805147 - Do not hold a lock on mMutex while waiting for the thread to shut down. r?gsvelto

---

## Comment 2 by jstutte@mozilla.com
*2022-12-12T13:46:02Z*

From code reading it seems that Windows and MacOS are not affected by this.

---

## Comment 3 by pulsebot@bmo.tld
*2022-12-12T19:24:44Z*

Pushed by jstutte@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/912e096ae1de
Do not hold a lock on mMutex while waiting for the thread to shut down. r=gsvelto

---

## Comment 4 by smolnar@mozilla.com
*2022-12-13T04:14:43Z*

https://hg.mozilla.org/mozilla-central/rev/912e096ae1de

---
