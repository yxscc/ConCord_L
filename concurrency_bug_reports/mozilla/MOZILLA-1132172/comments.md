# Comments for MOZILLA-1132172

## Comment 0 by froydnj+bz@gmail.com
*2015-02-11T20:12:25Z*

Created attachment 8562979
netwerk-cache-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by honzab.moz@firemni.cz
*2015-03-25T21:55:36Z*

Created attachment 8583371
v1

Simply post the new frecency value as an argument.  Done.

---

## Comment 2 by ryanvm@gmail.com
*2015-03-26T19:30:34Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/9369346e7e4a

---

## Comment 3 by ryanvm@gmail.com
*2015-03-27T16:30:05Z*

https://hg.mozilla.org/mozilla-central/rev/9369346e7e4a

---
