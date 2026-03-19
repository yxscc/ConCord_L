# Comments for MOZILLA-1153394

## Comment 0 by froydnj+bz@gmail.com
*2015-04-10T19:49:55Z*

Created attachment 8591017
dom-ipc-hangmonitor.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

This race looks like we're relying on a variable getting set on one thread and being able to be read in another.  Turning this variable into an Atomic<> is probably the right thing to do.

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by froydnj+bz@gmail.com
*2015-09-11T15:26:59Z*

Created attachment 8659965
make HangMonitorChild::sInstance an atomic variable

The atomic-ness here should not be significant performance concern--it looks
like we're not accessing this variable in hot paths.

---

## Comment 2 by bill.mccloskey@gmail.com
*2015-09-11T23:28:20Z*

Comment on attachment 8659965
make HangMonitorChild::sInstance an atomic variable

Review of attachment 8659965:
-----------------------------------------------------------------

Thanks Nathan.

---

## Comment 3 by pulsebot@bmo.tld
*2015-09-14T15:18:00Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/c425e00cb6c5

---

## Comment 4 by kwierso@gmail.com
*2015-09-15T00:17:16Z*

https://hg.mozilla.org/mozilla-central/rev/c425e00cb6c5

---
