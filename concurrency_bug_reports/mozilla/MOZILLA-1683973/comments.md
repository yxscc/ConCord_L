# Comments for MOZILLA-1683973

## Comment 0 by a.beingessner@gmail.com
*2020-12-22T23:00:14Z*

Created attachment 9194489
tsan-backtrace-dec-2020.txt

Found [while testing the full shutdown and wpt code under tsan](https://treeherder.mozilla.org/jobs?repo=try&revision=1c892e7833f86bae737cf52560b40b8c38d56120&selectedTaskRun=bryXFmduRuSovplmH3UWEw.1). Seems pretty benign, but might cause some problems later?

mShutdownRequested's value apparently isn't being properly being synchronized between startup and shutdown.

Problematic Lines:

[VRService::StopInternal](https://searchfox.org/mozilla-central/rev/5a90b263f71b558fd14bade65b0c4ae5e216e646/gfx/vr/service/VRService.cpp#146)

vs

[VRService::ServiceInitialize](https://searchfox.org/mozilla-central/rev/5a90b263f71b558fd14bade65b0c4ae5e216e646/gfx/vr/service/VRService.cpp#176)

## General information about TSan reports

### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by orangefactor@bots.tld
*2021-01-25T06:33:04Z*

1 failures in 3488 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683973&startday=2021-01-18&endday=2021-01-24&tree=all

---

## Comment 2 by orangefactor@bots.tld
*2021-02-01T06:38:28Z*

1 failures in 3891 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-central: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1683973&startday=2021-01-25&endday=2021-01-31&tree=all

---

## Comment 3 by a.beingessner@gmail.com
*2021-02-04T22:01:31Z*

Proceeding with the naive fix of just making mShutdownRequested atomic. I'm a bit dubious of this shutdown code, though.

---

## Comment 4 by a.beingessner@gmail.com
*2021-02-04T22:10:13Z*

Created attachment 9201261
Bug 1683973 - make VrService::mShutdownRequested atomic.

---

## Comment 5 by pulsebot@bmo.tld
*2021-02-09T18:00:16Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/f6d32d648f98
make VrService::mShutdownRequested atomic. r=jrmuizel

---

## Comment 6 by ncsoregi@mozilla.com
*2021-02-10T03:42:09Z*

https://hg.mozilla.org/mozilla-central/rev/f6d32d648f98

---
