# Comments for MOZILLA-844768

## Comment 0 by cdiehl@mozilla.com
*2013-02-25T11:30:13Z*

Created attachment 717808
trace

During Firefox start-up with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by choller@mozilla.com
*2013-02-25T13:01:33Z*

Ccing bhackett and billm for some help here :)

---

## Comment 2 by jcoppeard@mozilla.com
*2013-03-04T12:05:33Z*

JSRuntime::gcNumArenasFreeCommitted can be updated by the background thread and read by the foreground thread.  It's used to check whether to trigger a shrinking GC or not in MaybeGC.  This is not deterministic anyway so I don't think it's a problem.

---

## Comment 3 by choller@mozilla.com
*2013-03-04T12:53:06Z*

Same as for bug 844755 (comment 6), will put these on ignore when bug 847350 is through.

---

## Comment 4 by jcoppeard@mozilla.com
*2013-10-28T11:03:57Z*

Created attachment 823257
Bug844768-gcNumArenasFreeCommitted

---

## Comment 5 by jcoppeard@mozilla.com
*2013-11-05T10:57:52Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/94032114aaf5

---

## Comment 6 by ryanvm@gmail.com
*2013-11-05T20:34:18Z*

https://hg.mozilla.org/mozilla-central/rev/94032114aaf5

---

## Comment 7 by u279076@disabled.tld
*2014-01-28T21:46:30Z*

De-prioritizing QA verification of this bug. Please remove the [qa-] whiteboard tag and add the verifyme keyword if you think this needs our attention before Firefox 28 is released.

---
