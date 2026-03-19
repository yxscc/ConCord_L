# Comments for MOZILLA-1133024

## Comment 0 by froydnj+bz@gmail.com
*2015-02-13T19:55:23Z*

Created attachment 8564311
media-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

Looks like MediaEngineDefaultVideoSource::mState isn't being appropriately protected by mMonitor, comments in MediaEngineDefault.h to the contrary.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by mreavy-bug-cleanup@mozilla.bugs
*2017-09-14T00:12:06Z*

Mass change P4->P5 to align with new Mozilla triage process.

---

## Comment 2 by kwright@mozilla.com
*2021-01-26T20:21:32Z*

Looks like as of bug 1299515 this was fixed (no accesses into `mState` off of its owning thread).

---
