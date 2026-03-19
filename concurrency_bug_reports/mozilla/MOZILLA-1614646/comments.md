# Comments for MOZILLA-1614646

## Comment 0 by choller@mozilla.com
*2020-02-11T14:37:07Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 11c9c5ce3955.

Looks like we are racing on `mDBState`during initialization of the cookie service. It seems to me that this code is not meant to run in parallel.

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
*2020-02-11T14:37:08Z*

Created attachment 9125819
Detailed Crash Information

---

## Comment 2 by honzab.moz@firemni.cz
*2020-02-12T15:35:49Z*

The check at https://searchfox.org/mozilla-central/rev/7e92a667e3829831c31e8d46aefe7ef67ad5be1c/netwerk/cookie/nsCookieService.cpp#616-617 is not clear to me.  If the cookie service can get released on the main thread (only way to nullify mDBState is when nsCookieService is released (dtor) and from "profile-before-change" notification) then this whole code is wrong or the check is wrong, because there is a potential for a big race.

`nsCookieService::TryInitDB` doesn't seem to need mDBState (doesn't work with it), so the check seems redundant and should perhaps be removed, as https://searchfox.org/mozilla-central/rev/7e92a667e3829831c31e8d46aefe7ef67ad5be1c/netwerk/cookie/nsCookieService.cpp#1450 does its own non-null check back on the main thread.

Ehsan - what do you think?

---

## Comment 3 by ehsan.akhgari@gmail.com
*2020-02-14T17:01:31Z*

I think you're right, it looks to me that in order to fix this bug we should remove the check.

---

## Comment 4 by ehsan.akhgari@gmail.com
*2020-02-14T17:03:02Z*

Created attachment 9126769
Bug 1614646 - Fix a data race in the cookie service initialization code;

---

## Comment 5 by pulsebot@bmo.tld
*2020-02-18T18:23:34Z*

Pushed by eakhgari@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/d8168beb550a
Fix a data race in the cookie service initialization code; r=mayhemer

---

## Comment 6 by opoprus@mozilla.com
*2020-02-19T04:37:48Z*

https://hg.mozilla.org/mozilla-central/rev/d8168beb550a

---
