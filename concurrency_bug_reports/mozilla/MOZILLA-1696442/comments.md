# Comments for MOZILLA-1696442

## Comment 0 by a.beingessner@gmail.com
*2021-03-04T15:44:00Z*

Created attachment 9206932
tsan-backtrace-mar-2021.txt

I can't really provide any interesting insights other than that clearly the Parent of an APZController is getting racily read on the main thread while it's being written on the compositor thread. This is a potential security issue since that's a race on the value of a RefPtr (and therefore a potential UAF).

Is there some sort of system in place to synchronize the compositor's and the main thread's accesses? Why is it not applicable here?

(This was discovered in the reports for Bug 1612600, after we fixed the original issue that had the same RefPtr signature, I haven't investigated for how long it's been happening.)

Permalinks to problematic lines:

* [PrepareNodeForLayer](https://searchfox.org/mozilla-central/rev/002023eb262be9db3479142355e1675645d52d52/gfx/layers/apz/src/APZCTreeManager.cpp#1173)

* [APZHandleResult](https://searchfox.org/mozilla-central/rev/002023eb262be9db3479142355e1675645d52d52/gfx/layers/apz/src/APZInputBridge.cpp#280)

---

## Comment 1 by botond@mozilla.com
*2021-03-04T18:40:57Z*

Hiro, this is new since bug 1678505.

Calling `AsyncPanZoomController::GetParent()` needs to be done while holding [`APZCTreeManager::mTreeLock`](https://searchfox.org/mozilla-central/rev/eeb8cf278192d68b3977d0adb4d43f1463439269/gfx/layers/apz/src/APZCTreeManager.h#797). Sorry for missing this during review.

---

## Comment 2 by hikezoe.birchill@mozilla.com
*2021-03-04T21:32:05Z*

The cases where we need to walk up the APZC tree is when ScrollingDownWillMoveDynamicToolbar() returns true, [here](https://searchfox.org/mozilla-central/rev/eeb8cf278192d68b3977d0adb4d43f1463439269/gfx/layers/apz/src/APZInputBridge.cpp#78) and [here](https://searchfox.org/mozilla-central/rev/eeb8cf278192d68b3977d0adb4d43f1463439269/gfx/layers/apz/src/InputQueue.cpp#889). So if ScrollingDownWillMoveDynamicToolbar() returns a pair of {boolean, const AsyncPanZoomController*} and the `const AsyncPanZoomController*` is the handoffed APZC, we don't need to walk up the APZC tree there.


(In reply to Botond Ballo [:botond] from comment #1)

> Calling `AsyncPanZoomController::GetParent()` needs to be done while holding [`APZCTreeManager::mTreeLock`](https://searchfox.org/mozilla-central/rev/eeb8cf278192d68b3977d0adb4d43f1463439269/gfx/layers/apz/src/APZCTreeManager.h#797). Sorry for missing this during review.

No problem, and thanks! TIL an important fundamental thing about APZ. :)

---

## Comment 3 by hikezoe.birchill@mozilla.com
*2021-03-04T22:11:41Z*

Created attachment 9207047
Bug 1696442 - Make ScrollingDownWillMoveDynamicToolbar return a pair of boolean and cont AsyncPanZoomController*. r?botond

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2021-03-11T09:44:05Z*

Make ScrollingDownWillMoveDynamicToolbar return a pair of boolean and cont AsyncPanZoomController*. r=botond
https://hg.mozilla.org/integration/autoland/rev/7cd1158b5e50b2a8b5a8d91e76a1545dd68b6210
https://hg.mozilla.org/mozilla-central/rev/7cd1158b5e50

---
