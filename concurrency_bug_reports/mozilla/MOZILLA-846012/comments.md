# Comments for MOZILLA-846012

## Comment 0 by cdiehl@mozilla.com
*2013-02-27T22:07:20Z*

Created attachment 719178
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by tuexen@fh-muenster.de
*2013-02-28T19:02:32Z*

Fixed upstream as
http://code.google.com/p/sctp-refimpl/source/detail?r=8432

Thanks for the report.

Best regards
Michael

---

## Comment 2 by rjesup@jesup.org
*2013-04-01T19:11:45Z*

Fixed by checkin for bug 855620

---
