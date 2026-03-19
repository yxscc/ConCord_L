# Comments for MOZILLA-1607588

## Comment 0 by choller@mozilla.com
*2020-01-07T21:47:09Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision bc5880b621d5.

This is a race I saw during the `security/manager/ssl/tests/unit/test_nss_shutdown.js` test. It looks like a use-after-free on an `nssToken`. The main thread has `ShutdownNSS()` on the stack, so I assume this could be a shutdown problem, but it is unclear to me if this is test-only or if the same can happen in production. At most, this could cause intermittent test failures (crashes) of the particular test. And indeed we have bug 1563837 and bug 1546720 on file for intermittent crashes of this particular test.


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
*2020-01-07T21:47:10Z*

Created attachment 9119217
Detailed Crash Information

---

## Comment 2 by jc@insufficient.coffee
*2020-01-08T21:03:27Z*

I spent some time this morning going through this code comparing to prior notes for NSS shutdown. It's good that we do have finally an exact case of what's happening during this race, but sadly we already knew the final culprits, and the ultimate cause being that NSS is synchronizing the wrong things during slot destruction... which is rough to fix.

I'm marking this P2 because it's worth a few hours searching before we decide P1 or P3.

---

## Comment 3 by a.beingessner@gmail.com
*2020-10-27T15:56:23Z*

Created attachment 9184016
Bug 1607588 - Remove supression for seemingly fixed issue. r?decoder



Depends on D94852

---

## Comment 4 by pulsebot@bmo.tld
*2020-10-28T13:58:04Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ac0770d9bdfa
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 5 by malexandru@mozilla.com
*2020-10-28T21:50:31Z*

https://hg.mozilla.org/mozilla-central/rev/ac0770d9bdfa

---

## Comment 6 by a.beingessner@gmail.com
*2020-12-18T23:41:23Z*

Created attachment 9194043
tsan-backtrace-dec-2020.txt

I hit this again while [turning on firefox's full shutdown code for tsan](https://treeherder.mozilla.org/jobs?repo=try&revision=6ce845f41e844d217137636791c14618d659067e&selectedTaskRun=Lk505bv6SQu4NwTYdPAivg.0).

[nssToken_Destroy](https://searchfox.org/mozilla-central/rev/58e955b8005b4845c42e874a6b9aa5b223ef0d82/security/nss/lib/dev/devtoken.c#39)

vs

[nssSlot_GetToken](https://searchfox.org/mozilla-central/source/security/nss/lib/dev/devslot.c#313)

---

## Comment 7 by a.beingessner@gmail.com
*2020-12-21T18:35:41Z*

Created attachment 9194263
Bug 1607588 - add back supression for code that gets stressed more in a full shutdown. r?decoder



Depends on D100264

---

## Comment 8 by pulsebot@bmo.tld
*2021-01-08T20:13:03Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e17a24cf19c8
add back supression for code that gets stressed more in a full shutdown. r=decoder

---

## Comment 9 by btara@mozilla.com
*2021-01-09T09:27:41Z*

https://hg.mozilla.org/mozilla-central/rev/e17a24cf19c8

---

## Comment 10 by orangefactor@bots.tld
*2021-01-11T06:19:02Z*

1 failures in 2956 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-beta: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1607588&startday=2021-01-04&endday=2021-01-10&tree=all

---

## Comment 11 by release-mgmt-account-bot@mozilla.tld
*2021-08-06T12:01:23Z*

The leave-open keyword is there and there is no activity for 6 months.
:beurdouche, maybe it's time to close this bug?

---

## Comment 12 by release-mgmt-account-bot@mozilla.tld
*2022-02-14T12:02:17Z*

The leave-open keyword is there and there is no activity for 6 months.
:beurdouche, maybe it's time to close this bug?

---

## Comment 13 by jschanck@mozilla.com
*2022-03-29T17:25:17Z*

Created attachment 9269891
Bug 1607588 - Remove suppression for NSS shutdown race. r?decoder

---

## Comment 14 by pulsebot@bmo.tld
*2022-03-29T18:51:16Z*

Pushed by jschanck@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/51dfe326a194
Remove suppression for NSS shutdown race. r=decoder

---

## Comment 15 by ncsoregi@mozilla.com
*2022-03-30T03:55:51Z*

https://hg.mozilla.org/mozilla-central/rev/51dfe326a194

---
