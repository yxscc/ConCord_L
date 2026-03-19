# Comments for MOZILLA-1606635

## Comment 0 by choller@mozilla.com
*2020-01-02T14:09:31Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision d1ac49b9eb3e.

This race is on `mNestedState` and could be a problem if that field's value can be `NestedState::DirectoryOpenPending` before being assigned `NestedState::BeginLoadData`. If this is not possible, then the race is probably benign.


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
*2020-01-02T14:09:33Z*

Created attachment 9118333
Detailed Crash Information

---

## Comment 2 by jvarga@igalia.com
*2020-01-09T10:45:36Z*

I'll take a look.

---

## Comment 3 by simon.giesecke@gmail.com
*2020-02-27T17:12:09Z*

The code around https://searchfox.org/mozilla-central/rev/b2ccce862ef38d0d150fcac2b597f7f20091a0c7/dom/localstorage/ActorsParent.cpp#7189 looks rather strange to me:
```
  mNestedState = NestedState::DirectoryOpenPending;
  RefPtr<DirectoryLock> pendingDirectoryLock =
      QuotaManager::Get()->CreateDirectoryLock(PERSISTENCE_TYPE_DEFAULT, mGroup,
                                               mOrigin,
                                               mozilla::dom::quota::Client::LS,
                                               /* aExclusive */ false, this);
  MOZ_ASSERT(pendingDirectoryLock);

  if (mNestedState == NestedState::DirectoryOpenPending) {
    mPendingDirectoryLock = std::move(pendingDirectoryLock);
  }
```

So `mNestedState` is assigned a value, then the directory lock is created, and then it is checked if `mNestedState` still has the assigned value!? `mNestedState` is not an atomic, so if this is really expected to be possibly changed in between, it must be made atomic or synchronized in some other way.

And as the race dump shows, the IO Thread is actually running an operation concurrently.

So is the solution for this just to make `mNestedState` atomic?

Or is this the IO Thread not supposed to do anything at this point, and there is a more complex bug behind this? But then the `if` condition wouldn't make any sense.

---

## Comment 4 by jvarga@igalia.com
*2020-02-28T07:42:58Z*

Created attachment 9129704
Bug 1606635 - Modify QuotaManager::OpenDirectory to return a pending lock; r=asuth

---

## Comment 5 by jvarga@igalia.com
*2020-02-28T07:51:06Z*

Thanks for the initial investigation. There should always be only one thread touching mNestedState.
However, CreateDirectoryLock may synchronously call DirectoryLockAcquired if the new directory lock is not blocked by other locks.
DirectoryLockAcquired clears mPendingDirectoryLock. So if DirectoryLockAcquired is called synchronously, mPendingDirectoryLock would never be cleared if we didn't have:
if (mNestedState == NestedState::DirectoryOpenPending) {
  mPendingDirectoryLock = std::move(pendingDirectoryLock);
}

DirectoryLockAcquired also calls SendToIOThread which activates the QM I/O thread which may race with PBackground thread in this case. We shouldn't be touching mNestedState after we call SendToIOThread.

I submitted a patch which fixes this problem.

---

## Comment 6 by pulsebot@bmo.tld
*2020-02-29T04:03:37Z*

Pushed by jvarga@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ad8efac474bf
Modify QuotaManager::OpenDirectory to return a pending lock; r=asuth,dom-workers-and-storage-reviewers,sg

---

## Comment 7 by opoprus@mozilla.com
*2020-02-29T04:21:54Z*

Backed out changeset ad8efac474bf (bug 1606635) for build bustages multiple failures in:

builds/worker/workspace/build/src/dom/cache/Context.cpp 
builds/worker/workspace/build/src/dom/simpledb/ActorsParent.cpp
builds/worker/workspace/build/src/dom/quota/ActorsParent.cpp
builds/worker/workspace/build/src/dom/indexedDB/ActorsParent.cpp

Push that started the failures: https://treeherder.mozilla.org/#/jobs?repo=autoland&selectedJob=291069174&resultStatus=superseded%2Ctestfailed%2Cbusted%2Cexception%2Crunnable&revision=ad8efac474bffd7282bcc8c7a3d0e0c8eb688b69

Failure log: https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=291069174&repo=autoland&lineNumber=32204

Backout: https://hg.mozilla.org/integration/autoland/rev/dd067bf8dec86029202bdef6ea7ab9bc36687f49

---

## Comment 8 by pulsebot@bmo.tld
*2020-02-29T04:46:44Z*

Pushed by jvarga@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/183a3765f0b6
Modify QuotaManager::OpenDirectory to return a pending lock; r=asuth,dom-workers-and-storage-reviewers,sg

---

## Comment 9 by csabou@mozilla.com
*2020-02-29T09:58:17Z*

https://hg.mozilla.org/mozilla-central/rev/183a3765f0b6

---

## Comment 10 by release-mgmt-account-bot@mozilla.tld
*2020-02-29T10:16:20Z*

Since the status are different for nightly and release, what's the status for beta?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#missing_beta_status.py).

---

## Comment 11 by choller@mozilla.com
*2020-03-05T09:22:44Z*

Reopening this to also remove the suppression for this bug.

---

## Comment 12 by choller@mozilla.com
*2020-03-05T09:27:05Z*

Created attachment 9131033
Bug 1606635 - Remove suppression for fixed bug. r?janv

---

## Comment 13 by pulsebot@bmo.tld
*2020-03-05T15:08:18Z*

Pushed by choller@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/c3d3dafadf51
Remove suppression for fixed bug. r=janv

---

## Comment 14 by dluca@mozilla.com
*2020-03-05T21:33:06Z*

https://hg.mozilla.org/mozilla-central/rev/c3d3dafadf51

---
