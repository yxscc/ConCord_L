# Comments for MOZILLA-845367

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T16:32:27Z*

Created attachment 718455
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-03-12T19:49:14Z*

The code in question has been revamped (the variable it raced on I think is gone now) since this bug was filed; please retest

---

## Comment 2 by cdiehl@mozilla.com
*2013-03-13T13:11:24Z*

True, the race does not show up anymore with m-c changeset: 124501:6c309875420c

---
