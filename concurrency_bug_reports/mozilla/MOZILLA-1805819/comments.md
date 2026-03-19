# Comments for MOZILLA-1805819

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2022-12-15T03:34:13Z*

**Filed by:** rvandermeulen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=399698714&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/cuBq0UKPTeeZFBm0iHyljQ/runs/0/artifacts/public/logs/live_backing.log

---
```
I've been looking at enabling GTests on TSAN and this failure is showing up semi-frequently.
```

---

## Comment 1 by ryanvm@gmail.com
*2022-12-15T03:34:51Z*

Andre, any thoughts on what might be going on here?

---

## Comment 2 by andrebargull@googlemail.com
*2022-12-15T09:12:58Z*

ICU calls `tzset` on the main-thread [here](https://searchfox.org/mozilla-central/rev/17aeb39742eba71e0936ae44a51a54197100166d/intl/icu/source/i18n/timezone.cpp#468), while on another thread glean [calls](https://searchfox.org/mozilla-central/rev/17aeb39742eba71e0936ae44a51a54197100166d/third_party/rust/chrono/src/sys/unix.rs#84) `localtime_r` through the chrono rust crate.

[tzset](https://www.man7.org/linux/man-pages/man3/tzset.3.html#ATTRIBUTES) and [localtime_r](https://www.man7.org/linux/man-pages/man3/localtime_r.3.html#ATTRIBUTES) are both specified as "MT-Safe", so this should be handled through a TSan suppression. Chromium also handles this through a TSan suppression: bug 1695887, comment #2

---

## Comment 3 by ryanvm@gmail.com
*2022-12-15T14:16:30Z*

Thanks!

---

## Comment 4 by ryanvm@gmail.com
*2022-12-15T15:56:47Z*

Created attachment 9308526
Bug 1805819 - Add TSAN suppression for tzset_internal.

---

## Comment 5 by pulsebot@bmo.tld
*2022-12-15T17:46:27Z*

Pushed by rvandermeulen@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b791e55c8a4d
Add TSAN suppression for tzset_internal. r=decoder

---

## Comment 6 by nfay@mozilla.com
*2022-12-16T09:44:16Z*

https://hg.mozilla.org/mozilla-central/rev/b791e55c8a4d

---

## Comment 7 by orangefactor@bots.tld
*2022-12-19T06:37:19Z*

4 failures in 3558 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 4

Platform and build breakdown:
* linux1804-64-tsan-qr: 4
  * opt: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1805819&startday=2022-12-12&endday=2022-12-18&tree=all

---
