# Comments for MOZILLA-1291886

## Comment 0 by dkeeler@mozilla.com
*2016-08-03T21:16:59Z*

We have some code that queries nsNSSComponent for some information (e.g. IsCertTestBuiltInRoot, IsCertContentSigningRoot). Often the code that is calling those functions will be holding an nsNSSShutDownPreventionLock (so we have the lock ordering nsNSSShutDownPreventionLock -> nsNSSComponent::mutex). When the platform is shutting down, it notifies nsNSSComponent of the topic "profile-before-change", whereupon ShutdownNSS will generally be called, which acquires nsNSSComponent::mutex and then calls evaporateAllNSSResources, which calls restrictActivityToCurrentThread which is equivalent to having an nsNSSShutDownPreventionLock (it's not exactly a lock - the real lock is nsNSSActivityState::mNSSActivityStateLock, but it has the same result). In that case the lock ordering is nsNSSComponent::mutex -> nsNSSShutDownPreventionLock, which causes a deadlock.

---

## Comment 1 by dkeeler@mozilla.com
*2017-06-12T18:06:16Z*

Created attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

Some of the locking in nsNSSComponent was inconsistent and/or just wrong. This
clarifies what is protected by the lock and makes sure it is consistently
acquired when those resources are accessed.
This should also address potential deadlocks when other code would attempt to
acquire nsNSSComponent resources during shutdown.
This patch also removes some items in nsNSSComponent that are no longer
relevant.

Review commit: https://reviewboard.mozilla.org/r/148120/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/148120/

---

## Comment 2 by jc@insufficient.coffee
*2017-06-13T13:12:09Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

https://reviewboard.mozilla.org/r/148120/#review152872

Please take a look at the comments - you also may want to try running this code through TSan to see if it picks up anything worth pursuing.

::: security/manager/ssl/nsNSSComponent.cpp:293
(Diff revision 1)
>  
>  #ifndef MOZ_NO_SMART_CARDS
>  void
>  nsNSSComponent::LaunchSmartCardThreads()
>  {
> -  nsNSSShutDownPreventionLock locker;
> +  AutoSECMODListReadLock lock;

Since the safety of this method depends on it being only called on the main thread, we should assert that here, like you do for `mInstanceCount`.

::: security/manager/ssl/nsNSSComponent.cpp:1970
(Diff revision 1)
> -      MOZ_LOG(gPIPNSSLog, LogLevel::Error, ("failed to evaporate resources"));
> +    MOZ_LOG(gPIPNSSLog, LogLevel::Error, ("failed to evaporate resources"));
> -      return;
> +    return;
> -    }
> +  }
> +
> +  {
> +    MutexAutoLock lock(mMutex);

It makes me nervous to unlock and then re-lock `mMutex` here. We're mid-stream, do we really want to have the possibility of having someone else acquire `mMutex` between setting `mNSSInitialized = false` and releasing `mDefaultCertVerifier`? That could be an awkward intermediate state.

I don't see where `evaporateAllNSSResourcesAndShutDown` or the other functions between these locks should require the lock not be held, or any scenarios where we might want to permit this thread's execution to halt while more nsNSSComponent work proceeds - what brought you to do it this way?

::: security/manager/ssl/nsNSSComponent.cpp:2207
(Diff revision 1)
>    RefPtr<nsNSSCertificate> nsc = nsNSSCertificate::Create(cert);
>    if (!nsc) {
>      MOZ_LOG(gPIPNSSLog, LogLevel::Debug, ("creating nsNSSCertificate failed"));
>      return NS_ERROR_FAILURE;
>    }
>    nsAutoString certHash;
>    nsresult rv = nsc->GetSha256Fingerprint(certHash);
>    if (NS_FAILED(rv)) {
>      MOZ_LOG(gPIPNSSLog, LogLevel::Debug, ("getting cert fingerprint failed"));
>      return rv;
>    }
>  
> -  result = mContentSigningRootHash.Equals(certHash);
> +  result = contentSigningRootHashCopy.Equals(certHash);

Not that this is bad, but wouldn't it be cleaner to do the `GetSha256Fingerprint` before touching `mContentSigningRootHash`? The constraint is to not acquire {mMutex, nsNSSShutDownPreventionLock}, but the other order is OK, right?

---

## Comment 3 by dkeeler@mozilla.com
*2017-06-13T23:31:24Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

https://reviewboard.mozilla.org/r/148120/#review152872

Thanks! It looks like I need to look at this a bit more.

> Since the safety of this method depends on it being only called on the main thread, we should assert that here, like you do for `mInstanceCount`.

Good call.

> It makes me nervous to unlock and then re-lock `mMutex` here. We're mid-stream, do we really want to have the possibility of having someone else acquire `mMutex` between setting `mNSSInitialized = false` and releasing `mDefaultCertVerifier`? That could be an awkward intermediate state.
> 
> I don't see where `evaporateAllNSSResourcesAndShutDown` or the other functions between these locks should require the lock not be held, or any scenarios where we might want to permit this thread's execution to halt while more nsNSSComponent work proceeds - what brought you to do it this way?

Yeah, I think you might be right here. I basically did it this way because that's the order things already were in. evaporateAllNSSResourcesAndShutDown restricts NSS activity to the main thread, which is kind-of equivalent to creating an nsNSSShutDownPreventionLock (i.e. it blocks all other threads that try to create such a lock from proceeding). That's where we could get this sort of deadlock in the first place - another thread would create an nsNSSShutDownPreventionLock and then attempt to get e.g. the test root certificate hash (thus attempting to acquire nsNSScomponent's mutex). If we were shutting down, the main thread would acquire nsNSSComponent's mutex and then try to restrict NSS activity to the main thread. Since another thread had a shutdown prevention lock, the main thread couldn't succeed. Since the main thread held nsNSSComponent's mutex, it couldn't proceed, leading to some hungry philosophers.
In any case I'll look more closely at this and also run it through TSan.

> Not that this is bad, but wouldn't it be cleaner to do the `GetSha256Fingerprint` before touching `mContentSigningRootHash`? The constraint is to not acquire {mMutex, nsNSSShutDownPreventionLock}, but the other order is OK, right?

Yes, that would be much cleaner.

---

## Comment 4 by cykesiopka.bmo+mozbz@gmail.com
*2017-06-14T15:52:22Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

https://reviewboard.mozilla.org/r/148120/#review153510

I don't have anything extra to add.

---

## Comment 5 by dkeeler@mozilla.com
*2017-06-14T23:52:07Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/148120/diff/1-2/

---

## Comment 6 by dkeeler@mozilla.com
*2017-06-14T23:54:07Z*

TSan didn't flag anything, although I did find bug 1373068.

---

## Comment 7 by jc@insufficient.coffee
*2017-06-15T09:57:48Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

https://reviewboard.mozilla.org/r/148120/#review153882

::: security/manager/ssl/nsNSSComponent.cpp:1967
(Diff revisions 1 - 2)
> -  {
> +  // This is idempotent and can happen as a result of observing
> +  // profile-before-change and being called from nsNSSComponent's destructor.
> +  // We need to do this before other cleanup because we must avoid acquiring
> +  // mMutex and then preventing threads holding nsNSSShutDownPreventionLocks
> +  // from continuing (which is what evaporateAllNSSResourcesAndShutDown does).

Thanks for this explanation!

::: security/manager/ssl/nsNSSComponent.cpp:2208
(Diff revisions 1 - 2)
> -  result = testBuiltInRootHashCopy.Equals(certHash);
> +  MutexAutoLock lock(mMutex);
> +  MOZ_ASSERT(mNSSInitialized);
> +  if (mTestBuiltInRootHash.IsEmpty()) {
> +    return NS_OK;
> +  }

These are both much cleaner. Thank you.

---

## Comment 8 by cykesiopka.bmo+mozbz@gmail.com
*2017-06-16T16:19:47Z*

Comment on attachment 8876810
bug 1291886 - clarify/fix locking in nsNSSComponent

https://reviewboard.mozilla.org/r/148120/#review154552

Cool.

---

## Comment 9 by dkeeler@mozilla.com
*2017-06-19T16:31:01Z*

Thanks for the reviews. Here's try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=93f7298159bc

---

## Comment 10 by pulsebot@bmo.tld
*2017-06-19T16:32:33Z*

Pushed by dkeeler@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/def0cd765925
clarify/fix locking in nsNSSComponent r=Cykesiopka,jcj

---

## Comment 11 by cbook@mozilla.com
*2017-06-20T09:30:11Z*

https://hg.mozilla.org/mozilla-central/rev/def0cd765925

---
