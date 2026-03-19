# Comments for MOZILLA-1622445

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-03-13T22:08:46Z*

**Filed by:** rmaries [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=293106172&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/ICMdrm6qRLyj-GwYtyGf7w/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-03-13T21:19:01.827Z] 21:19:01     INFO - TEST-START | gfx/layers/apz/test/mochitest/test_group_hittest.html
[task 2020-03-13T21:19:22.471Z] 21:19:22     INFO - GECKO(2625) |     #35 content_process_main /builds/worker/checkouts/gecko/browser/app/../../ipc/contentproc/plugin-container.cpp:56:28 (firefox+0xc86c7)
[task 2020-03-13T21:19:22.471Z] 21:19:22     INFO - GECKO(2625) |     #36 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:303:18 (firefox+0xc86c7)
[task 2020-03-13T21:19:22.472Z] 21:19:22     INFO - GECKO(2625) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/gfx/skia/skia/include/private/SkPathRef.h:152:13 in isFinite
[task 2020-03-13T21:19:22.472Z] 21:19:22     INFO - GECKO(2625) | ==================
[task 2020-03-13T21:19:22.472Z] 21:19:22     INFO - GECKO(2625) | ###!!! [Parent][MessageChannel] Error: (msgtype=0x37012E,name=PContent::Msg_DetachBrowsingContext) Channel error: cannot send/recv
[task 2020-03-13T21:19:22.904Z] 21:19:22    ERROR - GECKO(2625) | A content process crashed and MOZ_CRASHREPORTER_SHUTDOWN is set, shutting down
[task 2020-03-13T21:19:34.409Z] 21:19:34     INFO - GECKO(2625) | 1584134374404	Marionette	TRACE	Received observer notification xpcom-will-shutdown
[task 2020-03-13T21:19:34.410Z] 21:19:34     INFO - GECKO(2625) | 1584134374405	Marionette	INFO	Stopped listening on port 2828
[task 2020-03-13T21:19:34.410Z] 21:19:34     INFO - GECKO(2625) | 1584134374406	Marionette	DEBUG	Marionette stopped listening

---

## Comment 1 by nerli@mozilla.com
*2020-03-14T13:31:01Z*

Backfill reveals that this could be caused by Bug 1617427 :
https://treeherder.mozilla.org/#/jobs?repo=autoland&tochange=026b396d278821202955c5a422723c09df428e54&fromchange=b25fbbe625204d81f4fe65c820522bef6192820a&searchStr=d0fa0fec45447d5677895e4ebf8536dc522e875d&selectedJob=293164713

Kartikaya, could you please take a look at this since this is an almost permafail?

---

## Comment 2 by orangefactor@bots.tld
*2020-03-15T06:00:27Z*

17 failures in 199 pushes (0.085 failures/push) were associated with this bug yesterday.

Repository breakdown:
* autoland: 13
* try: 3
* mozilla-central: 1

Platform breakdown:
* linux64-tsan: 17

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1622445&startday=2020-03-14&endday=2020-03-14&tree=all

---

## Comment 3 by orangefactor@bots.tld
*2020-03-16T06:43:33Z*

32 failures in 5336 pushes (0.006 failures/push) were associated with this bug in the last 7 days.

** This failure happened more than 30 times this week! Resolving this bug is a high priority. **

** Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled. ** 

Repository breakdown:
* autoland: 24
* try: 6
* mozilla-central: 2

Platform breakdown:
* linux64-tsan: 32

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1622445&startday=2020-03-09&endday=2020-03-15&tree=all

---

## Comment 4 by kats@bugmash.staktrace.com
*2020-03-16T08:40:28Z*

I'll investigate, thanks.

---

## Comment 5 by kats@bugmash.staktrace.com
*2020-03-16T09:10:15Z*

Created attachment 9133500
Stacks from the log

For posterity here's the stacks. They seem pretty clear:

- OMTP is enabled
- A `SkPathRef` is created during `ClientLayerManager::EndTransaction` as part of `SVGGeometryFrame::Render` (inside `GetOrBuildPath`, [here](https://searchfox.org/mozilla-central/rev/3f8c67d7fd836d559491e3fe497bc739f707c1a6/dom/svg/SVGGeometryElement.cpp#105))
- This `SkPathRef` seems to be cached on the element, and a hit-testing operation ends up calling `ContainsPoint` on it [here](https://searchfox.org/mozilla-central/rev/3f8c67d7fd836d559491e3fe497bc739f707c1a6/layout/svg/SVGGeometryFrame.cpp#324). Unfortunately, this internally triggers a lazy call to `computeBounds` [here](https://searchfox.org/mozilla-central/rev/3f8c67d7fd836d559491e3fe497bc739f707c1a6/gfx/skia/skia/include/private/SkPathRef.h#153) which is a mutating operation. So there's a write from the main thread.
- This `SkPathRef` is also passed to the paint thread in a captured drawtarget and read from in the process of rasterization.

I don't remember all the OMTP details here but I'm guessing this is a legitimate bug in the code. The `SkPathRef` is held on to via a RefPtr so in that respect it's threadsafe. But the fact that the main thread holds on to it and mutates it after handing off a copy to the paint thread seems bad.

---

## Comment 6 by kats@bugmash.staktrace.com
*2020-03-16T10:06:41Z*

Also to be clear, I think this is a pre-existing bug that somehow got exposed by the new test I added. It's not clear to me why the new test triggered the bug, because the failure occurs a few tests later. It might be that tsan takes its time to symbolicate the stacks, and so the log is not properly representing exactly when the fault is detected. Or it might be that the SVGGeometryElement is being cached across multiple tests somehow. The hit-test operation that is "writing" to the `SkPathRef` seems like it could be coming from the new test that I added, and I guess it might be getting painted via OMTP during some later test, but it seems odd that it wouldn't get painted (and trigger the tsan failure) sooner.

---

## Comment 7 by kats@bugmash.staktrace.com
*2020-03-16T11:55:15Z*

https://treeherder.mozilla.org/#/jobs?repo=try&group_state=expanded&selectedJob=293296971&revision=3d87921dddbf32432677bcecde846dc0322ab826 disables the caching if the drawtarget is a capture DT. This will disable it during the OMTP recording which should solve the problem. Try push seems green so far.

---

## Comment 8 by kats@bugmash.staktrace.com
*2020-03-16T12:35:55Z*

Created attachment 9133541
Bug 1622445 - Don't cache the SVGGeometryElement's Path with OMTP rendering. r?longsonr

---

## Comment 9 by pulsebot@bmo.tld
*2020-03-16T15:23:45Z*

Pushed by kgupta@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/09c8d799a2b4
Don't cache the SVGGeometryElement's Path with OMTP rendering. r=longsonr

---

## Comment 10 by aiakab@mozilla.com
*2020-03-17T05:19:17Z*

https://hg.mozilla.org/mozilla-central/rev/09c8d799a2b4

---

## Comment 11 by orangefactor@bots.tld
*2020-03-23T06:05:19Z*

2 failures in 4955 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* try: 1
* autoland: 1

Platform breakdown:
* linux64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1622445&startday=2020-03-16&endday=2020-03-22&tree=all

---
