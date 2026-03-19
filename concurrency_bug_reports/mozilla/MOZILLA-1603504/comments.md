# Comments for MOZILLA-1603504

## Comment 0 by choller@mozilla.com
*2019-12-12T17:54:38Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 6989fcd6bab3.

I saw this in tests and figured that this could be of interest to you, as we are reading with memcpy from a buffer while the main thread is writing into the same buffer.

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
*2019-12-12T17:54:40Z*

Created attachment 9115541
Detailed Crash Information

---

## Comment 2 by valentin.gosu@gmail.com
*2019-12-13T20:07:56Z*

Kershaw, can you take a look at this?

---

## Comment 3 by kershaw@mozilla.com
*2019-12-18T13:45:28Z*

Created attachment 9116678
Bug 1603504 - Use release_acquire in nsStringBuffer::IsReadonly for TSan build

---

## Comment 4 by pulsebot@bmo.tld
*2020-02-14T14:08:18Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b7672602baaa
Use release_acquire in nsStringBuffer::IsReadonly for TSan build r=froydnj

---

## Comment 5 by shindli@mozilla.com
*2020-02-15T09:58:45Z*

https://hg.mozilla.org/mozilla-central/rev/b7672602baaa

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2020-02-15T10:16:18Z*

Since the status are different for nightly and release, what's the status for beta?
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#missing_beta_status.py).

---
