# Comments for MOZILLA-1141741

## Comment 0 by froydnj+bz@gmail.com
*2015-03-10T20:41:33Z*

Created attachment 8575544
dns-prefetch-race.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

Not much to say here, looks like a straightforward write-on-one-thread, read-on-another-thread race.  I guess more locking or atomics are the right things to do here?

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by daniel@haxx.se
*2015-03-11T13:08:02Z*

Created attachment 8575954
0001-Bug-1141741-make-mDisablePrefetch-assigns-atomic.patch

I propose simply putting the mDisablePrefetch assignments within the lock already used when it is assigned in other places in this code. See patch.

---

## Comment 2 by mcmanus@ducksong.com
*2015-03-11T14:48:50Z*

Comment on attachment 8575954
0001-Bug-1141741-make-mDisablePrefetch-assigns-atomic.patch

Review of attachment 8575954:
-----------------------------------------------------------------

thanks daniel

---

## Comment 3 by daniel@haxx.se
*2015-03-12T07:08:11Z*

The try-run seems fine, if we ignore the Mac OS X builds that seem to have gone completely crazy for no apparent reason caused by this patch:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=8cc11b54d8e0

---

## Comment 4 by Ms2ger@gmail.com
*2015-03-12T08:05:46Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2dca9b27c83a

---

## Comment 5 by ryanvm@gmail.com
*2015-03-12T22:18:44Z*

https://hg.mozilla.org/mozilla-central/rev/2dca9b27c83a

---
