# Comments for MOZILLA-1683475

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-12-19T11:09:41Z*

**Filed by:** ncsoregi [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=324996253&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/R1Xih2-sT3Sq7T7Uz5s3TQ/runs/0/artifacts/public/logs/live_backing.log

---
```
[task 2020-12-19T10:13:15.903Z] 10:13:15     INFO - GECKO(3607) | error: address range table at offset 0x5c30 has an invalid tuple (length = 0) at offset 0x5c50
[task 2020-12-19T10:13:16.227Z] 10:13:16     INFO - GECKO(3607) | ==================
[task 2020-12-19T10:13:16.228Z] 10:13:16     INFO - GECKO(3607) | WARNING: ThreadSanitizer: data race (pid=3607)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |   Read of size 1 at 0x7b40002b9cbb by thread T16 (mutexes: write M511857245810357808):
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #0 mozilla::net::CacheEntry::GetIsForcedValid(bool*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1103:7 (libxul.so+0x1036b20)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #1 mozilla::net::CacheEntryHandle::GetIsForcedValid(bool*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.h:474:20 (libxul.so+0x1087d88)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #2 mozilla::net::nsHttpChannel::OnCacheEntryCheck(nsICacheEntry*, nsIApplicationCache*, unsigned int*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp:4168:10 (libxul.so+0x1222633)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #3 non-virtual thunk to mozilla::net::nsHttpChannel::OnCacheEntryCheck(nsICacheEntry*, nsIApplicationCache*, unsigned int*) /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpChannel.cpp (libxul.so+0x1224915)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #4 mozilla::net::CacheEntry::InvokeCallback(mozilla::net::CacheEntry::Callback&) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:740:46 (libxul.so+0x1035040)
[task 2020-12-19T10:13:16.229Z] 10:13:16     INFO - GECKO(3607) |     #5 mozilla::net::CacheEntry::InvokeCallbacks(bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:667:30 (libxul.so+0x10347f3)
[task 2020-12-19T10:13:16.230Z] 10:13:16     INFO - GECKO(3607) |     #6 mozilla::net::CacheEntry::InvokeCallbacks() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:609:7 (libxul.so+0x103184a)
[task 2020-12-19T10:13:16.230Z] 10:13:16     INFO - GECKO(3607) |     #7 mozilla::net::CacheEntry::BackgroundOp(unsigned int, bool) /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1850:5 (libxul.so+0x103218b)
[task 2020-12-19T10:13:16.231Z] 10:13:16     INFO - GECKO(3607) |     #8 mozilla::net::CacheEntry::Run() /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1575:3 (libxul.so+0x103b6a4)
[task 2020-12-19T10:13:16.233Z] 10:13:16     INFO - GECKO(3607) |     #9 mozilla::net::CacheIOThread::LoopOneLevel(unsigned int) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:537:22 (libxul.so+0x1074f13)
[task 2020-12-19T10:13:16.235Z] 10:13:16     INFO - GECKO(3607) |     #10 mozilla::net::CacheIOThread::ThreadFunc() /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:475:9 (libxul.so+0x10746f5)
[task 2020-12-19T10:13:16.236Z] 10:13:16     INFO - GECKO(3607) |     #11 mozilla::net::CacheIOThread::ThreadFunc(void*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:416:11 (libxul.so+0x1074098)
[task 2020-12-19T10:13:16.238Z] 10:13:16     INFO - GECKO(3607) |     #12 _pt_root /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:201:5 (libnspr4.so+0x4500b)
[task 2020-12-19T10:13:16.239Z] 10:13:16     INFO - GECKO(3607) |   Previous write of size 1 at 0x7b40002b9cbb by main thread (mutexes: write M956868960650501176):
[..]
[task 2020-12-19T10:13:16.280Z] 10:13:16     INFO - GECKO(3607) |   Mutex M511857245810357808 is already destroyed.
[task 2020-12-19T10:13:16.281Z] 10:13:16     INFO - GECKO(3607) |   Mutex M956868960650501176 is already destroyed.
[task 2020-12-19T10:13:16.282Z] 10:13:16     INFO - GECKO(3607) |   Thread T16 'Cache2 I/O' (tid=3646, running) created by main thread at:
[task 2020-12-19T10:13:16.283Z] 10:13:16     INFO - GECKO(3607) |     #0 pthread_create /builds/worker/fetches/llvm-project/llvm/projects/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:966:3 (firefox+0x5668b)
[task 2020-12-19T10:13:16.284Z] 10:13:16     INFO - GECKO(3607) |     #1 _PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:458:14 (libnspr4.so+0x3c203)
[task 2020-12-19T10:13:16.284Z] 10:13:16     INFO - GECKO(3607) |     #2 PR_CreateThread /builds/worker/checkouts/gecko/nsprpub/pr/src/pthreads/ptthread.c:533:12 (libnspr4.so+0x30b52)
[task 2020-12-19T10:13:16.285Z] 10:13:16     INFO - GECKO(3607) |     #3 Init /builds/worker/checkouts/gecko/netwerk/cache2/CacheIOThread.cpp:252:7 (libxul.so+0x10586a7)
[task 2020-12-19T10:13:16.285Z] 10:13:16     INFO - GECKO(3607) |     #4 mozilla::net::CacheFileIOManager::InitInternal() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1150:19 (libxul.so+0x10586a7)
[task 2020-12-19T10:13:16.285Z] 10:13:16     INFO - GECKO(3607) |     #5 mozilla::net::CacheFileIOManager::Init() /builds/worker/checkouts/gecko/netwerk/cache2/CacheFileIOManager.cpp:1138:24 (libxul.so+0x10581cf)
[task 2020-12-19T10:13:16.286Z] 10:13:16     INFO - GECKO(3607) |     #6 mozilla::net::CacheObserver::Observe(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/netwerk/cache2/CacheObserver.cpp:204:5 (libxul.so+0x108749d)
[task 2020-12-19T10:13:16.286Z] 10:13:16     INFO - GECKO(3607) |     #7 nsObserverList::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverList.cpp:70:19 (libxul.so+0xaee853)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #8 nsObserverService::NotifyObservers(nsISupports*, char const*, char16_t const*) /builds/worker/checkouts/gecko/xpcom/ds/nsObserverService.cpp:287:19 (libxul.so+0xaf158a)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #9 nsXREDirProvider::DoStartup() /builds/worker/checkouts/gecko/toolkit/xre/nsXREDirProvider.cpp:946:13 (libxul.so+0x670a190)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #10 XREMain::XRE_mainRun() /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:4913:16 (libxul.so+0x66f9f31)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #11 XREMain::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5330:8 (libxul.so+0x66fb128)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #12 XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/nsAppRunner.cpp:5389:21 (libxul.so+0x66fb4b4)
[task 2020-12-19T10:13:16.287Z] 10:13:16     INFO - GECKO(3607) |     #13 mozilla::BootstrapImpl::XRE_main(int, char**, mozilla::BootstrapConfig const&) /builds/worker/checkouts/gecko/toolkit/xre/Bootstrap.cpp:45:12 (libxul.so+0x6705872)
[task 2020-12-19T10:13:16.288Z] 10:13:16     INFO - GECKO(3607) |     #14 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:219:22 (firefox+0xc7c60)
[task 2020-12-19T10:13:16.288Z] 10:13:16     INFO - GECKO(3607) |     #15 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:337:16 (firefox+0xc7c60)
[task 2020-12-19T10:13:16.288Z] 10:13:16     INFO - GECKO(3607) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1103:7 in mozilla::net::CacheEntry::GetIsForcedValid(bool*)
[task 2020-12-19T10:13:16.288Z] 10:13:16     INFO - GECKO(3607) | ==================```

---

## Comment 1 by ncsoregi@mozilla.com
*2020-12-19T11:09:55Z*

Occurred during: [task 2020-12-19T10:13:11.587Z] 10:13:11     INFO - TEST-START | dom/serviceworkers/test/test_fetch_event_with_thirdpartypref.html

---

## Comment 2 by orangefactor@bots.tld
*2020-12-21T06:32:51Z*

1 failures in 3421 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683475&startday=2020-12-14&endday=2020-12-20&tree=all

---

## Comment 3 by orangefactor@bots.tld
*2021-01-04T06:06:28Z*

1 failures in 525 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683475&startday=2020-12-28&endday=2021-01-03&tree=all

---

## Comment 4 by twsmith@mozilla.com
*2021-01-09T04:14:46Z*

I saw this happen while waiting for the default landing page to load on mozilla-central 20210108-e7ad4ad7c65b.

---

## Comment 5 by a.beingessner@gmail.com
*2021-01-25T22:31:48Z*

Fixed in Bug 1682948

---
