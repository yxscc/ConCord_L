# Comments for MOZILLA-1433579

## Comment 0 by kats@bugmash.staktrace.com
*2018-01-26T21:59:45Z*

Created attachment 8945910
Stack trace

From https://treeherder.mozilla.org/logviewer.html#?job_id=158718499&repo=try&lineNumber=5235

We acquire the APZ tree lock at [1] and then while holding we try to acquire it again at [2]. The second acquistion is not a re-entrant one so it's a deadlock. Full stack is attached.

[1] https://searchfox.org/mozilla-central/rev/38bddf549db0f26d4d7575cf695958ff703a3ed7/gfx/layers/apz/src/APZCTreeManager.cpp#505
[2] https://searchfox.org/mozilla-central/rev/38bddf549db0f26d4d7575cf695958ff703a3ed7/gfx/layers/apz/src/APZCTreeManager.cpp#2388

---

## Comment 1 by botond@mozilla.com
*2018-01-26T23:30:02Z*

I think the root of the problem here is that the non-WR codepath calls AdvanceAnimations in a loop over the Layer(Metrics) tree, while the WR codepath calls AdvanceAnimations in a loop over the hit testing tree; the former does not involve holding the tree lock but the latter does.

Currently, AdvanceAnimations assumes the tree lock is not held when it's called, thus running into a problem with the WR codepath.

Since the Layer tree is going away in the long term, perhaps one approach to fixing this would be to have the non-WR codepath (AsyncCompositionManager) call a method like APZCTreeManager::AdvanceAnimations(), which loops over the hit testing tree (like the WR codepath) to call AsyncPanZoomController::AdvanceAnimations(). AsyncPanZoomController::AdvanceAnimations() can then assume the tree lock is held when it's called, and not try to acquire it itself.

Another approach would be to just make the tree lock recursive.

---

## Comment 2 by kats@bugmash.staktrace.com
*2018-01-31T15:57:50Z*

(In reply to Botond Ballo [:botond] from comment #1)
> Since the Layer tree is going away in the long term, perhaps one approach to
> fixing this would be to have the non-WR codepath (AsyncCompositionManager)
> call a method like APZCTreeManager::AdvanceAnimations(), which loops over
> the hit testing tree (like the WR codepath) to call
> AsyncPanZoomController::AdvanceAnimations().
> AsyncPanZoomController::AdvanceAnimations() can then assume the tree lock is
> held when it's called, and not try to acquire it itself.

I tried doing it this way, but BuildOverscrollHandoffChain() (which is where the nested lock acquisition happens, that we would want to remove) is called from a bunch of different places. So all of those places would then have to acquire the tree lock as well. I got halfway through implementing it and realized that it just makes the code more convoluted.

> Another approach would be to just make the tree lock recursive.

I'll try this

---

## Comment 3 by kats@bugmash.staktrace.com
*2018-01-31T18:25:47Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=049d4ac261b583a5110e84a2d44038a81b975c82

Looking good

---

## Comment 4 by kats@bugmash.staktrace.com
*2018-01-31T18:26:27Z*

Created attachment 8947172
Bug 1433579 - Allow recursively holding the APZ tree lock.

Review commit: https://reviewboard.mozilla.org/r/216946/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/216946/

---

## Comment 5 by botond@mozilla.com
*2018-01-31T19:31:37Z*

Comment on attachment 8947172
Bug 1433579 - Allow recursively holding the APZ tree lock.

https://reviewboard.mozilla.org/r/216946/#review222812

---

## Comment 6 by pulsebot@bmo.tld
*2018-01-31T19:36:57Z*

Pushed by kgupta@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/cd7ae44342ff
Allow recursively holding the APZ tree lock. r=botond

---

## Comment 7 by shindli@mozilla.com
*2018-01-31T22:36:10Z*

https://hg.mozilla.org/mozilla-central/rev/cd7ae44342ff

---

## Comment 8 by jan@ikenmeyer.eu
*2018-02-01T19:30:05Z*

*** Bug 1434593 has been marked as a duplicate of this bug. ***

---
