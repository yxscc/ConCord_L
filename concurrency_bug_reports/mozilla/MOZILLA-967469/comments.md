# Comments for MOZILLA-967469

## Comment 0 by choller@mozilla.com
*2014-02-04T13:26:02Z*

Created attachment 8370013
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision 44ba69cacd7e) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by jdemooij@mozilla.com
*2014-02-04T15:43:54Z*

We should probably just make JSScript::useCount a mozilla::Atomic, like JSRuntime::interrupt etc. It's only used for compilation heuristics.

---

## Comment 2 by choller@mozilla.com
*2014-02-19T15:19:16Z*

This was fixed by the backout of bug 785905.

---
