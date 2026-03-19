# Comments for MOZILLA-1157382

## Comment 0 by froydnj+bz@gmail.com
*2015-04-22T18:28:23Z*

Created attachment 8596094
unmarkall-race.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

This race happens because we're touching an arena's bitmap on multiple threads without locking.  I think this is similar to bug 1120579, and bug 1120579 comment 2 contains pertinent information.  Would still be good to figure out some way to convince TSan that we know what we're doing *if* there's not an actual race here.

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by jcoppeard@mozilla.com
*2015-05-06T17:39:23Z*

Created attachment 8602216
bug1157382-cell-marked-gray-race

The race is between unmarkAll() and a worker getting the grey mark state on a jsid, so I'm guess this is because the worker is looking at an atom that's on a different runtime.

Here's a patch to check for this in GCThingIsMarkedGray().

---

## Comment 2 by terrence.d.cole@gmail.com
*2015-05-06T18:27:21Z*

Comment on attachment 8602216
bug1157382-cell-marked-gray-race

Review of attachment 8602216:
-----------------------------------------------------------------

Good find!

---

## Comment 3 by continuation@gmail.com
*2015-05-06T19:34:39Z*

FWIW, strings should never be marked gray.  Though I'm not sure how much we enforce that.

---

## Comment 4 by continuation@gmail.com
*2015-05-06T19:59:47Z*

(In reply to Andrew McCreight [:mccr8] from comment #3)
> FWIW, strings should never be marked gray.  Though I'm not sure how much we
> enforce that.

That said, at a glance this method is only called by CC tracing goop, so nothing particularly performance sensitive.

---

## Comment 5 by pulsebot@bmo.tld
*2015-05-07T09:16:05Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/f15de6365040

---

## Comment 6 by kwierso@gmail.com
*2015-05-07T22:16:18Z*

https://hg.mozilla.org/mozilla-central/rev/f15de6365040

---
