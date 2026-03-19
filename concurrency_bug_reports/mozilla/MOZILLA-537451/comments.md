# Comments for MOZILLA-537451

## Comment 0 by kazuki.ohta@gmail.com
*2010-01-01T16:52:24Z*

User-Agent:       Mozilla/5.0 (Macintosh; U; Intel Mac OS X 10.6; ja-JP-mac; rv:1.9.1.6) Gecko/20091201 Firefox/3.5.6
Build Identifier: 

Hi, I read the source code of jemalloc, and found the deadlock condition although it's very rare.

Current jemalloc code calls pthread_atfork() like this.

  pthread_atfork(_malloc_prefork, _malloc_postfork, _malloc_postfork);

And the actual prefork() & postfork() function is like this.

void _malloc_prefork(void)
{
 	unsigned i;
        /* Acquire all mutexes in a safe order. */
        malloc_spin_lock(&arenas_lock);
	for (i = 0; i < narenas; i++) {
                if (arenas[i] != NULL)
                        malloc_spin_lock(&arenas[i]->lock);
        }
        malloc_spin_unlock(&arenas_lock);
        malloc_mutex_lock(&base_mtx);
	malloc_mutex_lock(&huge_mtx);
}
void _malloc_postfork(void)
{
        unsigned i;
	/* Release all mutexes, now that fork() has completed. */
	malloc_mutex_unlock(&huge_mtx);
	malloc_mutex_unlock(&base_mtx);
	malloc_spin_lock(&arenas_lock);
        for (i = 0; i < narenas; i++) {
                if (arenas[i] != NULL)
                        malloc_spin_unlock(&arenas[i]->lock);
        }
        malloc_spin_unlock(&arenas_lock);
}

The problem is, "unlocking arenas_lock" in prefork().
When prefork function is called, the another thread can run.
Therefore, there's a following deadlock scenario.

(1) prefork() unlocks arenas_lock
(2) another thread acquires arenas_lock before finish executing the prefork()
(3) prefork() finishes
(4) the child process tries to acquire arenas_lock at postfork() and the deadlock occurs.

To solve this problem, the following patch is needed.

diff -r 3e80559aea9e memory/jemalloc/jemalloc.c
--- a/memory/jemalloc/jemalloc.c	Fri Jan 01 23:00:18 2010 +0900
+++ b/memory/jemalloc/jemalloc.c	Sat Jan 02 01:48:42 2010 +0900
@@ -6208,7 +6208,6 @@
 		if (arenas[i] != NULL)
 			malloc_spin_lock(&arenas[i]->lock);
 	}
-	malloc_spin_unlock(&arenas_lock);
 
 	malloc_mutex_lock(&base_mtx);
 
@@ -6226,7 +6225,6 @@
 
 	malloc_mutex_unlock(&base_mtx);
 
-	malloc_spin_lock(&arenas_lock);
 	for (i = 0; i < narenas; i++) {
 		if (arenas[i] != NULL)
 			malloc_spin_unlock(&arenas[i]->lock);


Reproducible: Didn't try

---

## Comment 1 by karlt@mozbugz.karlt.net
*2010-12-07T05:32:01Z*

Thanks.

I have seen something similar with libflashplayer.so calling g_spawn_sync (which forks) from two different threads.

One thread was waiting on malloc_spin_lock(&arenas_lock) in _malloc_postfork,
while another was waiting on malloc_spin_lock(&arenas[i]->lock) in _malloc_prefork.

---

## Comment 2 by kazuki.ohta@gmail.com
*2010-12-07T23:27:30Z*

Thanks for your comment. The current jemalloc code could cause the deadlock described above. Hope my patch will be included in trunk.

Actually I'm now using jemalloc in an external project, and contains my fix. For 1 year, there's no problem for fork()ing.

---

## Comment 3 by karlt@mozbugz.karlt.net
*2010-12-08T02:24:33Z*

Created attachment 496047
patch from comment 0

_malloc_prefork and _malloc_postfork compete for arenas_lock/arenas[i]->lock

This looks good to me and matches upstream
http://canonware.com/cgi-bin/gitweb.cgi?p=jemalloc.git;a=blob;f=jemalloc/src/jemalloc.c;h=2aebc51dd19d791f66e35053fa291d51fd9cd4e1#l1708

---

## Comment 4 by karlt@mozbugz.karlt.net
*2010-12-08T02:37:32Z*

Comment on attachment 496047
patch from comment 0

Requesting approval2.0.
Although this is a rare hang and probably near impossible to reproduce, the code is definitely wrong, and the hang does happen and could be happening more frequently in 2.0 since the plugin container now uses jemalloc (bug 556198).

---

## Comment 5 by benjamin@smedbergs.us
*2011-01-03T22:26:44Z*

Did you check with jasone about this change?

---

## Comment 6 by jasone@canonware.com
*2011-01-03T23:07:09Z*

The change looks correct to me.

---

## Comment 7 by karlt@mozbugz.karlt.net
*2011-01-05T23:45:14Z*

Passed tryserver.

---

## Comment 8 by ehsan.akhgari@gmail.com
*2011-01-17T17:36:06Z*

Bug 437451 has landed the exact same patch, so I assume this is a dupe of it.

*** This bug has been marked as a duplicate of bug 437451 ***

---

## Comment 9 by ssitter@gmail.com
*2011-01-17T17:43:13Z*

Got the wrong bug? Bug 437451 doesn't seem related at all.

---

## Comment 10 by karlt@mozbugz.karlt.net
*2011-01-17T19:29:15Z*

(This patch landed with the wrong bug number.)

http://hg.mozilla.org/mozilla-central/rev/3f8ae66d0015

---

## Comment 11 by kazuki.ohta@gmail.com
*2011-03-07T18:34:23Z*

This bug is not fixed yet, right?

---

## Comment 12 by josh@joshmatthews.net
*2011-03-07T18:38:00Z*

The attached patch was pushed, as comment 10 shows.  I see no reason why this wouldn't be fixed.

---
