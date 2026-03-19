# Comments for MOZILLA-1460289

## Comment 0 by kats@bugmash.staktrace.com
*2018-05-09T14:18:42Z*

Created attachment 8974398
Thread backtraces

I ran into a deadlock on nightly, the root cause is that we hold the sIndirectLayerTrees lock in RecvAdoptChild when we clone the WebRenderAPI. That blocks on the render backend thread, which is blocked on the scene builder thread, which is trying to acquire the sIndirectLayerTreesLock.

Thread stacks attached.

The fix should be to not hold the sIndirectLayerTreesLock while cloning the WebRenderAPI.

---

## Comment 1 by kats@bugmash.staktrace.com
*2018-05-09T14:20:54Z*

This is basically another variant of https://bugzilla.mozilla.org/show_bug.cgi?id=1457246

---

## Comment 2 by kats@bugmash.staktrace.com
*2018-05-09T17:09:12Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=cd5d467bd5d2a24c9e56d97e0a8600472ce7a89b

---

## Comment 3 by kats@bugmash.staktrace.com
*2018-05-09T17:48:53Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=f23215218e54eba613aa36f15a2534bc3ed0c02d

---

## Comment 4 by kats@bugmash.staktrace.com
*2018-05-09T19:24:27Z*

Created attachment 8974502
Bug 1460289 - Reduce scope of indirect layer tree lock in RecvAdoptChild.

In particular, this change makes it so that we are not holding the lock
when we clone the WebRenderAPI, because that can result in a deadlock.

Review commit: https://reviewboard.mozilla.org/r/242828/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/242828/

---

## Comment 5 by sotaro.ikeda.g@gmail.com
*2018-05-09T23:16:36Z*

Comment on attachment 8974502
Bug 1460289 - Reduce scope of indirect layer tree lock in RecvAdoptChild.

https://reviewboard.mozilla.org/r/242828/#review248764

good catch!

---

## Comment 6 by pulsebot@bmo.tld
*2018-05-10T00:55:19Z*

Pushed by kgupta@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fc2188a4b2d9
Reduce scope of indirect layer tree lock in RecvAdoptChild. r=sotaro

---

## Comment 7 by ncsoregi@mozilla.com
*2018-05-10T09:54:59Z*

https://hg.mozilla.org/mozilla-central/rev/fc2188a4b2d9

---
