# Comments for MOZILLA-845510

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T20:52:31Z*

Created attachment 718611
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-03-12T20:40:52Z*

Issue 1504 upstream.  Very similar to issue 1503 (Bug 845504)

Failure will lead to a slightly randomized set of parameters for the AEC at startup.

Blocking- since I think the worst case here (which is unlikely in practice) would be a mis-initialization or failure of the AEC

---

## Comment 2 by mreavy-bug-cleanup@mozilla.bugs
*2017-09-14T00:12:23Z*

Mass change P4->P5 to align with new Mozilla triage process.

---

## Comment 3 by dminor@mozilla.com
*2020-02-25T17:28:50Z*

Marked fixed in https://bugs.chromium.org/p/webrtc/issues/detail?id=1504#c9 and we've done an upstream merge since then.

---
