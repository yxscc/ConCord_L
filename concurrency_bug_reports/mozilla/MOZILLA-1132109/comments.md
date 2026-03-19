# Comments for MOZILLA-1132109

## Comment 0 by froydnj+bz@gmail.com
*2015-02-11T17:25:25Z*

Created attachment 8562876
netwerk-cache-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

I don't know why TSan thinks this race is in operator->; it's pretty clearly in SetExpirationTime.  Maybe the debug information is poor.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by honzab.moz@firemni.cz
*2015-02-11T17:46:40Z*

Atomic<relaxed>

->me

---

## Comment 2 by honzab.moz@firemni.cz
*2015-02-11T19:29:23Z*

Created attachment 8562948
v1

---

## Comment 3 by honzab.moz@firemni.cz
*2015-02-13T15:59:24Z*

Created attachment 8564181
v1 (ci msg)

---

## Comment 4 by honzab.moz@firemni.cz
*2015-02-13T15:59:39Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=c34ac09f8042

---

## Comment 5 by ryanvm@gmail.com
*2015-02-13T19:11:06Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/db8257416bff

---

## Comment 6 by cbook@mozilla.com
*2015-02-16T15:18:59Z*

https://hg.mozilla.org/mozilla-central/rev/db8257416bff

---
