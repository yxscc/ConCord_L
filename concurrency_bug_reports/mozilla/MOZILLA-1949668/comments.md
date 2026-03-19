# Comments for MOZILLA-1949668

## Comment 0 by pbone@mozilla.com
*2025-02-21T08:26:10Z*

Bug 1920451 changed the order of removing an arena from the list before purging dirty pages from it, this introduced a race condition.

Thread MayPurgeStep:  Finds arena
Thread MayPurgeStep:  Purges memory from arena and is finished so it clears mIsDeferredPurgePending
Thread 2: Releases more memory in the arena and sets mIsDeferredPurgePending
Thread 2: Adds the arena to the list of requests (a no-op, it's already there)
Thread MayPurgeStep: Removes arena from list.

Now the arena has the flag set but is not in the list.  Deferred purging will never release memory from it.

I suggest removing the arena from the list before attempting to purge memory from it.

---

## Comment 1 by release-mgmt-account-bot@mozilla.tld
*2025-02-21T08:42:27Z*

Set release status flags based on info from the regressing bug 1920451

:jstutte, since you are the author of the regressor, bug 1920451, could you take a look? Also, could you set the severity field?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#needinfo_regression_author.py).

---

## Comment 2 by jstutte@mozilla.com
*2025-02-21T11:00:34Z*

Created attachment 9467633
Bug 1949668 - Avoid a race that might end up with a situation where we stop purging an arena. r?smaug

---

## Comment 3 by pulsebot@bmo.tld
*2025-02-21T13:54:50Z*

Pushed by jstutte@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4cb558574e3b
Avoid a race that might end up with a situation where we stop purging an arena. r=smaug

---

## Comment 4 by sstanca@mozilla.com
*2025-02-21T17:01:51Z*

https://hg.mozilla.org/mozilla-central/rev/4cb558574e3b

---
