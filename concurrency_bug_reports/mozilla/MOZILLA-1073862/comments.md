# Comments for MOZILLA-1073862

## Comment 0 by sotaro.ikeda.g@gmail.com
*2014-09-27T20:09:55Z*

+++ This bug was initially created as a clone of Bug #1044241 +++

This bug is created based on Bug 1010966 Comment 28. There is a possibility to cause dead lock. TileClient::DiscardBackBuffer() requests LayerTransaction out side of LayerTransaction. This is caused by Bug 1044241.

Actual deadlock is not reported until now. But when it happens an application becomes freeze until killed.

---

## Comment 1 by sotaro.ikeda.g@gmail.com
*2014-09-27T20:17:49Z*

Created attachment 8496466
patch - Remove RemoveTextureFromCompositableTracker usage for back buffer removal

---

## Comment 2 by sotaro.ikeda.g@gmail.com
*2014-09-27T20:19:44Z*

[Blocking Requested - why for this release]: Deadlock could happen on application's main thread.

---

## Comment 3 by sotaro.ikeda.g@gmail.com
*2014-09-27T20:20:34Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #1)
> Created attachment 8496466
> patch - Remove RemoveTextureFromCompositableTracker usage for back buffer
> removal

RemoveTextureFromCompositableTracker is not necessary for backbuffer removal. It is redundant.

---

## Comment 4 by sotaro.ikeda.g@gmail.com
*2014-09-27T21:31:50Z*

Also need to handle a case of Bug 1010966 Comment 31.

---

## Comment 5 by sotaro.ikeda.g@gmail.com
*2014-09-27T21:41:53Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #4)
> Also need to handle a case of Bug 1010966 Comment 31.

It is calused by Bug 1027088.

---

## Comment 6 by sotaro.ikeda.g@gmail.com
*2014-09-27T22:23:09Z*

(In reply to Sotaro Ikeda [:sotaro] from comment #5)
> (In reply to Sotaro Ikeda [:sotaro] from comment #4)
> > Also need to handle a case of Bug 1010966 Comment 31.
> 
> It is calused by Bug 1027088.

It could not cause a dead lock. When Bug 1010966 Comment 31 happens, CompositableClient is also soon destroyed. It makes RemoveTextureFromCompositableTracker's state to complete.

---

## Comment 7 by sotaro.ikeda.g@gmail.com
*2014-09-27T22:23:55Z*

Therefore attachment 8496466 is enough for the possible deadlock's workaround.

---

## Comment 8 by sotaro.ikeda.g@gmail.com
*2014-09-29T14:19:25Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/ef4dc337248b

---

## Comment 9 by ryanvm@gmail.com
*2014-09-29T19:02:41Z*

https://hg.mozilla.org/mozilla-central/rev/ef4dc337248b

---

## Comment 10 by ryang@mozilla.com
*2014-09-30T09:44:22Z*

Triage set to 2.0+.

---

## Comment 11 by ryanvm@gmail.com
*2014-09-30T14:03:37Z*

Please nominate this patch for aurora and b2g32 approval when you get a chance :)

---

## Comment 12 by sotaro.ikeda.g@gmail.com
*2014-09-30T14:38:02Z*

Comment on attachment 8496466
patch - Remove RemoveTextureFromCompositableTracker usage for back buffer removal

NOTE: Please see https://wiki.mozilla.org/Release_Management/B2G_Landing to better understand the B2G approval process and landings.

[Approval Request Comment]
Bug caused by (feature/regressing bug #): Bug 1044241.
User impact if declined: application can freeze.
Testing completed: locally tested.
Risk to taking this patch (and alternatives if risky): low risk.
String or UUID changes made by this patch: none

---

## Comment 13 by milaninbugzilla@gmail.com
*2014-09-30T17:01:42Z*

(In reply to Rachelle Yang [:ryang][ryang@mozilla.com] from comment #10)
> Triage set to 2.0+.

When we + something, let's make sure we add the reason(s) why, even if it's a trivial "regression, phone can freeze" type of thing.

---

## Comment 14 by ryanvm@gmail.com
*2014-09-30T21:13:50Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/def5fe6b2272

Needs rebasing for b2g32 uplift.

---

## Comment 15 by sotaro.ikeda.g@gmail.com
*2014-10-01T17:31:47Z*

(In reply to Ryan VanderMeulen [:RyanVM UTC-4] from comment #14)
> https://hg.mozilla.org/releases/mozilla-aurora/rev/def5fe6b2272
> 
> Needs rebasing for b2g32 uplift.

Sorry, I misunderstood. b2g32 is not affected by this bug.

---
