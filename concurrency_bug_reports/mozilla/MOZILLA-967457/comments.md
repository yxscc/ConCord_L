# Comments for MOZILLA-967457

## Comment 0 by choller@mozilla.com
*2014-02-04T12:52:45Z*

Created attachment 8370001
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision tsan-trace1.txt) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by choller@mozilla.com
*2014-02-04T12:58:11Z*

m-c revision for the trace is 44ba69cacd7e, my script messed that up somehow.

---

## Comment 2 by jdemooij@mozilla.com
*2014-02-04T14:30:16Z*

Created attachment 8370041
Patch

The problem is here:

    if (bytecodeMap[*hint + 1] == offset && (*hint + 1) < script->nTypeSets()) {

When this runs off-thread, bytecodeMap[*hint + 1] can read the hint field that's stored at the end of the bytecodeMap and used by the main thread. It's not a real bug because (*hint + 1) < script->nTypeSets() will always be false in this case.

This patch just swaps the LHS and RHS of the && expression to fix the TSan failure.

---

## Comment 3 by jdemooij@mozilla.com
*2014-02-05T11:05:35Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/335f59774b9f

---

## Comment 4 by ryanvm@gmail.com
*2014-02-05T20:27:52Z*

https://hg.mozilla.org/mozilla-central/rev/335f59774b9f

---
