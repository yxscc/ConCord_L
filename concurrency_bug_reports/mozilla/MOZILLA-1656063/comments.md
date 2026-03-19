# Comments for MOZILLA-1656063

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-07-29T20:03:29Z*

**Filed by:** bcampen [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=311427409&repo=try
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/AezTkbN5S8mu2EMeZZ6WUg/runs/0/artifacts/public/logs/live_backing.log

---

---

## Comment 1 by docfaraday@gmail.com
*2020-07-29T21:10:17Z*

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/platforms/ffmpeg/ffvpx/FFVPXRuntimeLinker.cpp#128

vs

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/FFTBlock.h#86

at

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/FFTBlock.cpp#40

---

## Comment 2 by docfaraday@gmail.com
*2020-07-29T21:12:56Z*

Are we running init code multiple times here?

---

## Comment 3 by docfaraday@gmail.com
*2020-07-29T21:18:09Z*

Starting here:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/webaudio/FFTBlock.h#43-48

Init has a check to see whether it has already run:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/platforms/ffmpeg/ffvpx/FFVPXRuntimeLinker.cpp#60-62

Whereas GetRDFTFuncs does not:

https://searchfox.org/mozilla-central/rev/cffd9b5302b6b6f51533d895a785b48ff418aec1/dom/media/platforms/ffmpeg/ffvpx/FFVPXRuntimeLinker.cpp#123-134

It _seems_ like the intent here is to run this just once, though.

---

## Comment 4 by docfaraday@gmail.com
*2020-07-29T21:19:21Z*

This is a racy access to a function pointer.

---

## Comment 5 by padenot@mozilla.com
*2020-07-30T10:53:10Z*

Created attachment 9167008
Bug 1656063 - Only load function pointer in FFTBlock once. r?karlt

---

## Comment 6 by karlt@mozbugz.karlt.net
*2020-07-31T01:42:13Z*

Undefined behavior due to reading from memory that may be concurrently re-written with its existing value, but we'd be very unlucky if the compiler was doing something that would make this exploitable.

---

## Comment 7 by padenot@mozilla.com
*2020-07-31T12:20:27Z*

Comment on attachment 9167008
Bug 1656063 - Only load function pointer in FFTBlock once. r?karlt

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: https://bugzilla.mozilla.org/show_bug.cgi?id=1656063#c6 explains what is happening. It's reasonably easy to understand what's going on from the patch only, but it's a concurrent write of a pointer by the same value, from different threads, it's not horrible.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which older supported branches are affected by this flaw?**: all
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: This backports cleanly.
* **How likely is this patch to cause regressions; how much testing does it need?**: I don't expect any regression.

---

## Comment 8 by tom@mozilla.com
*2020-07-31T16:21:23Z*

Comment on attachment 9167008
Bug 1656063 - Only load function pointer in FFTBlock once. r?karlt

Approved to land. If uplift is warranted (it seems from c6 this isn't likely exploitable?) feel free to request.

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2020-08-01T09:56:28Z*

https://hg.mozilla.org/integration/autoland/rev/af3620fc2747c1b4dbb72504fd731e9e4e3779d3
https://hg.mozilla.org/mozilla-central/rev/af3620fc2747

---
