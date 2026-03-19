# Comments for MOZILLA-619350

## Comment 0 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2010-12-15T16:57:49Z*

And explicitly distinguish test_deadlock_detector.cpp and TestDeadlockDetector.cpp which both identify themselves as 'Deadlock detector correctness' :-/

---

## Comment 1 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2011-01-16T04:02:05Z*

Created attachment 504200
(Av1) Remove unwanted ";" at end of macros, Make test names and (failed) result logs more explicit, Add a log when skipping TestDeadlockDetectorScalability tests
[Checked in: Comment 2 & 4]

NB: If you know a simple syntax to add "__FILE__" to PASS() too, I would use it. Otherwise, it will just stay as is ftb.

***

This succeeded on
sgautherie.bz@free.fr – Sat Jan 15 17:40:57 2011 PST
http://tinderbox.mozilla.org/showlog.cgi?log=MozillaTry/1295142171.1295144858.794.gz
Linux tryserver leak test build on 2011/01/15 17:42:51

---

## Comment 2 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2011-02-03T10:35:40Z*

Comment on attachment 504200
(Av1) Remove unwanted ";" at end of macros, Make test names and (failed) result logs more explicit, Add a log when skipping TestDeadlockDetectorScalability tests
[Checked in: Comment 2 & 4]

http://hg.mozilla.org/mozilla-central/rev/094a7967e171

---

## Comment 3 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2011-02-03T13:06:18Z*

http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1296727417.1296730634.16492.gz&fulltext=1
Linux mozilla-central leak test build on 2011/02/03 02:03:37

V.Fixed

---

## Comment 4 by bugzillamozillaorg_serge_20140323@gautherie.fr
*2011-02-03T15:32:30Z*

Comment on attachment 504200
(Av1) Remove unwanted ";" at end of macros, Make test names and (failed) result logs more explicit, Add a log when skipping TestDeadlockDetectorScalability tests
[Checked in: Comment 2 & 4]

http://hg.mozilla.org/releases/mozilla-1.9.2/rev/54b82b081cc3

---

## Comment 5 by dveditz@mozilla.com
*2011-03-04T18:14:53Z*

The "3.6.15" we're releasing today does not fix this bug, the release containing this bug fix has been renamed to "3.6.16" and the bugzilla flags will be updated to reflect that soon. Today's release is a re-release of 3.6.14 plus a fix for a bug that prevented many Java applets from starting up.

---
