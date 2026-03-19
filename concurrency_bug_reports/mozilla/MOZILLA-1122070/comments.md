# Comments for MOZILLA-1122070

## Comment 0 by froydnj+bz@gmail.com
*2015-01-15T17:03:55Z*

Created attachment 8549706
netwerk-cache-dispatch-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by michal.novotny@gmail.com
*2015-05-26T00:51:04Z*

Created attachment 8610291
fix

---

## Comment 2 by honzab.moz@firemni.cz
*2015-05-27T18:54:56Z*

Comment on attachment 8610291
fix

Review of attachment 8610291:
-----------------------------------------------------------------

Thanks.

---

## Comment 3 by pulsebot@bmo.tld
*2015-06-01T13:37:44Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/33435f6629bf

---

## Comment 4 by cbook@mozilla.com
*2015-06-02T11:16:25Z*

https://hg.mozilla.org/mozilla-central/rev/33435f6629bf

---
