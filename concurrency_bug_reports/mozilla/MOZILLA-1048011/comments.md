# Comments for MOZILLA-1048011

## Comment 0 by khuey@kylehuey.com
*2014-08-03T14:58:11Z*

My latest push to try with the patches from bug 1038943 shows that we're leaking PProcLoaderParent.

https://tbpl.mozilla.org/php/getParsedLog.php?id=45135816&tree=Try&full=1#error0

That seems to imply that _ProcLoaderParentDestroy never gets called.

---

## Comment 1 by cervantes.yu@gmail.com
*2014-08-05T03:21:42Z*

I'll take a look.

---

## Comment 2 by cervantes.yu@gmail.com
*2014-08-11T08:34:14Z*

Created attachment 8470693
Fix the race condition that cuases the leak

Try push: https://treeherder.mozilla.org/ui/#/jobs?repo=try&revision=8956b8a3e248

---

## Comment 3 by cervantes.yu@gmail.com
*2014-08-11T08:52:41Z*

Some debug instrumentation that explains the problem in more detail:

[time:1407746798360957][23139<-23128][PProcLoaderChild] Received Msg_Load([TODO])
[time:1407746798361353][23139->23128][PProcLoaderChild] Sending Msg_LoadComplete([TODO])
[23139]MessageChannel::Close()
NOTE: parent process received `Goodbye', closing down
[time:1407746798374903][23139->23128][PContentChild] Sending Msg_PCrashReporterConstructor([TODO])

When we send out LoadComplete() from child and Close() the channel right away, the LoadComplete() message will not be processed by the parent and the leak results. Actually it will be worse if the parent has the chance to receive LoadComplete() because the channel will be double closed and the parent process will abort in MessageChannel::Close().

---

## Comment 4 by thinker.li@gmail.com
*2014-08-15T15:28:00Z*

Once the child process close the channel, the parent process should detect a channel error and delete actors.  It is weird that the parent seems don't detect the channel error.  I think there are something as the root cause of this bug.

For double closed issue, it is a weird design of APIs.  For my understanding, most APIs still require the user to close/release the resource even there is an error.  Our design is uncommon.  I suggest to file another bug to fix it.

---

## Comment 5 by khuey@kylehuey.com
*2014-08-19T00:32:28Z*

Comment on attachment 8470693
Fix the race condition that cuases the leak

This doesn't appear to fix the leak of PProcLoaderParent on my emulator.  I put a MOZ_ASSERT(false) in _ProcLoaderParentDestroy too and it does not fire.

---

## Comment 6 by cervantes.yu@gmail.com
*2014-08-19T12:53:47Z*

(In reply to Kyle Huey [:khuey] (khuey@mozilla.com) from comment #5)
> Comment on attachment 8470693
> Fix the race condition that cuases the leak
> 
> This doesn't appear to fix the leak of PProcLoaderParent on my emulator.  I
> put a MOZ_ASSERT(false) in _ProcLoaderParentDestroy too and it does not fire.

Hmm, that's strange. I put printf()'s in ProcLoaderParent's ctor and dtor and saw them called. This is on a real device. Maybe emulator that runs much slower could make a difference. I will check this on emulator later.

130|root@android:/ # b2g.sh                                                    
[11509] WARNING: Tried to RegisterCallback without an AtExitManager: file /mnt/SSD/data/hg/mozilla-central/ipc/chromium/src/base/at_exit.cc, line 40
[11509] WARNING: Tried to RegisterCallback without an AtExitManager: file /mnt/SSD/data/hg/mozilla-central/ipc/chromium/src/base/at_exit.cc, line 40
[11509] WARNING: Tried to RegisterCallback without an AtExitManager: file /mnt/SSD/data/hg/mozilla-central/ipc/chromium/src/base/at_exit.cc, line 40
========== ProcLoaderParent ctor 0x43d86840
*****************************************************************
***
*** This is stdout. Most of the useful output will be in logcat.
***
*****************************************************************
1408452134133   Marionette      INFO    marionette enabled via build flag and pref
1408452134741   Marionette      INFO    marionette-server.js loaded
1408452135082   Marionette      INFO    B2G emulator: no
1408452135085   Marionette      INFO    Device detected is unagi
1408452135089   Marionette      INFO    Listening on port 2828

1408452135091   Marionette      INFO    Marionette server ready
System JS : WARNING resource://gre/modules/Preferences.jsm:378 - mutating the [[Prototype]] of an object will cause your code to run very slowly; instead create the object with the corre$t initial [[Prototype]] value using Object.create
========== ProcLoaderParent dtor 0x43d86840

---

## Comment 7 by khuey@kylehuey.com
*2014-08-22T03:30:06Z*

If you can't reproduce this on the emulator let me know.  I see this all the time so I could debug it if needed.

---

## Comment 8 by cervantes.yu@gmail.com
*2014-08-22T06:26:23Z*

I still see the dtor called on emulator, but the system app fails to load and mochitest fails run run. I am debugging why it fails to run.

---

## Comment 9 by cervantes.yu@gmail.com
*2014-08-28T06:47:19Z*

Kyle are you using debug build? If yes then I think you run into bug 1050122.

On debug build, "dom.ipc.processPrelaunch.enabled" is false, and the Nuwa process will not be launched [1]. That is, no one will call base::LaunchAppProcLoader [2] and move ProcLoaderParent/Child forward. ProcLoaderParent is constructed in ProcLoaderClientGeckoInit() [3], which is called unconditionally from XRE_main() [4]. That means we always leak ProcLoaderParent and the forked process on debug build.

Since the issue is being handled in bug 1050122, I will focus this patch on the race condition between ProcLoaderParent and ProcLoaderChild. Could you review the patch for the race condition and leave the above issue in bug 1050122? Thanks.

[1] http://dxr.mozilla.org/mozilla-central/source/dom/ipc/PreallocatedProcessManager.cpp#180
[2] http://dxr.mozilla.org/mozilla-central/source/ipc/chromium/src/base/process_util_linux.cc#205
[3] http://dxr.mozilla.org/mozilla-central/source/ipc/glue/ProcessUtils_linux.cpp#190
[4] http://dxr.mozilla.org/mozilla-central/source/toolkit/xre/nsAppRunner.cpp#3817

---

## Comment 10 by khuey@kylehuey.com
*2014-08-29T00:09:00Z*

That's a good point.  I'll review this tomorrow.

---

## Comment 11 by khuey@kylehuey.com
*2014-08-29T20:28:55Z*

Comment on attachment 8470693
Fix the race condition that cuases the leak

Review of attachment 8470693:
-----------------------------------------------------------------

r=me

---

## Comment 12 by cervantes.yu@gmail.com
*2014-09-02T10:27:39Z*

Try push looks good: https://tbpl.mozilla.org/?tree=Try&rev=ee136047f739

---

## Comment 13 by cervantes.yu@gmail.com
*2014-09-02T10:28:10Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/0a76964b8d8d

---

## Comment 14 by ryanvm@gmail.com
*2014-09-02T18:43:25Z*

https://hg.mozilla.org/mozilla-central/rev/0a76964b8d8d

---

## Comment 15 by zcampbell@mozilla.com
*2014-09-10T12:11:25Z*

We strongly suspect this for causing bug 1062255 crash and other Settings issues on Flame device. See bug 1062255 for regression range finding, crash dumps, etc

RyanVM, is it possible to backout?

---

## Comment 16 by zcampbell@mozilla.com
*2014-09-10T12:30:54Z*

Had the wrong sheriff :)

---

## Comment 17 by cbook@mozilla.com
*2014-09-10T12:53:57Z*

(In reply to Zac C (:zac) from comment #15)
> We strongly suspect this for causing bug 1062255 crash and other Settings
> issues on Flame device. See bug 1062255 for regression range finding, crash
> dumps, etc
> 
> RyanVM, is it possible to backout?

got backed out in https://hg.mozilla.org/mozilla-central/rev/31ce2eb10676

---

## Comment 18 by khuey@kylehuey.com
*2014-09-10T13:20:32Z*

We still need to land this, so you need to work with Cervantes to find a way for him to reproduce this.  This will fix things like bug 1056924.

---

## Comment 19 by overholt@mozilla.com
*2014-09-10T13:21:36Z*

See comment 18.

---

## Comment 20 by zcampbell@mozilla.com
*2014-09-10T13:24:25Z*

(In reply to Kyle Huey [:khuey] (khuey@mozilla.com) from comment #18)
> We still need to land this, so you need to work with Cervantes to find a way
> for him to reproduce this.  This will fix things like bug 1056924.

qDot has left such info in bug 1062255 (to replicate manually) but if he'd prefer to try by running the tests too then just ping me.

---

## Comment 21 by khuey@kylehuey.com
*2014-09-10T13:29:05Z*

Can you link to a specific comment because I don't see any STR in there.

---

## Comment 22 by zcampbell@mozilla.com
*2014-09-10T14:47:54Z*

(In reply to Kyle Huey [:khuey] (khuey@mozilla.com) from comment #21)
> Can you link to a specific comment because I don't see any STR in there.

Pardon, I recalled qDot's comment was more clear.

To run the actual automation:
1. Follow these instructions to set up the environment:
https://developer.mozilla.org/en-US/Firefox_OS/Platform/Automated_testing/gaia-ui-tests/Gaia_UI_Tests_Run_Tests#Testing_on_Firefox_OS_Devices

2. When it comes to run the test, use this command line:
gaiatest --testvars gaiatest/testvars_flame_2imei.json --html-output=results/index.html  --address localhost:2828 --restart gaiatest/tests/unit/test_cleanup_gaia.py --repeat 49

However I am sure there are easier ways to cause it to fail. A shell script that does stop b2g, start b2g, wait 60 seconds, [some kind of life check like check marionette port open], in a loop might be sufficient.

---

## Comment 23 by cervantes.yu@gmail.com
*2014-09-11T13:07:57Z*

(In reply to Zac C (:zac) from comment #22)
> However I am sure there are easier ways to cause it to fail. A shell script
> that does stop b2g, start b2g, wait 60 seconds, [some kind of life check
> like check marionette port open], in a loop might be sufficient.

Sorry for causing such trouble. I didn't expect this patch to be so catastrophic.

I can reproduce this by restarting b2g on the device, but it's not easy to see the failure on my device. Does gaia UI test make it easier to fail?

---

## Comment 24 by cervantes.yu@gmail.com
*2014-09-11T13:23:14Z*

OK, I can reproduce it more reliably. The key is to start b2g right after previous shutdown. That's why I didn't capture it in gdb.

---

## Comment 25 by zcampbell@mozilla.com
*2014-09-11T14:02:09Z*

No worries Cervantes I know you didn't mean it!

Although during the test we wait for all processes containing 'b2g' to be gone so we thought it should be sufficiently torn down. Perhaps we need to wait further.

---

## Comment 26 by cervantes.yu@gmail.com
*2014-09-11T14:18:55Z*

Fix the cross-process race condition from the other direction (i.e. parent actively closes the actor) seems to work from by tests so far, but I still don't know why it makes the difference.

---

## Comment 27 by cervantes.yu@gmail.com
*2014-09-24T12:09:34Z*

Tracing the root cause why this patch will break the seemingly irrelevant indexedDB file lock brings me to incorrect file usage:

(gdb) fr 2
#2  0xb6a512f8 in unixLock (eFileLock=<optimized out>, id=0xaf209914) at /mnt/SSD/data/hg/mozilla-central/db/sqlite3/src/sqlite3.c:25865
25865         rc = sqliteErrorFromPosixError(tErrno, SQLITE_IOERR_LOCK);
(gdb) p *(unixFile*)id
$8 = {
... (omitted)
  h = 28, 
... (omitted)
  zPath = 0xaf209a28 "/data/local/storage/persistent/chrome/idb/2588645841ssegtnti.sqlite", 
... (omitted)
}

and file descriptor 28 is actually a socket:
lrwx------ root     root              2014-09-24 19:52 28 -> socket:[2715481]

I am still tracing the file descriptor is taken by unix domain socket.

---

## Comment 28 by cervantes.yu@gmail.com
*2014-09-30T13:19:56Z*

It appears that ProcLoaderParent double closes the channel file descriptor, one in closing the IPC channel and the other in FileDescriptor dtor. Because indexedDB operations happen on another thread, we may close the wrong file descriptor and make indexedDB operations fail.

---

## Comment 29 by cervantes.yu@gmail.com
*2014-10-01T11:26:00Z*

Created attachment 8498100
Fix the race condition that cuases the leak

This patch also fixes the double-close of FD used in PProaLoader: once in shutting down the IPC channel and the other in mozilla::ipc::FileDescriptor dtor. The double-close problem is inherent in the original B2G Loader code, but revealed by the previous version of patch.

Try push log: https://tbpl.mozilla.org/?tree=Try&rev=bad4b48fd16a

I'll reland after the tests are green.

---

## Comment 30 by echou@mozilla.com
*2014-10-02T09:32:25Z*

wrong ni

---

## Comment 31 by cervantes.yu@gmail.com
*2014-10-02T11:02:01Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a39933b3becc

---

## Comment 32 by ryanvm@gmail.com
*2014-10-02T16:34:19Z*

https://hg.mozilla.org/mozilla-central/rev/a39933b3becc

---

## Comment 33 by cervantes.yu@gmail.com
*2014-10-03T07:21:45Z*

Comment on attachment 8498100
Fix the race condition that cuases the leak

Approval Request Comment
[Feature/regressing bug #]: 977026
[User impact if declined]: minor memory leak or probably a crash.
[Describe test coverage new/current, TBPL]: manual test with debug instrumentation. Regression on try.
[Risks and why]: Low. This patch fixes a cross-process race condition that both sides could possibly close the channel. We make fix the race by always closing the channel from one side. This should be safe because we remove the race and nondeterminism.

---

## Comment 34 by bajaj.bhavana@gmail.com
*2014-10-03T20:06:09Z*

NI Inder to see if the want to pull this in for the next stability test run.

---

## Comment 35 by ryanvm@gmail.com
*2014-10-03T21:37:02Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/81044b79b857

---

## Comment 36 by khuey@kylehuey.com
*2014-10-07T18:41:03Z*

*** Bug 1056924 has been marked as a duplicate of this bug. ***

---
