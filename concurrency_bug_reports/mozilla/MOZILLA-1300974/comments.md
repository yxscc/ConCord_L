# Comments for MOZILLA-1300974

## Comment 0 by mh+mozilla@glandium.org
*2016-09-07T04:34:49Z*



---

## Comment 1 by mh+mozilla@glandium.org
*2016-09-07T04:52:16Z*

Created attachment 8788752
Work around race condition leading to dead lock on fork when enabling LogAlloc

---

## Comment 2 by mh+mozilla@glandium.org
*2016-09-07T04:55:14Z*

Note, back when LogAlloc was written, this was less of a problem, because we weren't forking much. But now, with e10s, and the process forking to check GLX, this actually happens a lot more often. Often enough that you don't get a working browser most of the time when enabling LogAlloc without the patch.

---

## Comment 3 by n.nethercote@gmail.com
*2016-09-07T06:10:42Z*

Comment on attachment 8788752
Work around race condition leading to dead lock on fork when enabling LogAlloc

Review of attachment 8788752:
-----------------------------------------------------------------

Nit: it's "deadlock" rather than "dead lock".

::: memory/replace/logalloc/LogAlloc.cpp
@@ +95,5 @@
> +   *   - consequently, thread B holds our lock
> +   *   - thread B then proceeds to call the real allocator's malloc, and
> +   *     waits for the real allocator's lock, which thread A holds.
> +   *   - libc calls our prefork, so thread A waits for our lock, which
> +   *     thread B holds.

Nit: inconsistent use of '.' at end of list items.

---

## Comment 4 by pulsebot@bmo.tld
*2016-09-07T22:57:08Z*

Pushed by mh@glandium.org:
https://hg.mozilla.org/integration/mozilla-inbound/rev/f3aec6a56386
Work around race condition leading to deadlock on fork when enabling LogAlloc. r=njn

---

## Comment 5 by cbook@mozilla.com
*2016-09-08T10:09:46Z*

https://hg.mozilla.org/mozilla-central/rev/f3aec6a56386

---
