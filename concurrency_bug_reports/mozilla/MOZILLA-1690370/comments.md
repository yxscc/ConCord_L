# Comments for MOZILLA-1690370

## Comment 0 by jkratzer@mozilla.com
*2021-02-02T19:27:14Z*

Created attachment 9200730
log_ffp_asan_454.log.27443.txt

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 20210202-57bcdf857d44.

For detailed crash information, see attachment.
General information about TSan reports
Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.
Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.
False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by a.beingessner@gmail.com
*2021-02-03T17:59:06Z*

This is racing on the value of mShuttingDown, although weirdly in this case both threads are setting it to true? So pretty benign but potentially an indication that something more scary could be happening.

Naive fix is to just make mShuttingDown atomic.

Permalink to problematic lines:

[NullifyConsumeBodyPump](https://searchfox.org/mozilla-central/rev/927e525f481a93a8f63d27a78ae6201e42b1b1fb/dom/base/BodyConsumer.h#87)

vs

[BodyConsumer::Create](https://searchfox.org/mozilla-central/rev/927e525f481a93a8f63d27a78ae6201e42b1b1fb/dom/base/BodyConsumer.cpp#302)

---

## Comment 2 by simon.giesecke@gmail.com
*2021-02-04T09:35:27Z*

It seems to me that the callback in `BodyConsumer::Create` should rather dispatch its action to the worker's owning thread. There are other callbacks that already dispatch to a different thread, such as `https://searchfox.org/mozilla-central/rev/927e525f481a93a8f63d27a78ae6201e42b1b1fb/dom/workers/ScriptLoader.cpp#2331-2335`.

---

## Comment 3 by jstutte@mozilla.com
*2021-02-04T09:44:11Z*

Hi Eden, can you take a look here? Thanks!

---

## Comment 4 by a.beingessner@gmail.com
*2021-02-04T17:32:23Z*

Oh it occurs to me that Bug 1686156 is probably strongly related to this one.

---

## Comment 5 by echuang@mozilla.com
*2021-02-09T13:50:45Z*

Created attachment 9202035
Bug 1690370 - Remove race condition on BodyConsumer::mShuttingDown

---

## Comment 6 by simon.giesecke@gmail.com
*2021-02-09T15:02:06Z*

*** Bug 1686156 has been marked as a duplicate of this bug. ***

---

## Comment 7 by pulsebot@bmo.tld
*2021-02-10T19:38:23Z*

Pushed by archaeopteryx@coole-files.de:
https://hg.mozilla.org/integration/autoland/rev/b4948157d961
Remove race condition on BodyConsumer::mShuttingDown r=dom-worker-reviewers,sg

---

## Comment 8 by btara@mozilla.com
*2021-02-11T05:15:27Z*

https://hg.mozilla.org/mozilla-central/rev/b4948157d961

---
