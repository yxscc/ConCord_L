# Comments for MOZILLA-1156891

## Comment 0 by froydnj+bz@gmail.com
*2015-04-21T18:32:21Z*

Created attachment 8595480
libstagefright-atomic-race.txt

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

The implementation of the stagefright::android_atomic_* functions is completely bogus, substituting operations on |volatile T*| for real atomic operations.  At least the source code owns up to this:

http://mxr.mozilla.org/mozilla-central/source/media/libstagefright/stubs/include/cutils/atomic.h#9

It looks like we import this from upstream?  Is there a good way to convince them to fix this?

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by jya-moz@avenard.org
*2015-04-21T21:59:23Z*

I can't think of a case where libstagefright would be used from two concurrent threads at once. 

We only use stagefright to read the metadata and this is always done on the media task queue

---

## Comment 2 by continuation@gmail.com
*2015-04-21T22:27:04Z*

ThreadSanitizer is a dynamic analysis, so this is in fact happening in some test case.  It looks like the writes are happening in threads named "Media P~back #4" and "Media P~back #3".

---

## Comment 3 by jya-moz@avenard.org
*2015-04-24T02:31:45Z*

Created attachment 8596989
Disable use of stagefright::String8::clear

Could have just removed all that code alltogether as we don't care about the creation date anyway.

---

## Comment 4 by pulsebot@bmo.tld
*2015-04-29T05:39:30Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/d83ea2eed9d8

---

## Comment 5 by jya-moz@avenard.org
*2015-04-29T05:41:43Z*

remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/d83ea2eed9d8

---

## Comment 6 by kwierso@gmail.com
*2015-04-29T23:53:38Z*

https://hg.mozilla.org/mozilla-central/rev/d83ea2eed9d8

---
