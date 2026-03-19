# Comments for MOZILLA-1087245

## Comment 0 by mh+mozilla@glandium.org
*2014-10-22T10:08:15Z*

Created attachment 8509367
PoC

In bug 1083686, I'm adding a tool that logs memory allocations to a file/file descriptor. This uses write(), which, under the hood, uses WriteFile, which is diverted by PoisonIOInterposer. In the code path of that replacement function, IsDebugFile is called, in which a DebugFilesAutoLock is used. DebugFilesAutoLock uses a PR_Lock, and PR_NewLock calls... calloc. So here I am, in the allocator, recording an allocation, writing it to a file, and that very call to write() ends up in the allocator, which records the allocation, calling write(), which ends up in the allocator, etc. until the stack blows up.

I think the sensible way to work around this is to not use PR_Locks here. base/lock.h from ipc/chromium has a sensible, cross-platform, and non-memory-allocating lock facility. I have a PoC patch that works, but doesn't clean up the things that are made obsolete by using base/lock.h.

This however unveils another (less critical) problem with the PoisonIOInterposer at shutdown. I'll file a separate bug tomorrow.

---

## Comment 1 by bent.mozilla@gmail.com
*2014-10-22T15:58:43Z*

(In reply to Mike Hommey [:glandium] from comment #0)
> base/lock.h from ipc/chromium

Please no. We're itching to remove those someday.

---

## Comment 2 by bent.mozilla@gmail.com
*2014-10-22T16:07:51Z*

Are we on high enough compiler versions everywhere to use std::mutex/std::lock_guard yet?

---

## Comment 3 by mh+mozilla@glandium.org
*2014-10-22T23:02:11Z*

(In reply to ben turner [:bent] (use the needinfo? flag!) from comment #2)
> Are we on high enough compiler versions everywhere to use
> std::mutex/std::lock_guard yet?

It's not supported by stlport, which we're using on Android/B2G.

---

## Comment 4 by mh+mozilla@glandium.org
*2014-10-29T13:41:56Z*

Created attachment 8513457
part 1 - Add a PR_Lock-free lock implementation to Mutex.h

Note I have a patch to switch OffTheBooksMutex to use this, but it blatantly fails to build anything because CondVars would need to get off NSPR as well, and I didn't feel like going all the way just to avoid IO poisoning allocating memory. (and I already spent too much time on windows.h fun)

---

## Comment 5 by mh+mozilla@glandium.org
*2014-10-29T13:43:01Z*

Created attachment 8513459
part 2 - Use the PR_Lock-free lock implementation in PoisonIOInterposerBase

---

## Comment 6 by mh+mozilla@glandium.org
*2014-10-29T13:48:20Z*

(In reply to Mike Hommey [:glandium] from comment #3)
> (In reply to ben turner [:bent] (use the needinfo? flag!) from comment #2)
> > Are we on high enough compiler versions everywhere to use
> > std::mutex/std::lock_guard yet?
> 
> It's not supported by stlport, which we're using on Android/B2G.

It's also new to MSVC 2012 (we still support 2010, although not for very long), and I bet the ABI is not stable in GCC's libstdc++.

---

## Comment 7 by mh+mozilla@glandium.org
*2014-10-29T23:17:54Z*

Comment on attachment 8513457
part 1 - Add a PR_Lock-free lock implementation to Mutex.h

Review of attachment 8513457:
-----------------------------------------------------------------

::: xpcom/glue/Mutex.h
@@ +138,5 @@
> +#endif
> +#ifdef XP_WIN
> +    LeaveCriticalSection(reinterpret_cast<_RTL_CRITICAL_SECTION*>(&mLock));
> +#else
> +    mozilla::DebugOnly<int> rv = pthread_mutex_lock(&mLock);

typo here, it should be pthread_mutex_unlock.

---

## Comment 8 by froydnj+bz@gmail.com
*2014-10-31T18:03:02Z*

Comment on attachment 8513457
part 1 - Add a PR_Lock-free lock implementation to Mutex.h

Review of attachment 8513457:
-----------------------------------------------------------------

I'm not overly thrilled about putting this here in its incomplete state, but the alternative of confining it all to PoisonIOInterposerBase.cpp and then having somebody move it back (and rediscover the pain of windows.h, etc.) just seemed like busy-work.

::: xpcom/glue/Mutex.h
@@ +35,4 @@
>  
>  #include "mozilla/BlockingResourceBase.h"
>  #include "mozilla/GuardObjects.h"
> +#include "mozilla/DebugOnly.h"

Alphabetical header includes, please.

@@ +62,5 @@
> +namespace detail {
> +
> +/**
> + * Core Lock implementation. This is meant to be the underlying type behind
> + * OffTheBooksMutex, but isn't at the moment because CondVars need rework too.

Can you add some commentary about why one would want to use this instead of the existing mutexes?  (Obviously, we want to eliminate the existing mutexes entirely if we have something like this, but that is a more involved project.)

Sort of on-topic here, but do PR_Locks and PR_Threads interact in any weird ways?

---

## Comment 9 by froydnj+bz@gmail.com
*2014-10-31T18:09:54Z*

Comment on attachment 8513459
part 2 - Use the PR_Lock-free lock implementation in PoisonIOInterposerBase

Review of attachment 8513459:
-----------------------------------------------------------------

::: xpcom/build/PoisonIOInterposerBase.cpp
@@ +34,2 @@
>  
> +detail::LockImpl sLock;

WDYT about using something like a StaticMutex-esque wrapper about LockImpl, so that we're not causing a static constructor here?

---

## Comment 10 by mh+mozilla@glandium.org
*2014-11-04T03:14:04Z*

(In reply to Nathan Froyd (:froydnj) from comment #8)
> Can you add some commentary about why one would want to use this instead of
> the existing mutexes?  (Obviously, we want to eliminate the existing mutexes
> entirely if we have something like this, but that is a more involved
> project.)

Well, my intent here was that nobody really should be using that class directly. PoisonIOInterposerBase is an exception because it's the main reason I'm coming up
with that code, which, on the long run, should be what backs Mutexes.

> Sort of on-topic here, but do PR_Locks and PR_Threads interact in any weird
> ways?

Not that I know of.

(In reply to Nathan Froyd (:froydnj) from comment #9)
> Comment on attachment 8513459
> part 2 - Use the PR_Lock-free lock implementation in PoisonIOInterposerBase
> 
> Review of attachment 8513459:
> -----------------------------------------------------------------
> 
> ::: xpcom/build/PoisonIOInterposerBase.cpp
> @@ +34,2 @@
> >  
> > +detail::LockImpl sLock;
> 
> WDYT about using something like a StaticMutex-esque wrapper about LockImpl,
> so that we're not causing a static constructor here?

StaticMutex uses new, that would defeat the whole point of the exercise. There /could/ be a mozilla::Maybe-esque wrapper, but is it worth the effort?

Random thought, now that I think about it, I should probably change the typedefs for OSLockType on windows to better enforce alignment (although in practice, x86 and x86-64 won't really care). What do you think?

---

## Comment 11 by froydnj+bz@gmail.com
*2014-11-04T23:59:42Z*

(In reply to Mike Hommey [:glandium] from comment #10)
> (In reply to Nathan Froyd (:froydnj) from comment #8)
> > Can you add some commentary about why one would want to use this instead of
> > the existing mutexes?  (Obviously, we want to eliminate the existing mutexes
> > entirely if we have something like this, but that is a more involved
> > project.)
> 
> Well, my intent here was that nobody really should be using that class
> directly. PoisonIOInterposerBase is an exception because it's the main
> reason I'm coming up
> with that code, which, on the long run, should be what backs Mutexes.

I hate to have code like this land without some commentary on why its there.  Sure, there's blame and stuff, but comments are helpful too.

> (In reply to Nathan Froyd (:froydnj) from comment #9)
> > WDYT about using something like a StaticMutex-esque wrapper about LockImpl,
> > so that we're not causing a static constructor here?
> 
> StaticMutex uses new, that would defeat the whole point of the exercise.
> There /could/ be a mozilla::Maybe-esque wrapper, but is it worth the effort?

Ah, I hadn't thought through |new|.  |Maybe| isn't worth it, I suspect.

> Random thought, now that I think about it, I should probably change the
> typedefs for OSLockType on windows to better enforce alignment (although in
> practice, x86 and x86-64 won't really care). What do you think?

Tossing MOZ_ALIGN or whatnot in there would be good.

---

## Comment 12 by mh+mozilla@glandium.org
*2014-11-05T04:24:34Z*

Created attachment 8517205
part 1 - Add a PR_Lock-free lock implementation to Mutex.h

---

## Comment 13 by mh+mozilla@glandium.org
*2014-11-06T14:18:25Z*

So, the reason for the failure on OSX debug builds and triggering bug 1094724 is that the destructor for LockImpl runs before some more calls to write(), and that makes pthread_mutex_lock fail because the lock was pthread_mutex_destroy'ed. Do we have a magic wrapper that makes destructors not called?

---

## Comment 14 by froydnj+bz@gmail.com
*2014-11-07T02:28:25Z*

(In reply to Mike Hommey [:glandium] from comment #13)
> So, the reason for the failure on OSX debug builds and triggering bug
> 1094724 is that the destructor for LockImpl runs before some more calls to
> write(), and that makes pthread_mutex_lock fail because the lock was
> pthread_mutex_destroy'ed. Do we have a magic wrapper that makes destructors
> not called?

We don't have something like that.  Maybe you could use the patches in bug 1091921 and do something ugly like:

class HackLock : public detail::LockImpl {
public:
  HackLock() : LockImpl() {}
  ~HackLock() { sShutdown = true;
  static bool sShutdown = false;
};
...
ThingThatNeedsToLock() {
  Maybe<DebugFilesAutoLock> scope;
  if (!sShutdown) {
    scope.emplace(sLock);
  }
  ...
}

---

## Comment 15 by mh+mozilla@glandium.org
*2014-11-07T05:30:42Z*

So... it appears that, with logalloc:
a) PR_GetCurrentThread can end up allocating memory, deadlocking debug builds in some cases
b) PoisonIOInterposer itself also allocates memory on mac in IsValidWrite
c) Writes to a file descriptor not registered as DebugFd (MALLOC_LOG=filename will do that) triggers a MOZ_CRASH at shutdown because of the late write (OBSERVE_LATE_WRITES), which triggers stack walking, which calls __cxa_demangle, which... allocates memory.

All in all, the only way I can see poison IO and logalloc smoothly working together is:
- Avoid locking in IsDebugFile. I have a PoC doing that.
- Make logalloc register its output file descriptor.

---

## Comment 16 by mh+mozilla@glandium.org
*2014-11-12T08:31:18Z*

Created attachment 8521209
part 1 - Allow replace-malloc libraries to register debug file handles to poison IO interposer

---

## Comment 17 by mh+mozilla@glandium.org
*2014-11-12T08:31:33Z*

Created attachment 8521210
part 2 - Register the MALLOC_LOG file handle from LogAlloc to poison IO interposer

---

## Comment 18 by n.nethercote@gmail.com
*2014-11-13T00:04:34Z*

Comment on attachment 8521209
part 1 - Allow replace-malloc libraries to register debug file handles to poison IO interposer

Review of attachment 8521209:
-----------------------------------------------------------------

::: memory/build/replace_malloc_end_point.h
@@ +60,4 @@
>  
>    virtual mozilla::dmd::DMDImpl* GetDMDImpl() { return nullptr; }
>  
> +  virtual void InitDebugFdImpl(mozilla::DebugFdRegistry&) {}

Is it worth making this one more like the DMD one? That way if you want to add other methods later you won't have to change this struct.

---

## Comment 19 by mh+mozilla@glandium.org
*2014-11-14T12:55:18Z*

Created attachment 8522926
part 1 - Allow replace-malloc libraries to register debug file handles to poison IO interposer

Updated against changes to bug 818922 and bug 1097507, but more importantly, there are a few changes to the code specific to this bug.

---

## Comment 20 by mh+mozilla@glandium.org
*2014-11-14T12:56:38Z*

Created attachment 8522927
part 2 - Register the MALLOC_LOG file handle from LogAlloc to poison IO interposer

This one didn't change significantly. Will carry r+ over.

---

## Comment 21 by mh+mozilla@glandium.org
*2014-11-14T12:58:36Z*

Created attachment 8522929
part 3 - Avoid memory allocation when initializating Poison IO File Handle list so that LogAlloc doesn't deadlock at initialization

This is the part that actually fixes the deadlock. Part 1&2 "only" avoid more deadlocks.

---

## Comment 22 by froydnj+bz@gmail.com
*2014-11-17T21:02:41Z*

Comment on attachment 8522929
part 3 - Avoid memory allocation when initializating Poison IO File Handle list so that LogAlloc doesn't deadlock at initialization

Review of attachment 8522929:
-----------------------------------------------------------------

Fun.  I didn't think *too* hard about the thread-safetyness of Add/Remove vs. Contains, but I think there's enough Atomic-ness added that things work out.

::: xpcom/build/PoisonIOInterposerBase.cpp
@@ +111,5 @@
> +    // If there are more elements left at the moment the list is destructed,
> +    // than the first chunk can hold, then all hell breaks loose for any
> +    // write that would happen after that because any extra chunk would be
> +    // deallocated, so just crash in that case.
> +    MOZ_RELEASE_ASSERT(mLength < ListChunk::kLength);

The continued-use-after-destruction is a little weird, possibly worth a comment somewhere about why we're not resetting mLength.

@@ +139,5 @@
> +  // This is not thread-safe with another thread calling Add or Remove.
> +  void Remove(T aValue)
> +  {
> +    ListChunk *list = &mList;
> +    size_t last = mLength - 1;

MOZ_ASSERT(mLength) here?

@@ +145,5 @@
> +      size_t position = 0;
> +      // Look for an element matching the given value.
> +      for (; position < ListChunk::kLength; position++) {
> +        if (aValue == list->mElements[position])
> +        {

Nit: brace cuddles with the if.

@@ +167,5 @@
> +  }
> +
> +  // Returns whether the list contains the given value. It is meant to be safe
> +  // to use without locking, with the tradeoff of being not entirely accurate
> +  // if another thread added or removed an element while this function runs.

Nit: I think "adds or removes" is more grammatically correct, in the context of what you're trying to say.

@@ +175,5 @@
> +    // Fix the range of the lookup to whatever the list length is when the
> +    // function is called.
> +    size_t length = mLength;
> +    do {
> +      size_t position = 0;

Might as well just move this declaration into the for loop.

@@ +180,5 @@
> +      size_t list_length = ListChunk::kLength;
> +      list_length = std::min(list_length, length);
> +      for (; position < list_length; position++) {
> +        if (aValue == list->mElements[position])
> +          return true;

Nit: braces.

---

## Comment 23 by mh+mozilla@glandium.org
*2014-11-18T09:34:07Z*

(In reply to Nathan Froyd (:froydnj) from comment #22)
> Comment on attachment 8522929
> part 3 - Avoid memory allocation when initializating Poison IO File Handle
> list so that LogAlloc doesn't deadlock at initialization
> 
> Review of attachment 8522929:
> -----------------------------------------------------------------
> 
> Fun.  I didn't think *too* hard about the thread-safetyness of Add/Remove
> vs. Contains, but I think there's enough Atomic-ness added that things work
> out.
> 
> ::: xpcom/build/PoisonIOInterposerBase.cpp
> @@ +111,5 @@
> > +    // If there are more elements left at the moment the list is destructed,
> > +    // than the first chunk can hold, then all hell breaks loose for any
> > +    // write that would happen after that because any extra chunk would be
> > +    // deallocated, so just crash in that case.
> > +    MOZ_RELEASE_ASSERT(mLength < ListChunk::kLength);
> 
> The continued-use-after-destruction is a little weird, possibly worth a
> comment somewhere about why we're not resetting mLength.

Added a comment.

> @@ +139,5 @@
> > +  // This is not thread-safe with another thread calling Add or Remove.
> > +  void Remove(T aValue)
> > +  {
> > +    ListChunk *list = &mList;
> > +    size_t last = mLength - 1;
> 
> MOZ_ASSERT(mLength) here?

Let's make that a if (!mLength) return;

---

## Comment 24 by mh+mozilla@glandium.org
*2014-11-18T10:27:58Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/3b2c7cb5dabe
https://hg.mozilla.org/integration/mozilla-inbound/rev/8e41796f717d
https://hg.mozilla.org/integration/mozilla-inbound/rev/4fd3e61b08b4

---

## Comment 25 by cbook@mozilla.com
*2014-11-18T16:34:54Z*

https://hg.mozilla.org/mozilla-central/rev/3b2c7cb5dabe
https://hg.mozilla.org/mozilla-central/rev/8e41796f717d
https://hg.mozilla.org/mozilla-central/rev/4fd3e61b08b4

---
