# Comments for MOZILLA-1157322

## Comment 0 by froydnj+bz@gmail.com
*2015-04-22T16:33:59Z*

Created attachment 8596035
cache-ondispatchedevent-race.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

This is similar to bug 1122070: we're writing a variable with a monitor held, and reading it without the monitor held.  I assume this is done for speed reasons, but TSan finds it sketchy.  I guess we could make the mHasXPCOMEvents a relaxed atomic to reassure TSan that things are OK?

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by michal.novotny@gmail.com
*2015-05-26T00:51:50Z*

Created attachment 8610293
fix

---

## Comment 2 by pulsebot@bmo.tld
*2015-06-01T13:59:49Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/641e674862f2

---

## Comment 3 by cbook@mozilla.com
*2015-06-02T11:16:19Z*

https://hg.mozilla.org/mozilla-central/rev/641e674862f2

---
