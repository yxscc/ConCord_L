# Comments for MOZILLA-550425

## Comment 0 by cjones.bugs@gmail.com
*2010-03-05T09:26:48Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1267777084.1267780310.32219.gz
Linux x86-64 mozilla-central leak test build on 2010/03/05 00:18:04  
s: moz2-linux64-slave07
TEST-UNEXPECTED-FAIL | deadlock
make[2]: *** [check] Error 1
make[1]: *** [check] Error 2
make: *** [check] Error 2

This is different problem but apparently related to bug 549435, because the logs there also showed "(expected 0 == return code, got -1)" although the test failed for a different reason.  A return code of -1 seems to imply that the subprocess in that test is being terminated by an uncaught SIGHUP (which doesn't make sense to me).

---

## Comment 1 by cjones.bugs@gmail.com
*2010-03-05T22:29:15Z*

I tried running this in a loop 200 times to hit the -1 return code, but didn't.  I don't really know what's happening, but SIGHUP probably means the subprocess's pipe is probably being closed out from under it, so I've got a speculative fix.

---

## Comment 2 by cjones.bugs@gmail.com
*2010-03-05T22:35:39Z*

Created attachment 430733
Don't close the subprocess's stdout/stderr pipes until after it exits.

---

## Comment 3 by cjones.bugs@gmail.com
*2010-03-11T07:38:40Z*

http://hg.mozilla.org/mozilla-central/rev/b55d2ae8b6c9

Hopefully this fixes things.  Please reopen or file anew if it recurs.

---

## Comment 4 by benjamin@smedbergs.us
*2010-03-12T11:01:14Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268388820.1268389924.26446.gz
Linux x86-64 mozilla-central leak test build on 2010/03/12 02:13:40

---

## Comment 5 by cjones.bugs@gmail.com
*2010-03-12T11:18:59Z*

Oho!  What's actually failed these two times is this test's storage/ doppelganger, not the xpcom/ one.  Will try applying the speculative fix there tomorrow.

---

## Comment 6 by dholbert@mozilla.com
*2010-03-13T00:08:30Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268436821.1268438166.14266.gz
Linux x86-64 mozilla-central leak test build on 2010/03/12 15:33:41
s: moz2-linux64-slave04

---

## Comment 7 by cjones.bugs@gmail.com
*2010-03-13T01:13:03Z*

sdwilsh, might any SQLite code be generating SIGHUP, by chance?

---

## Comment 8 by sdwilsh@forerunnerdesigns.com
*2010-03-13T01:35:29Z*

(In reply to comment #7)
> sdwilsh, might any SQLite code be generating SIGHUP, by chance?
Not that I'm aware of, but drh should be able to answer definitively.

---

## Comment 9 by drh@sqlite.org
*2010-03-13T01:47:51Z*

SQLite doesn't generate signals of any kind (other than an occasional SIGSEGV :-)).  Signals are posix-specific and SQLite is cross-platform, so it has no use for signals.

Is there anyway to generate a SIGHUP using file I/O?  I can't think of anything.  The only way I know for an application to generate SIGHUP is to call "kill()" which SQLite never does.  Have I overlooked something?

---

## Comment 10 by cjones.bugs@gmail.com
*2010-03-13T02:12:17Z*

I don't think so.  It's likely an issue with the test harness.  I'll try applying the speculative fix there.

---

## Comment 11 by philringnalda@gmail.com
*2010-03-13T22:24:16Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268513610.1268516406.5657.gz
Linux x86-64 mozilla-central leak test build on 2010/03/13 12:53:30
s: moz2-linux64-slave04

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268513034.1268515573.3312.gz
Linux x86-64 mozilla-central leak test build on 2010/03/13 12:43:54
s: moz2-linux64-slave08

---

## Comment 12 by philringnalda@gmail.com
*2010-03-15T20:42:54Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268679238.1268684995.19754.gz
Linux x86-64 mozilla-central leak test build on 2010/03/15 11:53:58
s: moz2-linux64-slave06

---

## Comment 13 by philringnalda@gmail.com
*2010-03-15T22:46:32Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268691109.1268692504.10629.gz
Linux x86-64 mozilla-central leak test build on 2010/03/15 15:11:49
s: moz2-linux64-slave04

---

## Comment 14 by cjones.bugs@gmail.com
*2010-03-16T01:14:50Z*

I was able to repro this 2/20 on the storage/ version ... but just confirmed that the speculative fix isn't working :(.

---

## Comment 15 by cjones.bugs@gmail.com
*2010-03-16T02:51:34Z*

Created attachment 432724
Bump up the timeout for an expensive deadlock test and print more info on failures

So, what's going on is that the "contention" test is timing out.  Fix I made is to bump timeout from 10 to 60 seconds.  Also took the liberty of syncing the TestDeadlockDetector changes over to test_deadlock_detector.

---

## Comment 16 by sdwilsh@forerunnerdesigns.com
*2010-03-16T03:07:11Z*

Comment on attachment 432724
Bump up the timeout for an expensive deadlock test and print more info on failures

r=sdwilsh

---

## Comment 17 by dholbert@mozilla.com
*2010-03-18T16:44:45Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268924527.1268929078.1446.gz
Linux x86-64 mozilla-central leak test build on 2010/03/18 08:02:07
s: moz2-linux64-slave08

---

## Comment 18 by ted@mielczarek.org
*2010-03-20T15:50:00Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1269097744.1269098420.17908.gz
Linux x86-64 mozilla-central leak test build on 2010/03/20 08:09:04  
s: moz2-linux64-slave06

---

## Comment 19 by philringnalda@gmail.com
*2010-03-23T05:50:15Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1269320335.1269323108.25431.gz
Linux x86-64 mozilla-central leak test build on 2010/03/22 21:58:55
s: moz2-linux64-slave03

---

## Comment 20 by ehsan.akhgari@gmail.com
*2010-03-23T23:51:31Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1269381918.1269387304.28994.gz
Linux x86-64 mozilla-central leak test build on 2010/03/23 15:05:18

---

## Comment 21 by philringnalda@gmail.com
*2010-03-24T22:39:37Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1269462591.1269468718.10605.gz
Linux x86-64 mozilla-central leak test build on 2010/03/24 13:29:51
s: moz2-linux64-slave08

---

## Comment 22 by cjones.bugs@gmail.com
*2010-03-25T00:15:16Z*

http://hg.mozilla.org/mozilla-central/rev/724a5ba759fa

---

## Comment 23 by cjones.bugs@gmail.com
*2010-03-25T00:35:43Z*

Aww, this happened on the last run before the fix.

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1269473484.1269476595.11375.gz

---
