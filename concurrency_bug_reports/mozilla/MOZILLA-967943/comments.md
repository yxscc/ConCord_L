# Comments for MOZILLA-967943

## Comment 0 by choller@mozilla.com
*2014-02-05T00:41:01Z*

Created attachment 8370454
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision 44ba69cacd7e) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by terrence.d.cole@gmail.com
*2015-08-04T06:03:51Z*

I don't see a reference to setParallelIonScript currently: was it a PJS thing?

---

## Comment 2 by lhansen@mozilla.com
*2015-08-04T06:53:49Z*

Terrence: I believe so.

---

## Comment 3 by terrence.d.cole@gmail.com
*2015-08-04T06:57:36Z*

Fixed by removal of PJS.

---
