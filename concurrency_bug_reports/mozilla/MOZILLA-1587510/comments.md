# Comments for MOZILLA-1587510

## Comment 0 by choller@mozilla.com
*2019-10-09T16:37:13Z*

Created attachment 9099935
tsan-log-035f52aed442-sSingleton.txt

See attachment for more information. It looks like we are racing on a `StaticPtr` here during startup.


General information about TSan, data races, etc:

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then a compile-time or runtime suppression needs to be added.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by a.beingessner@gmail.com
*2020-10-20T17:34:07Z*

Created attachment 9182682
Bug 1587510 - Remove supression for seemingly fixed issue. r?decoder


Doesn't show up in a try run anymore.

Depends on D94143

---

## Comment 2 by continuation@gmail.com
*2020-10-20T21:08:34Z*

It looks like SystemGroup was removed in bug 1620594.

---

## Comment 3 by pulsebot@bmo.tld
*2020-10-21T17:07:45Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/e7663e6e9cd0
Remove supression for seemingly fixed issue. r=decoder

---

## Comment 4 by apavel@mozilla.com
*2020-10-22T15:01:28Z*

https://hg.mozilla.org/mozilla-central/rev/e7663e6e9cd0

---
