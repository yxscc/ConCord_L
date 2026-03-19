# Comments for MOZILLA-1133025

## Comment 0 by froydnj+bz@gmail.com
*2015-02-13T19:57:11Z*

Created attachment 8564314
js-vm-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

Looks like we can set JSRuntime::numExclusiveThreads on multiple threads...

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by continuation@gmail.com
*2015-02-13T20:55:56Z*

This looks related to parsing off the main thread.

---

## Comment 2 by kwright@mozilla.com
*2021-01-20T20:46:40Z*

`SetUsedByExclusiveThread` does not exist anymore, so this old bug is by extension fixed. If this still exists in some evolved form then it should have been detected in some other tsan bug.

---
