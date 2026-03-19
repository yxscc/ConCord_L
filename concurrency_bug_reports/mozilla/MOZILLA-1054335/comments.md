# Comments for MOZILLA-1054335

## Comment 0 by mstange.moz@gmail.com
*2014-08-15T15:16:41Z*

I've just hit this in a local build which won't shut down because the main thread is blocked in SamplerThread::RemoveActiveSampler. It's waiting for the sampler thread to join, on the line instance_->Join(); below. Unfortunately, RemoveActiveSampler holds the sRegisteredThreadMutex:

  static void RemoveActiveSampler(Sampler* sampler) {
    mozilla::MutexAutoLock lock(*Sampler::sRegisteredThreadsMutex);
    instance_->Join();

But the sampler thread is currently blocking on this mutex:

  virtual void Run() {
    while (SamplerRegistry::sampler->IsActive()) {
      if (!SamplerRegistry::sampler->IsPaused()) {
        mozilla::MutexAutoLock lock(*Sampler::sRegisteredThreadsMutex); // <--
        std::vector<ThreadInfo*> threads =
          SamplerRegistry::sampler->GetRegisteredThreads();
        bool isFirstProfiledThread = true;

And can't finish.

---

## Comment 1 by bugzilla@dblohm7.ca
*2014-08-15T16:11:37Z*

*** Bug 920098 has been marked as a duplicate of this bug. ***

---

## Comment 2 by mozbugz@squelart.com
*2022-04-05T01:15:27Z*

Thread registration has changed a lot since then.
And I've verified that the `SamplerThread`'s thread is only joined when no locks are held, so this deadlock should not happen.
So I'll call this bug fixed.

---
