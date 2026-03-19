# Comments for MOZILLA-1313489

## Comment 0 by ericrahm+bz@gmail.com
*2016-10-27T20:46:21Z*

Convert xpcom/tests/TestDeadlockDetectorScalability.cpp to a gtest and move to xpcom/tests/gtest/.

---

## Comment 1 by ericrahm+bz@gmail.com
*2016-11-03T23:50:54Z*

Created attachment 8807380
Part 1: Remove dead code

MozReview-Commit-ID: HSS4Sf7O1I6

---

## Comment 2 by ericrahm+bz@gmail.com
*2016-11-03T23:51:25Z*

Created attachment 8807381
Part 2: Convert DeadlockDetectorScalability to a gtest

This converts the tests to gtests. Most of them are just runtime tests and just
hava dummy assertion that everything ran. One test remains disabled, although
it's still built-in. You can run the disabled test with the following command:

> GTEST_ALSO_RUN_DISABLED_TESTS=1 ./mach gtest DeadlockDetectorScalability.*

MozReview-Commit-ID: 57rxjiZKjQ6

---

## Comment 3 by ericrahm+bz@gmail.com
*2016-11-03T23:54:19Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=cd31ed5e8449

---

## Comment 4 by ericrahm+bz@gmail.com
*2016-11-07T18:29:45Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=b875e45ae35c

---

## Comment 5 by ericrahm+bz@gmail.com
*2016-11-07T22:27:32Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/5a062f72097d95c6f8c92515380d889286d0daa3
Bug 1313489 - Part 1: Remove dead code. r=froydnj

https://hg.mozilla.org/integration/mozilla-inbound/rev/276b093c968ffc889f465161b7aa1fe80c796988
Bug 1313489 - Part 2: Convert DeadlockDetectorScalability to a gtest. r=froydnj

---

## Comment 6 by philringnalda@gmail.com
*2016-11-08T03:14:39Z*

Backed out in https://hg.mozilla.org/integration/mozilla-inbound/rev/01800003ec3b043995e4ec1daaaf827e7ee2bbee for OS X builds being silly and continuing to burn like https://treeherder.mozilla.org/logviewer.html#?job_id=38802396&repo=mozilla-inbound even after the one where they started doing it was backed out for something else.

---

## Comment 7 by ericrahm+bz@gmail.com
*2016-11-09T01:48:01Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=ec5c37d6dec1

---

## Comment 8 by ericrahm+bz@gmail.com
*2016-11-09T18:25:23Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/7b0acef284ad19804d1d3d681cba2f5ba6622377
Bug 1313489 - Part 1: Remove dead code. r=froydnj

https://hg.mozilla.org/integration/mozilla-inbound/rev/54098e53a5841ce10c1f3fc2bb507b77587e7d7c
Bug 1313489 - Part 2: Convert DeadlockDetectorScalability to a gtest. r=froydnj

---

## Comment 9 by aryx.bugmail@gmx-topmail.de
*2016-11-09T20:16:18Z*

Also had to backout this out to get no failing hunks on backout of bug 1313488:

https://hg.mozilla.org/integration/mozilla-inbound/rev/3aa99c2ab46d92ca0f1480d36aed87b49c575efd
https://hg.mozilla.org/integration/mozilla-inbound/rev/2e21f3a89751b5bf85d8c10b983dfcc845452cf8

---

## Comment 10 by ericrahm+bz@gmail.com
*2016-11-10T00:25:47Z*

Testing fix in bug 1313489, comment 12.

---

## Comment 11 by ericrahm+bz@gmail.com
*2016-11-10T20:47:55Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/fd51f48870d92772efbf6156c98e1cb92c616c77
Bug 1313489 - Part 1: Remove dead code. r=froydnj

https://hg.mozilla.org/integration/mozilla-inbound/rev/03fc16d0df1b81173e37fd65c515f335e2496a08
Bug 1313489 - Part 2: Convert DeadlockDetectorScalability to a gtest. r=froydnj

---

## Comment 12 by kwierso@gmail.com
*2016-11-11T21:59:54Z*

https://hg.mozilla.org/mozilla-central/rev/fd51f48870d9
https://hg.mozilla.org/mozilla-central/rev/03fc16d0df1b

---
