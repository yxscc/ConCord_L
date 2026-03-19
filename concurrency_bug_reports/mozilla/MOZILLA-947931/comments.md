# Comments for MOZILLA-947931

## Comment 0 by kats@bugmash.staktrace.com
*2013-12-09T15:23:02Z*

I was writing a test for some code in APZC and I ran into a case where gtest was warning of a possible deadlock. In general I think we code where APZCTreeManager holds the mTreeLock and then calls into AsyncPanZoomController, which picks up mMonitor. Bug 940706 added the reverse, where in functions like OnSingleTapUp, we hold mMonitor and then call ConvertToGecko, which calls APZCTreeManager::GetInputTransforms, which picks up mTreeLock. This is bad as it can potentially result in deadlock depending on the threading scheme being used.

---

## Comment 1 by kats@bugmash.staktrace.com
*2013-12-09T15:25:50Z*

Created attachment 8344646
Remove unnecessary locking

I don't believe this locking is needed any more

---

## Comment 2 by b56girard@gmail.com
*2013-12-09T16:32:57Z*

Comment on attachment 8344646
Remove unnecessary locking

Review of attachment 8344646:
-----------------------------------------------------------------

Does AsyncPanZoomController::ConvertToGecko http://mxr.mozilla.org/mozilla-central/source/gfx/layers/ipc/AsyncPanZoomController.cpp#789 need a lock then? We should avoid holding the lock when calling into the controller.

---

## Comment 3 by kats@bugmash.staktrace.com
*2013-12-09T17:36:43Z*

Actually that's a good point. I thought ConvertToGecko didn't need a lock but it does access mFrameMetrics in one place which will need a lock. I'll update the patch.

---

## Comment 4 by kats@bugmash.staktrace.com
*2013-12-09T17:39:37Z*

Created attachment 8344733
Remove unnecessary locking

---

## Comment 5 by dharvey@mozilla.com
*2013-12-10T02:40:26Z*

I pushed this to try along with my patches and is looking green: https://tbpl.mozilla.org/?tree=Try&rev=e0905361a062

---

## Comment 6 by botond@mozilla.com
*2013-12-10T19:01:08Z*

Comment on attachment 8344733
Remove unnecessary locking

Review of attachment 8344733:
-----------------------------------------------------------------

The patch looks good.

I wonder if we could be a little more proactive in avoiding the potential deadlock here. For example, can we add a private GetTreeManager() method to APZC which asserts that the APZC does not hold the mMonitor (since methods called on the TM will likely grab the tree lock), and enforce that an APZC only accesses the tree manager through that function?

---

## Comment 7 by kats@bugmash.staktrace.com
*2013-12-10T19:48:53Z*

Enforcing that the tree manager is only accessed through that function is the hard bit. We have the same problem with mFrameMetrics - we have a GetFrameMetrics() function that checks if the monitor is held but we're still using mFrameMetrics directly all over the place. Anthony Jones' work in bug 897017 might be helpful here but it seems to have stalled for now.

---

## Comment 8 by botond@mozilla.com
*2013-12-10T19:52:52Z*

(In reply to Kartikaya Gupta (email:kats@mozilla.com) from comment #7)
> Enforcing that the tree manager is only accessed through that function is
> the hard bit. We have the same problem with mFrameMetrics - we have a
> GetFrameMetrics() function that checks if the monitor is held but we're
> still using mFrameMetrics directly all over the place. Anthony Jones' work
> in bug 897017 might be helpful here but it seems to have stalled for now.

I think there is value in introducing the function and adding a comment saying that you should call it instead of accessing mTreeManager, even if we don't enforce it yet.

---

## Comment 9 by kats@bugmash.staktrace.com
*2013-12-11T17:14:12Z*

(In reply to Botond Ballo [:botond] from comment #8)
> I think there is value in introducing the function and adding a comment
> saying that you should call it instead of accessing mTreeManager, even if we
> don't enforce it yet.

There is some value in that, yes. I've filed bug 949008 for it though since I didn't want to do it here.

---

## Comment 10 by kats@bugmash.staktrace.com
*2013-12-11T17:15:54Z*

https://hg.mozilla.org/integration/b2g-inbound/rev/68c4271ae6ce

---

## Comment 11 by ryanvm@gmail.com
*2013-12-12T03:06:51Z*

https://hg.mozilla.org/mozilla-central/rev/68c4271ae6ce

---

## Comment 12 by ryanvm@gmail.com
*2013-12-12T16:26:33Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/08035fdd06d3

---
