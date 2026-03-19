# Comments for MOZILLA-1132212

## Comment 0 by froydnj+bz@gmail.com
*2015-02-11T22:06:18Z*

Created attachment 8563027
http-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by mcmanus@ducksong.com
*2015-02-12T19:31:04Z*

Thanks Nathan. I think I can figure this out - but if you have a cset for that build it would be helpful.. some line numbers have changed a bit I think.

---

## Comment 2 by mcmanus@ducksong.com
*2015-02-12T19:37:28Z*

never mind about the cset - its obvious what the cause is.. and its intentional (which makes it easy to identify at least!). Though based on this I'll look at changing it.

---

## Comment 3 by mcmanus@ducksong.com
*2015-02-12T20:04:32Z*

Created attachment 8563574
nshttptransction.cpp dont play with data race fire

---

## Comment 4 by mcmanus@ducksong.com
*2015-02-12T20:05:13Z*

steve, can you help with this review? Its changing code I'm pretty sure we cooked up together.

you'd have a try run if try wasn't CLOSED TREE :(

---

## Comment 5 by sjhworkman@gmail.com
*2015-02-13T00:03:39Z*

Comment on attachment 8563574
nshttptransction.cpp dont play with data race fire

Review of attachment 8563574:
-----------------------------------------------------------------

Ah, yes. Looks sane to me. r=me pending try :)

---

## Comment 6 by mcmanus@ducksong.com
*2015-02-13T22:20:53Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=7383619a2671

---

## Comment 7 by mcmanus@ducksong.com
*2015-02-14T00:25:55Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/216e9a560a66

---

## Comment 8 by cbook@mozilla.com
*2015-02-16T15:17:50Z*

https://hg.mozilla.org/mozilla-central/rev/216e9a560a66

---
