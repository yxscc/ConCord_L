# Comments for MOZILLA-1204042

## Comment 0 by froydnj+bz@gmail.com
*2015-09-11T17:10:50Z*

Created attachment 8660000
TSan stack trace

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

We are reading mTelemetryEnabledPref from the socket thread and writing to it from the main thread when we get pref information.  There's no synchronization between the two.

I have a patch for this, it's pretty straightforward.

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by froydnj+bz@gmail.com
*2015-09-11T17:12:06Z*

Created attachment 8660001
make nsSocketTransportService::mTelemetryEnabledPref an atomic variable

This variable is written on the main thread (where we can access prefs),
but read on the socket thread on every poll iteration to decide whether
we should record telemetry information.  Making it atomic communicates
our intent to read/write the value on multiple threads without any
locking.  Using relaxed memory consistency is just as efficient as what
we have today, and it does not seem terribly crucial whether the *very
next* poll iteration records telemetry once the pref is updated, or
whether we can eventually get the correct value on the socket thread.

---

## Comment 2 by mcmanus@ducksong.com
*2015-09-14T13:24:18Z*

Comment on attachment 8660001
make nsSocketTransportService::mTelemetryEnabledPref an atomic variable

Review of attachment 8660001:
-----------------------------------------------------------------

relaxed reflects the intention of this (no lock, can lag) exactly - thanks.

---

## Comment 3 by pulsebot@bmo.tld
*2015-09-14T13:34:00Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/c3b4f091efae

---

## Comment 4 by kwierso@gmail.com
*2015-09-15T00:17:33Z*

https://hg.mozilla.org/mozilla-central/rev/c3b4f091efae

---
