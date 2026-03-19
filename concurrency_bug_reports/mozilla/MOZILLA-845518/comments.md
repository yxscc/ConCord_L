# Comments for MOZILLA-845518

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T21:12:08Z*

Created attachment 718623
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-02-26T22:22:25Z*

Michael: probable upstream issue with usrsctp

---

## Comment 2 by tuexen@fh-muenster.de
*2013-02-27T21:47:57Z*

Randell: Fixed upstream in
http://code.google.com/p/sctp-refimpl/source/detail?r=8431
(the changes in /trunk/KERN/usrsctp/usrsctplib/netinet/sctp_callout.c and
/trunk/KERN/usrsctp/usrsctplib/user_sctp_timer_iterate.c)

Thanks for the report.

Best regards
Michael

---

## Comment 3 by rjesup@jesup.org
*2013-04-01T18:58:04Z*

Fixed by checkin for bug 855620

---
