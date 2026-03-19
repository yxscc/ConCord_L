# Comments for MOZILLA-1685838

## Comment 0 by twsmith@mozilla.com
*2021-01-09T04:19:24Z*

Created attachment 9196205
Detailed Crash Information

The attached crash information was detected by ThreadSanitizer while loading a video on youtube.com on mozilla-central 20210108-e7ad4ad7c65b.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by a.beingessner@gmail.com
*2021-01-13T15:18:04Z*

`mAudioTracks.mNumTracks` is being accessed on two separate threads without being properly synchronized. `Buffered` does acquire `mMutex`, but it's not intended to guard this field in particular, so `OnDemuxerInitDone` never acquires it. So it seems it's a question of whether mNumTracks should be made atomic, or whether it should become one of the fields protected by mMutex.

---------

Permalinks to problematic lines:

[TrackBuffersManager::Buffered](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/dom/media/mediasource/TrackBuffersManager.cpp#385)

vs

[TrackBuffersManager::OnDemuxerInitDone](https://searchfox.org/mozilla-central/rev/07342ce09126c513540c1c343476e026cfa907bf/dom/media/mediasource/TrackBuffersManager.cpp#1236)

---

## Comment 2 by kwright@mozilla.com
*2021-01-20T20:24:58Z*

Created attachment 9198260
Bug 1685838 - Make TrackDate::mNumTracks atomic

`HasAudio` is capable of racing between `TrackBuffersManager::OnDemuxerInitDone` and `TrackBuffersManager::Buffer`. One option was to protect all of these calls by the mutex, or we could simply make `TrackData::mNumTracks` atomic. The latter seems like a reasonable solution given it looks like it’s only got one notable race between its accesses.

---

## Comment 3 by pulsebot@bmo.tld
*2021-01-25T18:32:24Z*

Pushed by kwright@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4085c8036020
Make TrackDate::mNumTracks atomic r=bryce

---

## Comment 4 by smolnar@mozilla.com
*2021-01-26T09:33:18Z*

https://hg.mozilla.org/mozilla-central/rev/4085c8036020

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2021-01-28T12:00:37Z*

The patch landed in nightly and beta is affected.
:KrisWright, is this bug important enough to require an uplift?
If not please set `status_beta` to `wontfix`.


For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---
