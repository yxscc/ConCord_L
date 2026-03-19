# Comments for MOZILLA-1622449

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-03-13T22:25:39Z*

**Filed by:** rmaries [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=293111621&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/eivkDbujSDu44G_So9XLtQ/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-03-13T22:10:59.280Z] 22:10:59     INFO - TEST-START | gfx/layers/apz/test/mochitest/test_group_hittest.html
[task 2020-03-13T22:11:20.471Z] 22:11:20     INFO - GECKO(2956) |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:303:18 (firefox+0xc86c7)
[task 2020-03-13T22:11:20.472Z] 22:11:20     INFO - GECKO(2956) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/gfx/skia/skia/include/core/SkTypes.h:87:80 in SkToBool<bool>
[task 2020-03-13T22:11:20.473Z] 22:11:20     INFO - GECKO(2956) | ==================
[task 2020-03-13T22:11:20.473Z] 22:11:20     INFO - GECKO(2956) | ###!!! [Parent][MessageChannel] Error: (msgtype=0x37012E,name=PContent::Msg_DetachBrowsingContext) Channel error: cannot send/recv
[task 2020-03-13T22:11:20.953Z] 22:11:20    ERROR - GECKO(2956) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2020-03-13T22:11:32.258Z] 22:11:32     INFO - GECKO(2956) | 1584137492253	Marionette	TRACE	Received observer notification xpcom-will-shutdown
[task 2020-03-13T22:11:32.259Z] 22:11:32     INFO - GECKO(2956) | 1584137492254	Marionette	INFO	Stopped listening on port 2828
[task 2020-03-13T22:11:32.259Z] 22:11:32     INFO - GECKO(2956) | 1584137492255	Marionette	DEBUG	Marionette stopped listening

---

## Comment 1 by botond@mozilla.com
*2020-03-13T22:29:16Z*

(I'm moving these to Graphics because even though it's an APZ test that's triggering the race, the race is in Skia code, e.g. `DrawTargetSkia::Fill()` and `PathSkia::ContainsPoint()`.)

---

## Comment 2 by csabou@mozilla.com
*2020-03-15T15:08:54Z*

Kats, could you please look over this one too? https://treeherder.mozilla.org/#/jobs?repo=autoland&tochange=026b396d278821202955c5a422723c09df428e54&searchStr=d0fa0fec45447d5677895e4ebf8536dc522e875d&group_state=expanded&fromchange=9a15759c605aebdda20d5c5a1fa514d5e7a4580e&selectedJob=293226902
It also shows up frequently on beta-sims. Thanks.

---

## Comment 3 by orangefactor@bots.tld
*2020-03-16T06:43:38Z*

7 failures in 5336 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4
* try: 3

Platform breakdown:
* linux64-tsan: 6
* windows7-32: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1622449&startday=2020-03-09&endday=2020-03-15&tree=all

---

## Comment 4 by kats@bugmash.staktrace.com
*2020-03-16T08:41:59Z*

I'll take a look

---

## Comment 5 by kats@bugmash.staktrace.com
*2020-03-16T08:59:45Z*

Investigation will happen over in bug 1622445 since they seem to be very similar.

---

## Comment 6 by kats@bugmash.staktrace.com
*2020-03-17T09:50:55Z*

Fixed via bug 1622445.

---

## Comment 7 by orangefactor@bots.tld
*2020-03-23T06:11:14Z*

1 failures in 4955 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform breakdown:
* linux64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1622449&startday=2020-03-16&endday=2020-03-22&tree=all

---
