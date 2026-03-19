# Comments for MOZILLA-549435

## Comment 0 by jmuizelaar@mozilla.com
*2010-03-01T21:54:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267471584.1267479011.6430.gz#err0

Running Deadlock detector correctness tests...
WARNING: XPCOM objects created/destroyed from static ctor/dtor: 'gActivityTLS != BAD_TLS_INDEX && NS_PTR_TO_INT32(PR_GetThreadPrivate(gActivityTLS)) == 0', file /builds/slave/mozilla-central-linux64-debug/build/xpcom/base/nsTraceRefcntImpl.cpp, line 974
TEST-PASS | Sanity
TEST-PASS | Sanity2
TEST-PASS | Sanity3
TEST-PASS | Sanity4
TEST-PASS | TwoThreads
(expected 0 == return code, got -1)
(output)
----------------------------------


----------------------------------

(error output)
----------------------------------

WARNING: XPCOM objects created/destroyed from static ctor/dtor: 'gActivityTLS != BAD_TLS_INDEX && NS_PTR_TO_INT32(PR_GetThreadPrivate(gActivityTLS)) == 0', file /builds/slave/mozilla-central-linux64-debug/build/xpcom/base/nsTraceRefcntImpl.cpp, line 974

----------------------------------

NEXT ERROR TEST-UNEXPECTED-FAIL | deadlock
WARNING: XPCOM objects created/destroyed from static ctor/dtor: 'gActivityTLS != BAD_TLS_INDEX && NS_PTR_TO_INT32(PR_GetThreadPrivate(gActivityTLS)) == 0', file /builds/slave/mozilla-central-linux64-debug/build/xpcom/base/nsTraceRefcntImpl.cpp, line 1031
Finished running Deadlock detector correctness tests.
nsStringStats
 => mAllocCount:            440
 => mReallocCount:          236
 => mFreeCount:             440
 => mShareCount:            392
 => mAdoptCount:              2
 => mAdoptFreeCount:          2

---

## Comment 1 by philringnalda@gmail.com
*2010-03-01T21:58:21Z*

Yesterday's was the first I'd seen:

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267352196.1267354089.20866.gz
Linux x86-64 mozilla-central leak test build on 2010/02/28 02:16:36
s: moz2-linux64-slave06

---

## Comment 2 by cjones.bugs@gmail.com
*2010-03-01T22:00:02Z*

What's actually going on here is something is being created/destroyed from a static context, the error message goes to stderr, and this test fails because it doesn't expect any output on stderr.

---

## Comment 3 by cjones.bugs@gmail.com
*2010-03-02T02:36:28Z*

Created attachment 429643
Make the leak log available during ipc/-related startup and shutdown

---

## Comment 4 by philringnalda@gmail.com
*2010-03-02T21:40:01Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267563968.1267565641.13171.gz
Linux x86-64 mozilla-central leak test build on 2010/03/02 13:06:08
s: moz2-linux64-slave04

---

## Comment 5 by philringnalda@gmail.com
*2010-03-04T01:20:11Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267660613.1267664239.27731.gz
Linux x86-64 mozilla-central leak test build on 2010/03/03 15:56:53
s: moz2-linux64-slave07

---

## Comment 6 by cjones.bugs@gmail.com
*2010-03-04T06:04:07Z*

bsmedberg, can this review be bumped up in your queue?  It's a very small change.

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267678489.1267682413.16313.gz#err0
Linux x86-64 mozilla-central leak test build on 2010/03/03 20:54:49  
s: moz2-linux64-slave04

---

## Comment 7 by philringnalda@gmail.com
*2010-03-04T19:01:02Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267726053.1267728315.31419.gz
Linux x86-64 mozilla-central leak test build on 2010/03/04 10:07:33
s: moz2-linux64-slave07

---

## Comment 8 by cjones.bugs@gmail.com
*2010-03-04T19:53:03Z*

http://hg.mozilla.org/mozilla-central/rev/7e39e554e321

---
