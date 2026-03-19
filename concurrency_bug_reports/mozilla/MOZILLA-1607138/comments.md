# Comments for MOZILLA-1607138

## Comment 0 by choller@mozilla.com
*2020-01-06T08:46:55Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision c0a6eb95b65c.

This is a race on the non-atomic global `gXPCOMThreadsShutDown`. I don't know enough about our shutdown routines to tell how this should be fixed or if this is even expected. Depending on the code creating the timer in question here, making `gXPCOMThreadsShutDown` a (non-relaxed) atomic could solve the problem. But if the timer existed pre-shutdown and is not cancelled by the shutdown, then it could still fire randomly afterwards.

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
*2020-01-06T08:46:56Z*

Created attachment 9118758
Detailed Crash Information

---

## Comment 2 by a.beingessner@gmail.com
*2020-10-27T15:56:11Z*

Created attachment 9184015
Bug 1607138 - Remove supression for seemingly fixed issue. r?decoder

---

## Comment 3 by pulsebot@bmo.tld
*2020-10-28T13:58:02Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/fb3f09394f1d
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 4 by malexandru@mozilla.com
*2020-10-28T21:50:28Z*

https://hg.mozilla.org/mozilla-central/rev/fb3f09394f1d

---

## Comment 5 by a.beingessner@gmail.com
*2020-10-30T20:56:37Z*

Created attachment 9184924
Bug 1607138 - Backed out changeset fb3f09394f1d. r?decoder

---

## Comment 6 by pulsebot@bmo.tld
*2020-10-30T22:33:03Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0508775e5be3
Backed out changeset fb3f09394f1d. r=decoder

---

## Comment 7 by abutkovits@mozilla.com
*2020-10-31T09:55:44Z*

https://hg.mozilla.org/mozilla-central/rev/0508775e5be3

---

## Comment 8 by a.beingessner@gmail.com
*2020-11-02T12:48:22Z*

(was supposed to be leave-open, sorry!)

---

## Comment 9 by kwright@mozilla.com
*2021-01-20T20:28:14Z*

Created attachment 9198262
Bug 1607138 - gXPCOMThreadsShutdown should be atomic

This commit makes `gXPCOMThreadsShutdown` atomic. I've deliberated on this one for a while because I was mostly interested in how timer threads may be trying to init during shutdown, but these aren't the only places where we are making accesses into `gXPCOMThreadsShutdown` so it should be made atomic regardless.

---

## Comment 10 by kwright@mozilla.com
*2021-01-20T20:30:31Z*

Created attachment 9198264
Bug 1607138 - Remove suppression for gXPCOMThreadsShutdown

This is no longer going to be detected by tsan. I figure with full shutdown enabled we should be able to see if there were other issues around this one.

---

## Comment 11 by pulsebot@bmo.tld
*2021-01-21T16:07:20Z*

Pushed by kwright@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4c798c8a8aaf
gXPCOMThreadsShutdown should be atomic r=xpcom-reviewers,mccr8
https://hg.mozilla.org/integration/autoland/rev/40e53357bfe1
Remove suppression for gXPCOMThreadsShutdown r=decoder

---

## Comment 12 by btara@mozilla.com
*2021-01-21T21:37:41Z*

https://hg.mozilla.org/mozilla-central/rev/4c798c8a8aaf
https://hg.mozilla.org/mozilla-central/rev/40e53357bfe1

---

## Comment 13 by release-mgmt-account-bot@mozilla.tld
*2021-01-21T22:16:14Z*

Since the status are different for nightly and release, what's the status for beta?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#missing_beta_status.py).

---

## Comment 14 by a.beingessner@gmail.com
*2021-01-26T15:06:26Z*

*** Bug 1281292 has been marked as a duplicate of this bug. ***

---
