# Comments for MOZILLA-1615265

## Comment 0 by nerli@mozilla.com
*2020-02-13T13:17:40Z*

[Tracking Requested - why for this release]:

Central as beta: https://treeherder.mozilla.org/#/jobs?repo=try&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel%2Crunnable&revision=048c63ff0b3cb2c6aa74490654b411862b07e03d&selectedJob=288692316

Failure log: https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=288692316&repo=try&lineNumber=2196

[task 2020-02-13T11:20:50.946Z] 11:20:50     INFO - Buffered messages finished
[task 2020-02-13T11:20:50.947Z] 11:20:50    ERROR - TEST-UNEXPECTED-FAIL | automation.py | application terminated with exit code -6
[task 2020-02-13T11:20:50.948Z] 11:20:50     INFO - runtests.py | Application ran for: 0:03:00.081722
[task 2020-02-13T11:20:50.948Z] 11:20:50     INFO - zombiecheck | Reading PID log: /tmp/tmpbS_28opidlog
[task 2020-02-13T11:20:50.949Z] 11:20:50     INFO - ==> process 1949 launched child process 1966
[task 2020-02-13T11:20:50.950Z] 11:20:50     INFO - zombiecheck | Checking for orphan process with PID: 1966
[task 2020-02-13T11:20:50.950Z] 11:20:50     INFO -  Traceback (most recent call last):
[task 2020-02-13T11:20:50.951Z] 11:20:50     INFO -    File "/builds/worker/workspace/build/tests/mochitest/runtests.py", line 2852, in doTests
[task 2020-02-13T11:20:50.951Z] 11:20:50     INFO -      e10s=options.e10s
[task 2020-02-13T11:20:50.952Z] 11:20:50     INFO -    File "/builds/worker/workspace/build/tests/mochitest/runtests.py", line 2371, in runApp
[task 2020-02-13T11:20:50.952Z] 11:20:50     INFO -      raise exc(value).with_traceback(tb)
[task 2020-02-13T11:20:50.953Z] 11:20:50     INFO -  AttributeError: 'timeout' object has no attribute 'with_traceback'
[task 2020-02-13T11:20:50.954Z] 11:20:50    ERROR - Automation Error: Received unexpected exception while running application
[task 2020-02-13T11:20:50.954Z] 11:20:50    ERROR - 
[task 2020-02-13T11:20:50.955Z] 11:20:50     INFO - Stopping web server
[task 2020-02-13T11:20:50.962Z] 11:20:50     INFO - Stopping web socket server
[task 2020-02-13T11:20:50.984Z] 11:20:50     INFO - Stopping ssltunnel
[task 2020-02-13T11:20:51.003Z] 11:20:51  WARNING - leakcheck | refcount logging is off, so leaks can't be detected!

---

## Comment 1 by continuation@gmail.com
*2020-02-13T16:01:10Z*

I'm not too familiar with TSan reports, but it looks like we're accessing mToken in MaybeFinishOffThreadDecode() without holding the lock? I don't know why this would only be failing on beta.

---

## Comment 2 by choller@mozilla.com
*2020-02-13T16:07:49Z*

This race sounds familiar, we likely fixed this on central in the last cycle but didn't uplift (I can't find the bug right now, can look later again). In general, there might be quite a few races that have been fixed on central only without an uplift. So we probably need a general strategy here. Maybe for now, we shouldn't run TSan on beta at all until this has settled a bit.

---

## Comment 3 by continuation@gmail.com
*2020-02-13T16:12:15Z*

(In reply to Christian Holler (:decoder) from comment #2)
> This race sounds familiar, we likely fixed this on central in the last cycle but didn't uplift (I can't find the bug right now, can look later again). In general, there might be quite a few races that have been fixed on central only without an uplift. So we probably need a general strategy here. Maybe for now, we shouldn't run TSan on beta at all until this has settled a bit.

Isn't this for Gecko-75-as-beta? So it should contain all of the fixes on m-c.

---

## Comment 4 by continuation@gmail.com
*2020-02-13T16:13:33Z*

Bug 1608462 is in the same callback, but a different error.

---

## Comment 5 by apavel@mozilla.com
*2020-02-15T09:31:52Z*

