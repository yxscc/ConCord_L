# Comments for MOZILLA-1132171

## Comment 0 by froydnj+bz@gmail.com
*2015-02-11T20:08:39Z*

Created attachment 8562977
js-gc-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

This seems like one of those cases where TSan's dynamic happens-before/after annotations might come in handy?

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by continuation@gmail.com
*2015-02-13T20:59:50Z*

Sounds like a regression from compacting GC.

---

## Comment 2 by jcoppeard@mozilla.com
*2015-02-16T15:06:49Z*

It seems there is still a race condition updating copy-on-write arrays post compacting after bug 1105232.

The problem here is that elements pointer is always updated in JSObject::fixupAfterMovingGC() even for objects which own their elements which have already had this updated if necessary in RelocateCell().  Since this pointer can be read by another unsynchronised thread this is reported by TSAN as a data race.

---

## Comment 3 by jcoppeard@mozilla.com
*2015-02-16T15:15:29Z*

Created attachment 8565051
bug1132171-tsan-cow-update

The patch tidies up the COW fixup and hopefully makes it clearer what's happening.  

I think this should fix the race, although I don't know how to run TSAN to check.

We now fix up element and owner pointers for objects which own COW elements in RelocateCell(), and element pointers for objects with COW elements owned by another object in JSObject::fixupAfterMovingGC().  This gets rid of the unnecessary update of the elements pointer for objects which own COW elements in the latter method.

---

## Comment 4 by jcoppeard@mozilla.com
*2015-02-17T12:22:22Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a9af12923b89

---

## Comment 5 by ryanvm@gmail.com
*2015-02-17T20:20:25Z*

https://hg.mozilla.org/mozilla-central/rev/a9af12923b89

---
