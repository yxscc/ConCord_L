# Comments for MOZILLA-1159280

## Comment 0 by froydnj+bz@gmail.com
*2015-04-28T15:22:45Z*

Created attachment 8598700
websocket-race.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

The specific fields getting read/written here are bitfields in WebSocketChannel.  I presume what the compiler is doing is grabbing all the bitfields at once with a 16-bit read, and then twiddling the particular bit of interest, hence the bitfields involved in the read/write are different.

I am a little surprised that TSan reports no mutexes held during either the read or write side of these bitfields.

Jason, can you find someone to look at this bug?

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by mcmanus@ducksong.com
*2015-04-29T23:42:17Z*

michal seems to be taking on ws maint.. ni?

---

## Comment 2 by jduell.mcbugs@gmail.com
*2015-05-05T16:57:49Z*

Michal is taking this.

Note that I'd be fine with splitting out all of these bitfields into separate variables as needed here (and it would probably be best to be conservative and default to that, and only combine vars into bitfields when we've audited the code to know that it's safe.)

---

## Comment 3 by michal.novotny@gmail.com
*2015-05-22T14:13:33Z*

Created attachment 8609369
patch v1

Only few variables from the bitfield are accessed on a single thread. I've kept those as bitfield. The rest I made atomic. I'm not sure that it is enough to synchronize them separately, but I didn't find any exact scenario where it could be a problem.

---

## Comment 4 by mcmanus@ducksong.com
*2015-05-22T15:12:55Z*

Comment on attachment 8609369
patch v1

Review of attachment 8609369:
-----------------------------------------------------------------

thanks

---

## Comment 5 by pulsebot@bmo.tld
*2015-05-23T08:07:56Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/0be288d81a00

---

## Comment 6 by philringnalda@gmail.com
*2015-05-24T19:16:18Z*

https://hg.mozilla.org/mozilla-central/rev/0be288d81a00

---
