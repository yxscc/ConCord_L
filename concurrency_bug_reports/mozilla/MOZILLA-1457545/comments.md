# Comments for MOZILLA-1457545

## Comment 0 by haftandilian@mozilla.com
*2018-04-27T19:02:47Z*

Created attachment 8971667
Patch for debugging/reproducing, set marionette test timeout to None

See also bugs 1457501 and 1395504 which are similar.

While running the test testing/marionette/harness/marionette_harness/tests/unit/test_crash.py with a change to make the test wait indefinitely for the browser to cleanly exit (see attached) and the fix for 1457501, I hit test hangs where Firefox has exited but a content process is stuck in a hung state.

This problem is triggered by breakpad code in the exception handler thread running ExceptionHandler::WaitForMessage(). After we've finished generating a minidump, we call breakpad_exc_server() to send a response back to the exception server. That triggers a dlsym(3) call which blocks on a lock held by a suspended thread in the middle of a dlopen(3). The dlopen appears to hold a lock which is used to serialize dlsym() and dlopen() calls. Since the lock holder is suspended, it never releases the lock and causes deadlock in the crash handling. Ted tracked down the dlsym() blocking in Darwin/XNU code [1].

Here are some stacks from an instance of the problem.

Exception handler thread, blocked trying to call dlsym:
    frame #0 libsystem_kernel.dylib`__psynch_mutexwait() 
    frame #1 libsystem_pthread.dylib`_pthread_mutex_lock_wait() 
    frame #2 libsystem_pthread.dylib`_pthread_mutex_lock_slow() 
    frame #3 libdyld.dylib`LockHelper::LockHelper() 
    frame #4 libdyld.dylib`dlsym() 
    frame #5 libsystem_kernel.dylib`internal_catch_exception_raise() 
    frame #6 libsystem_kernel.dylib`_Xexception_raise() 
    frame #7 libsystem_kernel.dylib`exc_server() 
    frame #8 XUL`google_breakpad::ExceptionHandler::WaitForMessage() at exception_handler.cc:207
    frame #9 XUL`google_breakpad::ExceptionHandler::WaitForMessage() at exception_handler.cc:596
    frame #10 libsystem_pthread.dylib`_pthread_body() 
    frame #11 libsystem_pthread.dylib`_pthread_start() 
    frame #12 libsystem_pthread.dylib`thread_start() 

Main thread, suspended during a call to dlopen, presumably holding a libdyld serialization lock:
    frame #0 dyld`stat64() 
    frame #1 dyld`dyld::my_stat() 
    frame #2 dyld`dyld::loadPhase5() 
    frame #3 dyld`dyld::loadPhase4() 
    frame #4 dyld`dyld::loadPhase3() 
    frame #5 dyld`dyld::loadPhase1() 
    frame #6 dyld`dyld::loadPhase0() 
    frame #7 dyld`dyld::load() 
    frame #8 dyld`dlopen() 
    frame #9 libdyld.dylib`dlopen() 
    frame #10 libsystem_sandbox.dylib`sandbox_init_with_parameters() 
    frame #11 XUL`mozilla::StartMacSandbox() at Sandbox.mm:282
    frame #12 XUL`mozilla::dom::ContentChild::RecvSetProcessSandbox() at ContentChild.cpp:1711
    frame #13 XUL`mozilla::dom::ContentChild::RecvSetProcessSandbox() at ContentChild.cpp:1745
    frame #14 XUL`mozilla::dom::PContentChild::OnMessageReceived() at PContentChild.cpp:5610
    frame #15 XUL`mozilla::ipc::MessageChannel::DispatchAsyncMessage() at MessageChannel.cpp:2141
    frame #16 XUL`mozilla::ipc::MessageChannel::DispatchMessage() at MessageChannel.cpp:2071
    frame #17 XUL`mozilla::ipc::MessageChannel::MessageTask::Run() at MessageChannel.cpp:1950
    frame #18 XUL`nsThread::ProcessNextEvent() at nsThread.cpp:1096
    frame #19 XUL`NS_ProcessNextEvent() at nsThreadUtils.cpp:519
    frame #20 XUL`mozilla::ipc::MessagePump::Run() at MessagePump.cpp:97
    frame #21 XUL`MessageLoop::Run() at message_loop.cc:326
    frame #22 XUL`MessageLoop::Run() at message_loop.cc:319
    frame #23 XUL`MessageLoop::Run() at message_loop.cc:299
    frame #24 XUL`XRE_RunAppShell() at nsEmbedFunctions.cpp:888
    frame #25 XUL`MessageLoop::Run() at message_loop.cc:326
    frame #26 XUL`MessageLoop::Run() at message_loop.cc:319
    frame #27 XUL`MessageLoop::Run() at message_loop.cc:299
    frame #28 XUL`XRE_InitChildProcess() at nsEmbedFunctions.cpp:719
    frame #29 plugin-container`main() at plugin-container.cpp:50
    frame #30 plugin-container`main() at MozillaRuntimeMain.cpp:25
    frame #31 plugin-container`start() 
    
[1] https://github.com/apple/darwin-xnu/blob/5394bb038891708cd4ba748da79b90a33b19f82e/libsyscall/mach/exc_catcher.c#L55

---

## Comment 1 by haftandilian@mozilla.com
*2018-04-27T19:34:21Z*

