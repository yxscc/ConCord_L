# Comments for MOZILLA-680190

## Comment 0 by jimnchen+bmo@gmail.com
*2011-08-18T18:35:15Z*

The problem is Android didn't have pthread_atfork until 2.3, so we specifically don't call it. (http://mxr.mozilla.org/mozilla-central/source/memory/jemalloc/jemalloc.c#5577)

If another thread locks jemalloc during the IPC fork, the new child process will have jemalloc permanently locked. This is fine if we call exec immediately afterwards. However, before exec, we do stuff with file descriptors which involves stl containers that can potentially call jemalloc (http://mxr.mozilla.org/mozilla-central/source/ipc/chromium/src/base/process_util_linux.cc#56), thus causing a deadlock in the child process if all the conditions are met.

The symptom is a blank page when loading. The parent is probably still responsive, but the child is not. I've only seen it when running talos on a tegra. It's possible that one of the talos bug is caused by this (also I think up until now this bug has been overshadowed by bug 662936)

On a side note, mxr says we can call pthread_atlock in NSS too (http://mxr.mozilla.org/mozilla-central/source/security/nss/lib/softoken/pkcs11.c). But I don't know the effects of this.

---

## Comment 1 by jimnchen+bmo@gmail.com
*2011-08-18T18:42:12Z*

Created attachment 554161
Possible fix

This is one possible fix. It's pretty ugly though because it exposes two private functions from jemalloc.

---

## Comment 2 by cjones.bugs@gmail.com
*2011-08-18T18:52:39Z*

bionic strikes again!  Nice analysis, and boo on folks blindly #ifdef'ing stuff out.

I'm not sure even this hacky fix this right; it appears to me that the jemalloc mutexes aren't initialized to be reentrant on linux, so if fork() itself malloc's, then we'll deadlock there.  fork() is specified to be async-signal-safe, so theoretically we can assume fork() doesn't malloc, but this being bionic who knows.  Worth checking bionic, or implementing our own fork() ... not out of the question.

---

## Comment 3 by jimnchen+bmo@gmail.com
*2011-08-24T18:32:52Z*

(In reply to Chris Jones [:cjones] [:warhammer] from comment #2)
> bionic strikes again!  Nice analysis, and boo on folks blindly #ifdef'ing
> stuff out.
> 
> I'm not sure even this hacky fix this right; it appears to me that the
> jemalloc mutexes aren't initialized to be reentrant on linux, so if fork()
> itself malloc's, then we'll deadlock there.  fork() is specified to be
> async-signal-safe, so theoretically we can assume fork() doesn't malloc, but
> this being bionic who knows.  Worth checking bionic, or implementing our own
> fork() ... not out of the question.

I think we will be okay? If fork mallocs it will be using the bionic malloc, not jemalloc. It is kind of scary though. fork() is at http://android.git.kernel.org/?p=platform/bionic.git;a=blob_plain;f=libc/bionic/fork.c;hb=HEAD (the __bionic_atfork_ lines are added in 2.3 and don't do us any good)

jmaher is seeing this on talos now, so we should get this fixed soon.

---

## Comment 4 by cjones.bugs@gmail.com
*2011-08-24T20:57:42Z*

(In reply to Jim Chen [:jchen] (mobile intern :) from comment #3)
> (In reply to Chris Jones [:cjones] [:warhammer] from comment #2)
> > bionic strikes again!  Nice analysis, and boo on folks blindly #ifdef'ing
> > stuff out.
> > 
> > I'm not sure even this hacky fix this right; it appears to me that the
> > jemalloc mutexes aren't initialized to be reentrant on linux, so if fork()
> > itself malloc's, then we'll deadlock there.  fork() is specified to be
> > async-signal-safe, so theoretically we can assume fork() doesn't malloc, but
> > this being bionic who knows.  Worth checking bionic, or implementing our own
> > fork() ... not out of the question.
> 
> I think we will be okay? If fork mallocs it will be using the bionic malloc,
> not jemalloc.

As long as it only calls malloc() (or things that call malloc()) directly.

> It is kind of scary though. fork() is at
> http://android.git.kernel.org/?p=platform/bionic.git;a=blob_plain;f=libc/
> bionic/fork.c;hb=HEAD (the __bionic_atfork_ lines are added in 2.3 and don't
> do us any good)

Android's cpuacct_add() calls fopen, fclose, and fprintf(), none of which are async-signal-safe.  (Totally unnecessarily; could have equivalently used open/close/write.)  That means we really do have to guarantee that malloc() in bionic always resolves to bionic malloc().  If it doesn't, and resolves to jemalloc malloc(), then we *will* deadlock.  On the other hand, that's nice too, because we'll immediately know if we mess up.

> jmaher is seeing this on talos now, so we should get this fixed soon.

Want to keep driving this patch in?

---

## Comment 5 by jimnchen+bmo@gmail.com
*2011-08-24T21:49:49Z*

Comment on attachment 554161
Possible fix

(In reply to Chris Jones [:cjones] [:warhammer] from comment #4)
> (In reply to Jim Chen [:jchen] (mobile intern :) from comment #3)
> 
> > It is kind of scary though. fork() is at
> > http://android.git.kernel.org/?p=platform/bionic.git;a=blob_plain;f=libc/
> > bionic/fork.c;hb=HEAD (the __bionic_atfork_ lines are added in 2.3 and don't
> > do us any good)
> 
> Android's cpuacct_add() calls fopen, fclose, and fprintf(), none of which
> are async-signal-safe.  (Totally unnecessarily; could have equivalently used
> open/close/write.)  That means we really do have to guarantee that malloc()
> in bionic always resolves to bionic malloc().  If it doesn't, and resolves
> to jemalloc malloc(), then we *will* deadlock.  On the other hand, that's
> nice too, because we'll immediately know if we mess up.
> 
Good find. So far I've only seen bionic functions using bionic malloc. Hope it stays this way.

> > jmaher is seeing this on talos now, so we should get this fixed soon.
> 
> Want to keep driving this patch in?

Yeah, although a custom pthread_atfork() and fork() wrapper shouldn't be much work either. Asking for review, and feedback from Jason on exposing the jemalloc functions.

---

## Comment 6 by cjones.bugs@gmail.com
*2011-08-24T22:56:26Z*

Comment on attachment 554161
Possible fix

This is pretty horrible, but probably less work than trying to maintain our own fork() that integrates properly with bionic.  Three things

+#ifdef ANDROID
+  ::_malloc_prefork();
+#endif

(1) Add a comment explaining this hack here.

(2) These calls need to be conditional on MOZ_MEMORY.

(3) File a followup bug for removing this, after we only care about 2.3 and above.  (And 3.[N] and above, if the bug exists in earlier 3.x.)

---

## Comment 7 by jasone@canonware.com
*2011-08-25T04:19:40Z*

Comment on attachment 554161
Possible fix

Looks fine to me.

---

## Comment 8 by mh+mozilla@glandium.org
*2011-08-25T07:57:58Z*

Please leave the _malloc_* functions static on !android.

---

## Comment 9 by jimnchen+bmo@gmail.com
*2011-08-30T18:02:36Z*

Created attachment 556921
Temporary fix

Addressed comments from cjones and glandium. Carried over cjones' r+.

---

## Comment 10 by mbrubeck@limpet.net
*2011-08-31T00:14:13Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/157511556e27

---

## Comment 11 by mak@mozilla.com
*2011-08-31T09:14:20Z*

http://hg.mozilla.org/mozilla-central/rev/157511556e27

---