(In reply to Andrew McCreight [:mccr8] from comment #3)
> (In reply to Christian Holler (:decoder) from comment #2)
> > This race sounds familiar, we likely fixed this on central in the last cycle but didn't uplift (I can't find the bug right now, can look later again). In general, there might be quite a few races that have been fixed on central only without an uplift. So we probably need a general strategy here. Maybe for now, we shouldn't run TSan on beta at all until this has settled a bit.
> 
> Isn't this for Gecko-75-as-beta? So it should contain all of the fixes on m-c.

Yes, it is.

---

## Comment 6 by choller@mozilla.com
*2020-02-16T09:35:31Z*

Created attachment 9126938
TSan Race Information (autoland 45a6cdb1ddce5b86ed5360b078fa1c696f0693cc)

---

## Comment 7 by choller@mozilla.com
*2020-02-16T09:41:03Z*

This also appeared intermittently on autoland now although I am not sure it is exactly the same issue. The problem here is that one stack is consistently missing (most likely caused by a suppression).

We can suppress `ScriptPreloader::OffThreadDecodeCallback` to make this work on beta, but I suspect we are hiding one or more bugs here that we are not aware of. It could be masked by suppressions for some of the other outstanding JS bugs.

---

## Comment 8 by orangefactor@bots.tld
*2020-02-17T06:33:30Z*

4 failures in 4690 pushes (0.001 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 4

Platform breakdown:
* linux64-tsan: 4

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1615265&startday=2020-02-10&endday=2020-02-16&tree=all

---

## Comment 9 by release-mgmt-account-bot@mozilla.tld
*2020-02-17T12:10:34Z*

[Bugbug](https://github.com/mozilla/bugbug/) thinks this bug is a regression, but please revert this change in case of error.

---

## Comment 10 by apavel@mozilla.com
*2020-02-17T20:42:28Z*

(In reply to Christian Holler (:decoder) from comment #7)
> This also appeared intermittently on autoland now although I am not sure it is exactly the same issue. The problem here is that one stack is consistently missing (most likely caused by a suppression).
> 
> We can suppress `ScriptPreloader::OffThreadDecodeCallback` to make this work on beta, but I suspect we are hiding one or more bugs here that we are not aware of. It could be masked by suppressions for some of the other outstanding JS bugs.

I've used this for classifying on autoland too. Should we file another bug for that?

---

## Comment 11 by choller@mozilla.com
*2020-02-18T11:13:40Z*

No, I can add the suppression in this bug. But I am afraid of adding such a generic suppression and if we can resolve this bug in time, I would prefer doing that.

Kris, I've looked into the one stack we have here and this is part of the code involved in the race:

```
  if (cache->mToken && !cache->mFinishDecodeRunnablePending) {
    cache->mFinishDecodeRunnablePending = true; // <--- Race Report here
    NS_DispatchToMainThread(
        NewRunnableMethod("ScriptPreloader::DoFinishOffThreadDecode", cache,
                          &ScriptPreloader::DoFinishOffThreadDecode));
  }
```

The only other location where we write to `mFinishDecodeRunnablePending` is in `ScriptPreloader::DoFinishOffThreadDecode()` where we set it to false and that method is not guarded by any locks.

When those two methods are racing, a runnable can be dispatched and `mFinishDecodeRunnablePending` be immediately set to `false` afterwards, which is probably undesired.

---

## Comment 12 by choller@mozilla.com
*2020-02-20T09:36:53Z*

Created attachment 9127784
Bug 1615265 - Suppress data race in OffThreadDecodeCallback. r?nbp

---

## Comment 13 by pulsebot@bmo.tld
*2020-02-20T12:09:51Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0f1a8e4c6a76
Suppress data race in OffThreadDecodeCallback. r=nbp

---

## Comment 14 by malexandru@mozilla.com
*2020-02-20T16:59:38Z*

https://hg.mozilla.org/mozilla-central/rev/0f1a8e4c6a76

---

## Comment 15 by opoprus@mozilla.com
*2020-02-21T17:20:47Z*

Christian, 
Should we mark this as verify fixed since this is not happening anymore in beta simulations?

---

## Comment 16 by apavel@mozilla.com
*2020-02-21T23:22:53Z*

Verified fixed in latest beta sims:
https://treeherder.mozilla.org/#/jobs?repo=try&revision=f4b39d095b171278401890819d2d91dece81f055&group_state=expanded

---

## Comment 17 by orangefactor@bots.tld
*2020-02-24T06:11:29Z*

2 failures in 4045 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1
* mozilla-central: 1

Platform breakdown:
* linux64-tsan: 2

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1615265&startday=2020-02-17&endday=2020-02-23&tree=all

---

## Comment 18 by cpeterson@mozilla.com
*2020-03-23T21:39:56Z*

I'll send this bug to Fission triage since three XPConnect peers will be there to discuss.

---

## Comment 19 by cpeterson@mozilla.com
*2020-03-27T17:36:55Z*

kmag says he will make the racing field atomic. The race should be harmless because it is just an optimization.

P3

---

## Comment 20 by cpeterson@mozilla.com
*2020-03-27T17:38:58Z*

Tentatively assigning to kmag because he said he will make the racing field atomic.

---

## Comment 21 by release-mgmt-account-bot@mozilla.tld
*2020-09-24T12:02:14Z*

The leave-open keyword is there and there is no activity for 6 months.
:peterv, maybe it's time to close this bug?

---

## Comment 22 by a.beingessner@gmail.com
*2020-10-27T15:57:05Z*

Created attachment 9184020
Bug 1615265 - Remove supression for seemingly fixed issue. r?decoder



Depends on D94856

---

## Comment 23 by pulsebot@bmo.tld
*2020-10-27T16:42:21Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6e297cea9592
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 24 by abutkovits@mozilla.com
*2020-10-28T09:29:54Z*

https://hg.mozilla.org/mozilla-central/rev/6e297cea9592

---

## Comment 25 by a.beingessner@gmail.com
*2020-10-28T14:02:00Z*

oops, didn't need to be leave-open anymore

---

## Comment 26 by a.beingessner@gmail.com
*2020-10-29T12:14:42Z*

Created attachment 9184492
Bug 1615265 - Backed out changeset 6e297cea9592 and applied proper change. r?decoder


I accidentally got these two mixed up!!

---

## Comment 27 by pulsebot@bmo.tld
*2020-11-02T15:15:08Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e251b635944c
Backed out changeset 6e297cea9592 and applied proper change. r=decoder

---

## Comment 28 by btara@mozilla.com
*2020-11-02T21:44:53Z*

https://hg.mozilla.org/mozilla-central/rev/e251b635944c

---
