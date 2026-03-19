# Comments for MOZILLA-1618444

## Comment 0 by karlt@mozbugz.karlt.net
*2020-02-27T04:49:46Z*

This was caught with `./mach mochitest --keep-open=false --debugger=rr dom/media/tests/mochitest/test_getUserMedia_audioCapture.html`
https://pernos.co/debug/TBL9mENXKG17AXYB84fcLA/index.html

I did have some patches for bug 1596655 applied, but I'm not aware of contributing effects from them.

Graph shutdown is apparently triggered on "xpcom-will-shutdown", which leads to clearing of mDriver on the main thread.

SourceMediaTrack::AppendData(), called on the `MediaDecoderStateMachine` thread, acquires the track mutex and [checks](https://searchfox.org/mozilla-central/rev/49ed791eec93335abfe6c2880f84c324e73e47e6/dom/media/MediaTrackGraph.cpp#2611) for GraphImpl() as well as `mUpdateTrack->mEnded`.

It then acquires the graph mutex and calls `graph->EnsureNextIteration()`, which crashes on null `mDriver`.

---

## Comment 1 by karlt@mozbugz.karlt.net
*2020-02-27T04:51:30Z*

This is probably triggered by https://hg.mozilla.org/integration/autoland/rev/2523464caf47#l4.36
because previously `mGraphDriverAsleep` would have been false when the graph driver handed control from graph thread to main thread.

It doesn't affect release builds because their content processes don't go through XPCOM shutdown.

---

## Comment 2 by karlt@mozbugz.karlt.net
*2020-02-28T05:19:37Z*

I first looked into calling `End()` from `SourceMediaTrack::NotifyForcedShutdown()`, but I don't know that we can rule out a new `SourceMediaTrack` being added after those calls.

---

## Comment 3 by karlt@mozbugz.karlt.net
*2020-02-28T05:24:58Z*

Created attachment 9129696
Bug 1618444 don't EnsureNextIteration() in AppendData() after forced shutdown r?padenot


The driver can be safely checked and used with the monitor held, because the
driver is changed only while the monitor is held.

---

## Comment 4 by karlt@mozbugz.karlt.net
*2020-02-28T06:21:04Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=7b8c02c92fc72bf47567caf5701b560e3a2d0312&selectedJob=290892813

---

## Comment 5 by karlt@mozbugz.karlt.net
*2020-02-28T06:21:22Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=7b8c02c92fc72bf47567caf5701b560e3a2d0312

---

## Comment 6 by pulsebot@bmo.tld
*2020-03-02T09:33:44Z*

Pushed by ktomlinson@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fccd2c39ce30
don't EnsureNextIteration() in AppendData() after forced shutdown r=padenot

---

## Comment 7 by btara@mozilla.com
*2020-03-02T21:32:41Z*

https://hg.mozilla.org/mozilla-central/rev/fccd2c39ce30

---
