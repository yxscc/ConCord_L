# Comments for MOZILLA-1133057

## Comment 0 by froydnj+bz@gmail.com
*2015-02-13T20:56:55Z*

Created attachment 8564336
media-load-monitor-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

Inlining has totally botched the responsible functions in the attachment; I believe the read is here:

http://mxr.mozilla.org/mozilla-central/source/dom/media/systemservices/LoadMonitor.cpp#620

and the write is here:

http://mxr.mozilla.org/mozilla-central/source/dom/media/systemservices/LoadMonitor.cpp#659

so we're touching mLoadNotificationCallback on multiple threads without locking.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by froydnj+bz@gmail.com
*2015-02-25T17:03:33Z*

bholley, want to take a look at this one, too? :)

---

## Comment 2 by bholley@mozilla.com
*2015-02-25T20:10:51Z*

This looks like webrtc stuff. Gian-Carlo, can you find an owner?

---
