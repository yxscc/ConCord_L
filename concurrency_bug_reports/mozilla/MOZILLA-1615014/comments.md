# Comments for MOZILLA-1615014

## Comment 0 by choller@mozilla.com
*2020-02-12T18:27:27Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 11c9c5ce3955.

This looks like a race on initializing `mPerformanceCounter` vs. using it.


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
*2020-02-12T18:27:30Z*

Created attachment 9126163
Detailed Crash Information

---

## Comment 2 by jstutte@mozilla.com
*2020-02-12T19:51:03Z*

Christian, do you have an rr trace for this we could feed into pernosco?

---

## Comment 3 by jstutte@mozilla.com
*2020-02-12T20:02:22Z*

Looking at [this assert](https://hg.mozilla.org/mozilla-central/annotate/11c9c5ce395543b8584722a96e52655277ec49ee/dom/workers/WorkerPrivate.cpp#l4998) it seems that we don't expect the WorkerPrivate to be used from different threads, what instead seems to happen here.

:asuth, some more input for "ARCH::worker-event-queues-cleanup" ?

---

## Comment 4 by choller@mozilla.com
*2020-02-12T20:10:40Z*

(In reply to Jens Stutte [:jstutte] from comment #2)
> Christian, do you have an rr trace for this we could feed into pernosco?

I'm not sure if TSan would even work with rr in the first place. It is possible to reproduce this though by running `dom/websocket/tests/test_worker_websocket5.html`.

---

## Comment 5 by shes050117@gmail.com
*2020-03-16T14:32:47Z*

A defect with information so marking this P3 for now.

---

## Comment 6 by jstutte@mozilla.com
*2020-03-18T09:06:23Z*

Hi Perry, is this eventually wanted by design?

---

## Comment 7 by me@perryjiang.com
*2020-03-19T07:07:43Z*

Yeah, it looks like it.

---

## Comment 8 by me@perryjiang.com
*2020-03-19T07:25:10Z*

Created attachment 9134335
Bug 1615014 - ensure performance storage/counter is set before being read r?#dom-workers-and-storage-reviewers

WorkerThreadPrimaryRunnable possibly indirectly creates a
SendInitBackgroundRunnable (runs on the main thread), which causes a data race
with CompileScriptRunnable (runs on the worker thread) by having an
unsynchronized read/write of WorkerPrivate::mPerformanceCounter.

---

## Comment 9 by pulsebot@bmo.tld
*2020-03-26T03:23:57Z*

Pushed by pjiang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/52798009e73a
ensure performance storage/counter is set before being read r=dom-workers-and-storage-reviewers,asuth

---

## Comment 10 by malexandru@mozilla.com
*2020-03-26T09:38:10Z*

https://hg.mozilla.org/mozilla-central/rev/52798009e73a

---

## Comment 11 by release-mgmt-account-bot@mozilla.tld
*2020-03-26T10:16:14Z*

Since the status are different for nightly and release, what's the status for beta?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#missing_beta_status.py).

---
