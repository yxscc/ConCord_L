# Comments for MOZILLA-1495368

## Comment 0 by hskupin@gmail.com
*2018-10-01T07:23:39Z*

As detected via bug 1495078 there is an assertion in the deadlock detector for the VRListener thread with a follow-up crash:

> [task 2018-09-28T19:41:47.916Z] 19:41:47     INFO -  mozilla::detail::MutexImpl::~MutexImpl: pthread_mutex_destroy failed: Device or resource busy
> [task 2018-09-28T19:41:47.916Z] 19:41:47     INFO -  [Parent 9468, VRListener] ###!!! ASSERTION: missing ordering entry: 'current', file /builds/worker/workspace/build/src/obj-firefox/dist/include/mozilla/DeadlockDetector.h, line 239
> [task 2018-09-28T19:41:47.916Z] 19:41:47     INFO -  Hit MOZ_CRASH(mozilla::detail::MutexImpl::~MutexImpl: pthread_mutex_destroy failed) at /builds/worker/workspace/build/src/mozglue/misc/Mutex_posix.cpp:118
> [task 2018-09-28T19:41:47.918Z] 19:41:47     INFO -  ExceptionHandler::WaitForContinueSignal waiting for continue signal...
> [task 2018-09-28T19:41:47.919Z] 19:41:47     INFO -  ExceptionHandler::GenerateDump cloned child 9635
> [task 2018-09-28T19:41:47.920Z] 19:41:47     INFO -  ExceptionHandler::SendContinueSignalToChild sent continue signal to child

---

## Comment 1 by kearwood@kearwood.com
*2018-10-09T20:24:41Z*

This has been fixed in bug 1494556, which has removed the VRListener thread.

---