Created attachment 8971681
Bug 1457545 - Part 1 - Mac Crash deadlock triggered by dlsym()/dlopen() deadlock

Review commit: https://reviewboard.mozilla.org/r/240454/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/240454/

---

## Comment 2 by haftandilian@mozilla.com
*2018-04-27T19:34:21Z*

Created attachment 8971682
Bug 1457545 - Part 3 - Re-enable crash tests for Mac opt builds

Review commit: https://reviewboard.mozilla.org/r/240456/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/240456/

---

## Comment 3 by haftandilian@mozilla.com
*2018-04-27T19:48:40Z*

The posted changes resume threads before calling breakpad_exc_server(). Needs analysis is needed to determine if this is the best fix.

---

## Comment 4 by haftandilian@mozilla.com
*2018-05-02T18:10:53Z*

I'm looking into ways to fix this that don't require resuming threads earlier. And I hope to land this early in 62.

---

## Comment 5 by haftandilian@mozilla.com
*2018-05-02T23:46:10Z*

Comment on attachment 8971681
Bug 1457545 - Part 1 - Mac Crash deadlock triggered by dlsym()/dlopen() deadlock

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/240454/diff/1-2/

---

## Comment 6 by haftandilian@mozilla.com
*2018-05-02T23:46:10Z*

Comment on attachment 8971682
Bug 1457545 - Part 3 - Re-enable crash tests for Mac opt builds

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/240456/diff/1-2/

---

## Comment 7 by hskupin@gmail.com
*2018-05-15T09:26:21Z*

Haik, do you have an update for us?

---

## Comment 8 by haftandilian@mozilla.com
*2018-05-16T05:03:59Z*

(In reply to Henrik Skupin (:whimboo) from comment #7)
> Haik, do you have an update for us?

Sorry, some higher priority things came up. I need to study the breakpad implementation a bit more. The posted fix worked well in my tests, but I'm not sure it's the right fix yet. I'll aim to get to this by the end of the week.

---

## Comment 9 by haftandilian@mozilla.com
*2018-05-19T00:13:10Z*

After looking more at the breakpad code, I don't see a problem with resuming threads before calling breakpad_exc_server() after we've attempted to generate the minidump. At this point, we've already called WriteMinidumpWithException(exit_after_write=true) and therefore attempted to message the parent to write the minidump. Since WriteMinidumpWithException() returned instead of exiting, it must be because its call to crash_generation_client_->RequestDumpForException() fails which may mean we failed to generate a minidump. The call to breakpad_exc_server() ends up forwarding the exception which should result in the process being killed anyway.

---

## Comment 10 by haftandilian@mozilla.com
*2018-05-19T00:16:27Z*

Created attachment 8977763
Bug 1457545 - Part 2 - Fix indendation (whitespace change only)

Review commit: https://reviewboard.mozilla.org/r/245250/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/245250/

---

## Comment 11 by haftandilian@mozilla.com
*2018-05-19T00:16:27Z*

Comment on attachment 8971681
Bug 1457545 - Part 1 - Mac Crash deadlock triggered by dlsym()/dlopen() deadlock

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/240454/diff/2-3/

---

## Comment 12 by haftandilian@mozilla.com
*2018-05-19T00:16:27Z*

Comment on attachment 8971682
Bug 1457545 - Part 3 - Re-enable crash tests for Mac opt builds

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/240456/diff/2-3/

---

## Comment 13 by haftandilian@mozilla.com
*2018-05-19T03:28:37Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=ada522a07efe404d16d1935d8c43d43dd8a850e3

---

## Comment 14 by hskupin@gmail.com
*2018-05-19T05:44:43Z*

Comment on attachment 8971682
Bug 1457545 - Part 3 - Re-enable crash tests for Mac opt builds

https://reviewboard.mozilla.org/r/240456/#review251212

Hurray!! Thank you so much!

---

## Comment 15 by gsvelto@mozilla.com
*2018-05-19T22:30:45Z*

Comment on attachment 8977763
Bug 1457545 - Part 2 - Fix indendation (whitespace change only)

https://reviewboard.mozilla.org/r/245250/#review251260

LGTM

---

## Comment 16 by gsvelto@mozilla.com
*2018-05-19T22:31:06Z*

Comment on attachment 8971681
Bug 1457545 - Part 1 - Mac Crash deadlock triggered by dlsym()/dlopen() deadlock

https://reviewboard.mozilla.org/r/240454/#review251258

Very nice catch!

---

## Comment 17 by pulsebot@bmo.tld
*2018-05-20T04:05:25Z*

Pushed by haftandilian@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/c57a74c70332
Part 1 - Mac Crash deadlock triggered by dlsym()/dlopen() deadlock r=gsvelto
https://hg.mozilla.org/integration/autoland/rev/a532236ec4a8
Part 2 - Fix indendation (whitespace change only) r=gsvelto
https://hg.mozilla.org/integration/autoland/rev/e87851499d8f
Part 3 - Re-enable crash tests for Mac opt builds r=whimboo

---

## Comment 18 by rgurzau@mozilla.com
*2018-05-20T10:11:40Z*

https://hg.mozilla.org/mozilla-central/rev/c57a74c70332
https://hg.mozilla.org/mozilla-central/rev/a532236ec4a8
https://hg.mozilla.org/mozilla-central/rev/e87851499d8f

---
