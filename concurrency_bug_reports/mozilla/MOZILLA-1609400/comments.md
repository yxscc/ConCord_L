# Comments for MOZILLA-1609400

## Comment 0 by choller@mozilla.com
*2020-01-15T11:45:44Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 12fb5e522dd3.

A quick look at the code seems to indicate that this is unexpected: Both `CurrentDriver` and `mozilla::MediaTrackGraphImpl::SetCurrentDriver` have a comment on them that the monitor lock needs to be held, which apparently is not the case here.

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

## Comment 1 by choller@mozilla.com
*2020-01-15T11:45:45Z*

Created attachment 9121014
Detailed Crash Information

---

## Comment 2 by achronop@gmail.com
*2020-01-15T13:11:07Z*

The access of the `mDriver` must happen with the monitor held if it is not in the graph (audio) thread or the audio thread is not running. `CurrentDriver()` method, on debug, [verifies that](https://searchfox.org/mozilla-central/rev/9b4b41b95cbcda63f565bdc24411e15248f91d83/dom/media/MediaTrackGraphImpl.h#567-571). We need to suppress it or to update the comment if that fixes the report.

---

## Comment 3 by choller@mozilla.com
*2020-01-15T13:38:22Z*

(In reply to Alex Chronopoulos [:achronop] from comment #2)
> The access of the `mDriver` must happen with the monitor held if it is not in the graph (audio) thread or the audio thread is not running. `CurrentDriver()` method, on debug, [verifies that](https://searchfox.org/mozilla-central/rev/9b4b41b95cbcda63f565bdc24411e15248f91d83/dom/media/MediaTrackGraphImpl.h#567-571). We need to suppress it or to update the comment if that fixes the report.

Please note that the report is still valid, we are concurrently setting and reading `mDriver` at the same time from two different threads (main thread and MediaGraphThread). Just ignoring this race is likely not the right way to move forward here, unless the `mDriver` update was not effectful (overwriting `mDriver` with the same value that it already had).

---

## Comment 4 by achronop@gmail.com
*2020-01-15T15:11:07Z*

Hmm the way I read it is that we access the `mDriver` (through `CurrentDriver()`) which has been previously written by T1 ('MediaTrackGrph'). The tricky point is that it does not happen in parallel. Actually, at that point, the T1 thread has been closed and deleted. This is by design. The way that the code works allows access to `mDriver` without the mutex held if the second thread (T1) is closed. The code in debug has several checks to verify that like the one I [linked](https://searchfox.org/mozilla-central/rev/9b4b41b95cbcda63f565bdc24411e15248f91d83/dom/media/MediaTrackGraphImpl.h#567-571) above. That is why I believe is safe. In any case, I can be missing something. I am pulling in Paul for another pair of eyes.

---

## Comment 5 by choller@mozilla.com
*2020-01-15T15:20:21Z*

(In reply to Alex Chronopoulos [:achronop] from comment #4)
> Hmm the way I read it is that we access the `mDriver` (through `CurrentDriver()`) which has been previously written by T1 ('MediaTrackGrph'). The tricky point is that it does not happen in parallel. Actually, at that point, the T1 thread has been closed and deleted.

TSan tracks the life-cycle of all threads and the thread T1 is still alive and running according to TSan when the access happens.

---

## Comment 6 by padenot@mozilla.com
*2020-01-16T17:52:30Z*

The issue is that the write is not synchronized. The read is done locked, but not the write.

https://treeherder.mozilla.org/#/jobs?repo=try&revision=ccc34d4c68dcfe7cb63e9a55ff029a47a013db1b

---

## Comment 7 by padenot@mozilla.com
*2020-01-20T14:14:59Z*

Created attachment 9121836
Bug 1609400 - Lock when setting a graph's current driver. r?achronop

---

## Comment 8 by brycebugemail@gmail.com
*2020-01-21T23:49:48Z*

Adding priority to remove from triage.

---

## Comment 9 by pulsebot@bmo.tld
*2020-01-23T15:31:08Z*

Pushed by padenot@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/287cc842571b
Lock when setting a graph's current driver. r=achronop

---

## Comment 10 by rmaries@mozilla.com
*2020-01-23T21:50:46Z*

https://hg.mozilla.org/mozilla-central/rev/287cc842571b

---

## Comment 11 by karlt@mozbugz.karlt.net
*2020-01-30T05:22:12Z*

*** Bug 1607650 has been marked as a duplicate of this bug. ***

---

## Comment 12 by karlt@mozbugz.karlt.net
*2020-01-30T05:39:46Z*

Regression from https://hg.mozilla.org/mozilla-central/rev/054b3c992edcada48dae64016aac9e13a53a8e55#l1.214

---

## Comment 13 by karlt@mozbugz.karlt.net
*2020-01-30T05:50:54Z*

Comment on attachment 9121836
Bug 1609400 - Lock when setting a graph's current driver. r?achronop

### Beta/Release Uplift Approval Request
* **User impact if declined**: Anything.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: This makes behavior more similar to how it was prior to the change that caused the regression.  There is a risk that this somehow interferes with new code, but I've looked over the usage in current code and I don't see any significant differences on beta.
* **String changes made/needed**: None.

---

## Comment 14 by jcristau@mozilla.com
*2020-01-30T09:40:23Z*

Comment on attachment 9121836
Bug 1609400 - Lock when setting a graph's current driver. r?achronop

approved for 73.0b12, thanks

---

## Comment 15 by malexandru@mozilla.com
*2020-01-30T14:46:49Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/ff04ad75dcd2

---

## Comment 16 by karlt@mozbugz.karlt.net
*2020-02-06T06:55:28Z*

*** Bug 1607317 has been marked as a duplicate of this bug. ***

---
