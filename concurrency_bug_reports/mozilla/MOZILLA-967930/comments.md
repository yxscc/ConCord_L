# Comments for MOZILLA-967930

## Comment 0 by choller@mozilla.com
*2014-02-05T00:30:08Z*

Created attachment 8370442
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision 44ba69cacd7e) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by jdemooij@mozilla.com
*2014-02-05T10:12:17Z*

This looks like a PJS race.

---

## Comment 2 by shu@rfrn.org
*2014-02-07T01:46:44Z*

Created attachment 8371997
Move AutoFlushCache instances in parallel ICs under lock.

---

## Comment 3 by efaustbmo@gmail.com
*2014-02-07T03:13:57Z*

Comment on attachment 8371997
Move AutoFlushCache instances in parallel ICs under lock.

Review of attachment 8371997:
-----------------------------------------------------------------

OK, so the changes made by this patch are fine, r=me, but I'm desperately curious why each of those locked sections has an |if (cache.canAttachStub())| after a previous |if (!cache.canAttachStub() return true;|. That seems a little strange.

---

## Comment 4 by shu@rfrn.org
*2014-02-07T08:09:59Z*

(In reply to Eric Faust [:efaust] from comment #3)
> Comment on attachment 8371997
> Move AutoFlushCache instances in parallel ICs under lock.
> 
> Review of attachment 8371997:
> -----------------------------------------------------------------
> 
> OK, so the changes made by this patch are fine, r=me, but I'm desperately
> curious why each of those locked sections has an |if
> (cache.canAttachStub())| after a previous |if (!cache.canAttachStub() return
> true;|. That seems a little strange.

Because this is multithreaded code. :)

Before entering the critical (locked) section, we know that the cache can attach a stub, but another thread might have attached stubs in the meantime. We can have an interleaving like:

       T1                          |           T2
-----------------------------------+-------------------------------
 cache.canAttachStub() == true     |  cache.canAttachStub() == true
 acquires lock                     |
 attaches stub                     |
 releases lock                     |
                                   |  acquires lock
                                   |  cache.canAttachStub() == false

---

## Comment 5 by shu@rfrn.org
*2014-02-08T01:40:43Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/479ce9c26b7e

---

## Comment 6 by philringnalda@gmail.com
*2014-02-09T03:27:54Z*

https://hg.mozilla.org/mozilla-central/rev/479ce9c26b7e

---
