# Comments for MOZILLA-1682938

## Comment 0 by a.beingessner@gmail.com
*2020-12-16T19:50:22Z*

Created attachment 9193587
tsan-backtrace-dec-2020.txt

Found [while bringing up wpt under tsan](https://treeherder.mozilla.org/jobs?repo=try&revision=88817a23677a10ba02835a0b4380071027af10e9&selectedTaskRun=cFvNBOhmRZeATsQjQESeDw.0). Tentatively marking as security in case this can cause buffer overruns.

It looks like m_writeIndex needs to be atomic. The documentation on `writeIndex` even says "Background threads can call this to check if there's anything to read". Not sure if a more robust synchronization of the state is also required.

This code is extremely old and pulled in from Chrome, so presumably they have fixed this issue upstream by now?

Permalinks to problematic lines:

[ReverbInputBuffer::writeIndex](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/dom/media/webaudio/blink/ReverbInputBuffer.h#50)

[ReverbInputBuffer::write](https://searchfox.org/mozilla-central/rev/c7cf087b6e1384608ca3989f042f12f7cabd0a5f/dom/media/webaudio/blink/ReverbInputBuffer.cpp#50-53)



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

## Comment 1 by continuation@gmail.com
*2020-12-16T19:57:45Z*

Yeah, looks like you are right. It appears to be atomic now in Chromium: https://chromium.googlesource.com/chromium/src/+/HEAD/third_party/blink/renderer/platform/audio/reverb_input_buffer.h

---

## Comment 2 by continuation@gmail.com
*2020-12-16T19:59:08Z*

Here's the commit: https://chromium.googlesource.com/chromium/src/+/98eec82ac5d51f5c4923b858d4513d9d4db786b3%5E%21/third_party/blink/renderer/platform/audio/reverb_input_buffer.h

---

## Comment 3 by continuation@gmail.com
*2020-12-16T22:31:24Z*

Oops, here's the actual commit that fixes the race: https://chromium.googlesource.com/chromium/src/+/e027b261dc44c339f395f2dba24c36923c405018

---

## Comment 4 by a.beingessner@gmail.com
*2020-12-17T15:32:31Z*

Created attachment 9193742
Bug 1682938 - fixup ReverbInputBuffer's writeIndex. r?mccr8


This mirrors the change made in https://chromium.googlesource.com/chromium/src/+/e027b261dc44c339f395f2dba24c36923c405018%5E%21/

Resolving an issue that chromium fixed in 2017, but was only now noticed in the firefox copy due to tsan. See also:
https://bugs.chromium.org/p/chromium/issues/detail?id=732918

I'm not sure why they changed the implementation to no longer silently drop writes that are too long, so I'm making the assertion a release one to be safe.

---

## Comment 5 by continuation@gmail.com
*2020-12-17T18:56:39Z*

Chrome also only noticed it due to TSan. They filed it as a security bug, but it doesn't appear to have been assigned a rating.

---

## Comment 6 by a.beingessner@gmail.com
*2020-12-18T17:36:38Z*

Comment on attachment 9193742
Bug 1682938 - fixup ReverbInputBuffer's writeIndex. r?mccr8

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: Unclear. I expect this would mostly only allow you to read uninitialized/old waveform values into the sound system, creating some garbled noises. Google didn't do an analysis of how exploitable this was.

A comment I added indicates concurrency needs to be minded, but honestly that's just clear from patch making things atomic. I can remove it if desired, though.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which older supported branches are affected by this flaw?**: all branches
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: It should backport cleanly to anything from 2019. Any earlier and some minor changes will need to be made for reformatting. Otherwise this code has largely been untouched since it was added.
* **How likely is this patch to cause regressions; how much testing does it need?**: It changes the "out of bounds write" behaviour from "silently dropping the write" to a release assert (because the chrome devs also applied that change). I'm not confident I've tested that it's fine sufficiently.

---

## Comment 7 by tom@mozilla.com
*2020-12-21T15:08:08Z*

Comment on attachment 9193742
Bug 1682938 - fixup ReverbInputBuffer's writeIndex. r?mccr8

Approved to land and uplift

---

## Comment 8 by ryanvm@gmail.com
*2020-12-21T17:22:59Z*

https://hg.mozilla.org/integration/autoland/rev/798d7b63c7111c67291e49306e5eb07891136962

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2020-12-22T09:51:27Z*

https://hg.mozilla.org/mozilla-central/rev/798d7b63c711

---

## Comment 10 by release-mgmt-account-bot@mozilla.tld
*2020-12-23T17:00:11Z*

As part of a security bug pattern analysis, we are requesting your help with a high level analysis of this bug. It is our hope to develop static analysis (or potentially runtime/dynamic analysis) in the future to identify classes of bugs.

Please visit [this google form](https://docs.google.com/forms/d/e/1FAIpQLSe9uRXuoMK6tRglbNL5fpXbun_oEb6_xC2zpuE_CKA_GUjrvA/viewform?usp=pp_url&entry.2124261401=https%3A%2F%2Fbugzilla.mozilla.org%2Fshow_bug.cgi%3Fid%3D1682938) to reply.

---

## Comment 11 by jcristau@mozilla.com
*2021-01-05T10:42:34Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/80664afb7099

---

## Comment 12 by ryanvm@gmail.com
*2021-01-05T20:48:46Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/90258b5cfdc9

---
