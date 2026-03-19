# Comments for MOZILLA-845513

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T20:58:53Z*

Created attachment 718615
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-02-26T22:22:09Z*

Michael: probable upstream issue with usrsctp

---

## Comment 2 by tuexen@fh-muenster.de
*2013-02-27T14:34:22Z*

Randell: OK. I see what happens. Let me think about if it is OK or how it has to be resolved. This is not userland specific, but general.

Best regards
Michael

---

## Comment 3 by tuexen@fh-muenster.de
*2013-02-27T20:02:37Z*

OK, the problem has been fixed upstream. The patch for the main sources is in
http://code.google.com/p/sctp-refimpl/source/detail?r=8427
and the patch for the userland stack is part of
http://code.google.com/p/sctp-refimpl/source/detail?r=8429
(the changes of /trunk/KERN/usrsctp/usrsctplib/netinet/sctputil.c are relevant).

Thank you very much for reporting!

Best regards
Michael

---

## Comment 4 by rjesup@jesup.org
*2013-04-01T18:57:28Z*

Fixed by checkin for bug 855620

---
