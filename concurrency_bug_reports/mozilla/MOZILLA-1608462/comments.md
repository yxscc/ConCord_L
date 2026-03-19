# Comments for MOZILLA-1608462

## Comment 0 by choller@mozilla.com
*2020-01-10T15:36:08Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 12fb5e522dd3.

This looks different to the profiler-related deadlock that I filed the other day, even though both of these are related to off-thread compilation.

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
*2020-01-10T15:36:09Z*

Created attachment 9120082
Detailed Crash Information

---

## Comment 2 by nicolas.b.pierron@mozilla.com
*2020-01-10T16:54:23Z*

Based on the stack traces, my blind guess would be that this could cause content processes to dead-lock.

---

## Comment 3 by nicolas.b.pierron@mozilla.com
*2020-02-20T10:12:28Z*

Neha, do you know who would be the best person (timewise) to fix issues with the ScriptPreloader (this issue and Bug 1615265)?

---

## Comment 4 by continuation@gmail.com
*2020-03-23T19:47:45Z*

Maybe Chris can help.

---

## Comment 5 by cpeterson@mozilla.com
*2020-03-23T21:39:33Z*

(In reply to Nicolas B. Pierron [:nbp] from comment #3)
> Neha, do you know who would be the best person (timewise) to fix issues with the ScriptPreloader (this issue and Bug 1615265)?

I'll send this bug to Fission triage since three XPConnect peers will be there to discuss.

---

## Comment 6 by cpeterson@mozilla.com
*2020-03-27T17:39:51Z*

kmag talked with decoder about this bug. kmag doesn't think this lock inversion can cause a real deadlock, so we can suppress the warning.

P3

---

## Comment 7 by a.beingessner@gmail.com
*2020-10-22T22:21:39Z*

Created attachment 9183306
tsan-backtrace-oct-2020.txt

Triage: still an issue.

Is it possible that this is another instance of https://github.com/google/sanitizers/issues/488 ? We've run into this with monitors before -- see Bug 1651770 for an example.

---

## Comment 8 by nkochar@mozilla.com
*2020-10-23T01:32:31Z*

Looks like kmag's response is in comment 6 so canceling the NI.

---

## Comment 9 by choller@mozilla.com
*2020-10-23T07:09:36Z*

(In reply to Alexis Beingessner [:Gankra] from comment #7)

> Is it possible that this is another instance of https://github.com/google/sanitizers/issues/488 ? We've run into this with monitors before -- see Bug 1651770 for an example.

No, that bug requires both Mutexes to be taken on the same thread. Here, two different threads are involved, so it cannot be this particular problem.

---

## Comment 10 by choller@mozilla.com
*2020-10-23T07:15:14Z*

(In reply to Chris Peterson [:cpeterson] from comment #6)
> kmag talked with decoder about this bug. kmag doesn't think this lock inversion can cause a real deadlock, so we can suppress the warning.
> 
> P3

I don't remember talking about this and it would be best to document this in the bug. Also, given what we have learned in the last months about these types of issues, we should not suppress but fix this, even if we believe that it currently doesn't cause problems. For two reasons: 1) We have seen in other bugs, that our analysis for benign issues can easily be wrong and 2) Any kind of refactoring might change the conditions here and turn it into a deadlock after all.

Kris, I know you are quite busy, but if you find a spare minute, can you explain here why this isn't an issue right now and what it would take to fix? Also CCing Andrew in case he wants to take a look.

---

## Comment 11 by tcampbell@mozilla.com
*2020-12-10T23:54:23Z*

Created attachment 9192523
Bug 1608462 - Simplify locking for ScriptPreloader::MaybeFinishOffThreadDecode. r?kmag!,gankro!


Be consistent about always calling `MaybeFinishOffThreadDecode` without
holding the lock to simplify code. This lets us remove a TSAN deadlock
exception.

---

## Comment 12 by pulsebot@bmo.tld
*2020-12-14T15:38:10Z*

Pushed by tcampbell@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/99f2216bb7eb
Simplify locking for ScriptPreloader::MaybeFinishOffThreadDecode. r=kmag,Gankro,decoder

---

## Comment 13 by csabou@mozilla.com
*2020-12-15T09:34:29Z*

https://hg.mozilla.org/mozilla-central/rev/99f2216bb7eb

---

## Comment 14 by a.beingessner@gmail.com
*2021-02-03T17:45:10Z*

*** Bug 1637878 has been marked as a duplicate of this bug. ***

---

## Comment 15 by orangefactor@bots.tld
*2021-03-01T06:09:51Z*

1 failures in 4327 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* mozilla-esr78: 1

Platform and build breakdown:
* linux1804-64-tsan: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1608462&startday=2021-02-22&endday=2021-02-28&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2022-03-07T06:35:52Z*

5 failures in 3063 pushes (0.002 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 5

Platform and build breakdown:
* linux1804-64-tsan-qr: 5
  * opt: 5

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1608462&startday=2022-02-28&endday=2022-03-06&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2022-12-05T06:36:37Z*

1 failures in 3938 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform and build breakdown:
* linux1804-64-tsan-qr: 1
  * opt: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1608462&startday=2022-11-28&endday=2022-12-04&tree=all

---
