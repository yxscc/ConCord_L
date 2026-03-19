# Comments for MOZILLA-1614697

## Comment 0 by choller@mozilla.com
*2020-02-11T16:28:31Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 11c9c5ce3955.

At first glance this looks like a read/write race on different parts of the `nsHttpChannel` bitfield. If this is a guaranteed read/write race, then this is likely benign and we can suppress it. However, I would like someone from the Necko team to take a look at this and confirm that this cannot cause a write/write race instead. 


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
*2020-02-11T16:28:33Z*

Created attachment 9125853
Detailed Crash Information

---

## Comment 2 by honzab.moz@firemni.cz
*2020-02-12T18:47:37Z*

This is not a write/write race, no.  We only read the flags on the background thread, writing happens only on the main thread.  Is this enough to do the suppression?

---

## Comment 3 by choller@mozilla.com
*2020-02-12T18:56:01Z*

Yes, I will add the suppressions for both stacks :)

---

## Comment 4 by honzab.moz@firemni.cz
*2020-02-13T15:14:13Z*

See comment 3

---

## Comment 5 by choller@mozilla.com
*2020-02-13T15:18:00Z*

I included this change in bug 1612711.

---

## Comment 6 by a.beingessner@gmail.com
*2020-12-03T21:58:12Z*

Reopening as this is the bug listed in the supression list for the nsHttpChannel issues, which I was additionally addressing in Bug 1670982. I had to separate out the nsHttpChannel work because new issues rooted in HttpBaseChannel popped up, and changing that requires more work.

---

## Comment 7 by a.beingessner@gmail.com
*2020-12-03T21:58:51Z*

This patch has the first half of the work https://phabricator.services.mozilla.com/D93418

---

## Comment 8 by a.beingessner@gmail.com
*2020-12-10T04:59:44Z*

Created attachment 9192323
Bug 1614697 - Make HttpBaseChannel and its children use MOZ_ATOMIC_BITFIELDS. r?valentin

---

## Comment 9 by a.beingessner@gmail.com
*2020-12-10T05:12:59Z*

Created attachment 9192324
Bug 1614697 - Remove supression for fixed issue. r?decoder



Depends on D99306

---

## Comment 10 by pulsebot@bmo.tld
*2020-12-14T17:42:01Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/6c73f0d5c424
Make HttpBaseChannel and its children use MOZ_ATOMIC_BITFIELDS. r=valentin,necko-reviewers
https://hg.mozilla.org/integration/autoland/rev/898904793b30
Remove supression for fixed issue. r=decoder

---

## Comment 11 by csabou@mozilla.com
*2020-12-15T09:34:33Z*

https://hg.mozilla.org/mozilla-central/rev/6c73f0d5c424
https://hg.mozilla.org/mozilla-central/rev/898904793b30

---

## Comment 12 by kwright@mozilla.com
*2021-01-28T15:29:11Z*

*** Bug 1588827 has been marked as a duplicate of this bug. ***

---
