# Comments for MOZILLA-845741

## Comment 0 by cdiehl@mozilla.com
*2013-02-27T09:33:54Z*

Created attachment 718882
trace

During initial fuzz tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by cdiehl@mozilla.com
*2013-02-27T09:35:51Z*

This happened during fuzzing the JSEP in two separate windows.

---

## Comment 2 by rjesup@jesup.org
*2013-03-12T21:23:08Z*

This is almost certainly a data race on mUpdateFinished.  It's set on the caller side (Mainthread) and read in MSG without any locking.  This could be resolved by having Finish operate on the MSG thread by inserting a message instead of just setting a flag.  (I'm not sure if that would cause any other issues, however)

I haven't checked all the versions, but I think this affects all the way back to FF19, probably before.

I suspect the downside might be MSG thread taking longer to notice that Finish() or EndAllTracksAndFinish() was called.  I don't know if that would cause any real problems so long as they eventually synchronize; I haven't thought it through. (Tim?)

---

## Comment 3 by rjesup@jesup.org
*2013-04-06T13:42:39Z*

Created attachment 734235
Set mUpdateFinished under lock

Looked at this several times before seeing my mistake: when I switched to FinishWithLockHeld(), I didn't remove the level of braces around the AutoLock

---

## Comment 4 by roc@ocallahan.org
*2013-04-07T23:14:12Z*

Comment on attachment 734235
Set mUpdateFinished under lock

Review of attachment 734235:
-----------------------------------------------------------------

thanks for taking this!!

---

## Comment 5 by rjesup@jesup.org
*2013-04-08T12:09:04Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/59e93bff76d4

We'll want this for Aurora/22, and it's a small-enough/safe-enough bug to consider for Beta/21

---

## Comment 6 by ryanvm@gmail.com
*2013-04-09T00:17:37Z*

https://hg.mozilla.org/mozilla-central/rev/59e93bff76d4

---

## Comment 7 by rjesup@jesup.org
*2013-04-12T00:23:46Z*

Comment on attachment 734235
Set mUpdateFinished under lock

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 803976

User impact if declined: TSAN bugs are inherently risky and compiler/optimizer and runtime timing dependent.  Nuclear missiles could be launched (to borrow a phrase from the "there are no such things as benign data races" article.

Testing completed (on m-c, etc.): on m-c

Risk to taking this patch (and alternatives if risky): No appreciable risk

String or IDL/UUID changes made by this patch: none

---

## Comment 8 by rjesup@jesup.org
*2013-04-14T05:47:56Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/76f7efd3e9c1

---

## Comment 9 by rjesup@jesup.org
*2013-04-17T22:44:10Z*

Roc - should we nominate this for beta?

---

## Comment 10 by roc@ocallahan.org
*2013-04-18T12:02:39Z*

I think it's probably not worth it.

---

## Comment 11 by rjesup@jesup.org
*2013-04-18T15:25:21Z*

Thanks!

---
