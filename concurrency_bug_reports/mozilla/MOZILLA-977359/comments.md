# Comments for MOZILLA-977359

## Comment 0 by bent.mozilla@gmail.com
*2014-02-26T23:28:08Z*

While working on bug 956218 I found that 'opens' protocols block the calling thread while waiting on the IPC thread to open a channel. The Nuwa process freeze mechanism blocks the IPC thread and waits on the main thread when it resumes. Thus we have a deadlock hazard if we call Open on the main thread at child process startup.

I worked around this for PBackground but I didn't do anything for PCompositor/PImageBridge since it looks like we open them much later during startup. If we ever change this then we will need to do something here.

---

## Comment 1 by cervantes.yu@gmail.com
*2014-03-05T12:32:55Z*

It doesn't look like we will encounter the same problem as in PBackground. PCompositor and PImageBridge are opened quite early in the Nuwa process:

The Nuwa process starts to freeze threads when it recvs app info (ContentParent::InitInternal() calling PContentParent::SendAppInfo()). Before that, we already called PCompositor::Open() and PImageBridge::Open(). Given that these messages should be processed in the same order in the Nuwa process, PCompositor and PImageBridge should already be opened.

Please note that we only block the IO thread when the Nuwa process forks a new process (by request from the chrome process). This already happens when ContentChild sends NuwaReady to the parent. That's another reason we should not run into the deadlock problem.

---

## Comment 2 by khuey@kylehuey.com
*2014-04-10T21:43:35Z*

mwu saw this happen today on a device, so we need to fix this.

---

## Comment 3 by khuey@kylehuey.com
*2014-04-10T21:45:19Z*

Created attachment 8405001
mwu's thread stacks

thread 7 is attempting to start ImageBridge, but Nuwa has intercepted the condvar and blocked the thread.

---

## Comment 4 by cervantes.yu@gmail.com
*2014-04-11T11:13:47Z*

Created attachment 8405316
Fix Nuwa deadlock by delaying freezing the ImageBrigeChild thread.

---

## Comment 5 by cervantes.yu@gmail.com
*2014-04-11T11:14:39Z*

Created attachment 8405317
Test case

---

## Comment 6 by cervantes.yu@gmail.com
*2014-04-11T11:18:45Z*

Test on emulator, fix + test case. https://tbpl.mozilla.org/?tree=Try&rev=efab0f236fe8
Test on emulator, only test case, to verify that the test case really works: https://tbpl.mozilla.org/?tree=Try&rev=54f5d640a699

---

## Comment 7 by praghunath@mozilla.com
*2014-04-11T16:22:34Z*

What is the user experience here? What will happen to the user experience if this bug is not fixed in 1.3?

---

## Comment 8 by mwu.code@gmail.com
*2014-04-11T16:45:57Z*

(In reply to Preeti Raghunath(:Preeti) from comment #7)
> What is the user experience here? What will happen to the user experience if
> this bug is not fixed in 1.3?

From the user POV, the homescreen does not show after unlocking the screen and no apps can be started. The only fix is to reboot the phone.

---

## Comment 9 by gal@uci.edu
*2014-04-11T18:00:49Z*

Nice test case.

---

## Comment 10 by cervantes.yu@gmail.com
*2014-04-14T06:46:20Z*

Created attachment 8405985
Test case

Fix build break of the test case

---

## Comment 11 by gal@uci.edu
*2014-04-14T07:00:36Z*

Comment on attachment 8405985
Test case

Review of attachment 8405985:
-----------------------------------------------------------------

::: ipc/glue/MessageLink.cpp
@@ +127,5 @@
>                  FROM_HERE,
>                  NewRunnableMethod(this, &ProcessLink::OnTakeConnectedChannel));
>          }
>  
> +#if defined(DEBUG) && defined(MOZ_NUWA_PROCESS)

Remove the DEBUG here. This is so cheap I think we can afford this and the test might otherwise not really test anything on OPT builds (are we even testing DEBUG builds?).

---

## Comment 12 by gal@uci.edu
*2014-04-14T07:01:40Z*

Comment on attachment 8405316
Fix Nuwa deadlock by delaying freezing the ImageBrigeChild thread.

Review of attachment 8405316:
-----------------------------------------------------------------

I think khuey is on vacation this week so I will steal this but leave a feedback? up for him.

---

## Comment 13 by cervantes.yu@gmail.com
*2014-04-14T07:24:41Z*

(In reply to Andreas Gal :gal from comment #11)
> Comment on attachment 8405985
> Test case
> 
> Review of attachment 8405985:
> -----------------------------------------------------------------
> 
> ::: ipc/glue/MessageLink.cpp
> @@ +127,5 @@
> >                  FROM_HERE,
> >                  NewRunnableMethod(this, &ProcessLink::OnTakeConnectedChannel));
> >          }
> >  
> > +#if defined(DEBUG) && defined(MOZ_NUWA_PROCESS)
> 
> Remove the DEBUG here. This is so cheap I think we can afford this and the
> test might otherwise not really test anything on OPT builds (are we even
> testing DEBUG builds?).

I think we have test against DEBUG build on emulators. I'll run it locally to verify that.

---

## Comment 14 by cervantes.yu@gmail.com
*2014-04-14T13:06:52Z*

Repush to test on emulator:
Test case w/o the fix:  https://tbpl.mozilla.org/?tree=Try&rev=c6e47841d46d
Test case w/ the fix: https://tbpl.mozilla.org/?tree=Try&rev=44295f5887f2

I need to check if the sleep() trick is really effective and really checks for the deadlock (it is on my unagi).

---

## Comment 15 by jacob.benoit.1@gmail.com
*2014-04-14T13:29:09Z*

Could you please add an explanation about what this sleep(5) is needed for?

I would also recommend checking the ImageBridge changes with :nical if you haven't already.

---

## Comment 16 by khuey@kylehuey.com
*2014-04-14T18:19:39Z*

Comment on attachment 8405316
Fix Nuwa deadlock by delaying freezing the ImageBrigeChild thread.

Review of attachment 8405316:
-----------------------------------------------------------------

I'm around until the end of this week.

Do we need to do something similar for PCompositor?

---

## Comment 17 by khuey@kylehuey.com
*2014-04-14T18:19:54Z*

I'm impressed at how simple the test is.

---

## Comment 18 by cervantes.yu@gmail.com
*2014-04-15T13:48:27Z*

Created attachment 8406832
Test case

Update the test case:
1. Increase the timeout to 90 seconds, based on local tests on the emulator.
2. Comment why we need this sleep(5) in MessageLink.cpp.
3. Change the trigger point of this sleep for testing: remove DEBUG-only build flag and add IsNuwaProcess() check since the deadlock test is meaningful only in the Nuwa process.

---

## Comment 19 by cervantes.yu@gmail.com
*2014-04-15T13:56:10Z*

Created attachment 8406836
Remove runtime check for the deadlock in the debug build.

I think we can remove the runtime check in the debug build for the deadlock because:

* We now have test cases for the Nuwa process (bug 922465 and this one).
* The 2 second timeout isn't good for the test case.

---

## Comment 20 by cervantes.yu@gmail.com
*2014-04-15T14:04:45Z*

Retest on emulator since last test fails.

Test w/ the fix: https://tbpl.mozilla.org/?tree=Try&rev=d56cfa484ae0
Test w/o the fix: https://tbpl.mozilla.org/?tree=Try&rev=c9c20169d22e

---

## Comment 21 by cervantes.yu@gmail.com
*2014-04-15T22:28:43Z*

Tests on emulator looks good. Test for all platforms:  https://tbpl.mozilla.org/?tree=Try&rev=363dc46c3c03

---

## Comment 22 by cervantes.yu@gmail.com
*2014-04-17T07:06:31Z*

Another push to build B2G desktop OSX opt: https://tbpl.mozilla.org/?tree=Try&rev=13ea6e16da6e

---

## Comment 23 by cervantes.yu@gmail.com
*2014-04-17T07:09:51Z*

Kyle, would you have a quick review of the new part: https://bugzilla.mozilla.org/attachment.cgi?id=8406836 which contains only removal of runtime timeout checks when we fork from the Nuwa process? Thanks.

---

## Comment 24 by jsmith@mozilla.com
*2014-04-17T22:11:40Z*

Faramarz wants all non-certification blockers to be removed from the blocking list, so this is no longer going to block 1.3.

---

## Comment 25 by khuey@kylehuey.com
*2014-04-17T22:14:21Z*

(In reply to Jason Smith [:jsmith] from comment #24)
> Faramarz wants all non-certification blockers to be removed from the
> blocking list, so this is no longer going to block 1.3.

If we don't take this patch we're going to ship a known deadlock at startup as a regression on 1.3.

---

## Comment 26 by faramarz@ymail.com
*2014-04-17T22:19:08Z*

obviously there could be exceptions if the case is severe enough.  looks like this already has a review+ as well so it would make sense to include it in.  thanks.

---

## Comment 27 by khuey@kylehuey.com
*2014-04-17T22:23:36Z*

I'll move this back to blocking-1.3+ then.

---

## Comment 28 by cervantes.yu@gmail.com
*2014-04-18T04:03:18Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a7419fd65792
https://hg.mozilla.org/integration/mozilla-inbound/rev/3b9fd735fea4
https://hg.mozilla.org/integration/mozilla-inbound/rev/1c436dd6020f

---

## Comment 29 by ryanvm@gmail.com
*2014-04-18T13:13:11Z*

https://hg.mozilla.org/mozilla-central/rev/a7419fd65792
https://hg.mozilla.org/mozilla-central/rev/3b9fd735fea4
https://hg.mozilla.org/mozilla-central/rev/1c436dd6020f

---

## Comment 30 by cervantes.yu@gmail.com
*2014-04-21T03:52:34Z*

Comment on attachment 8405316
Fix Nuwa deadlock by delaying freezing the ImageBrigeChild thread.

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 771765
User impact if declined: The device fails to launch enter the homescreen or launch any app.
Testing completed: Manual and mochitest.
Risk to taking this patch (and alternatives if risky): Low. Only change in timing of some action.

---

## Comment 31 by cervantes.yu@gmail.com
*2014-04-21T04:00:36Z*

Comment on attachment 8406832
Test case

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 771765
Testing completed: Manual and mochitest.
Risk to taking this patch (and alternatives if risky): None. This part is the mochitest test case.

---

## Comment 32 by cervantes.yu@gmail.com
*2014-04-21T04:03:36Z*

Comment on attachment 8406836
Remove runtime check for the deadlock in the debug build.

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 771765
User impact if declined: device lockup.
Testing completed: Manual and mochitest.
Risk to taking this patch (and alternatives if risky): Low. This part contains code removal only and is necessary for the test case.

---

## Comment 33 by ryanvm@gmail.com
*2014-04-21T16:01:25Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/bc3f5515b7c2
https://hg.mozilla.org/releases/mozilla-aurora/rev/d7dcfb87cbd9
https://hg.mozilla.org/releases/mozilla-aurora/rev/a45a0dd35431

---

## Comment 34 by ryanvm@gmail.com
*2014-04-21T16:28:49Z*

https://hg.mozilla.org/releases/mozilla-b2g28_v1_3/rev/9274263b7e0c
https://hg.mozilla.org/releases/mozilla-b2g28_v1_3/rev/f805ccdbb688
https://hg.mozilla.org/releases/mozilla-b2g28_v1_3/rev/7c33866b295d

---

## Comment 35 by ryanvm@gmail.com
*2014-04-21T23:22:00Z*

I had to back this out from b2g28 due to frequent (~50% of the time) B2G mochitest-8 hangs on shutdown. Eyeballing the logs, some sort of deadlock?
https://hg.mozilla.org/releases/mozilla-b2g28_v1_3/rev/b6503c985761

GOOD RUN: https://tbpl.mozilla.org/php/getParsedLog.php?id=38202868&tree=Mozilla-B2g28-v1.3
BAD RUN:  https://tbpl.mozilla.org/php/getParsedLog.php?id=38205873&tree=Mozilla-B2g28-v1.3

Logcat from the end of the run:

GOOD:
14:06:02     INFO -  3170 INFO TEST-START | Shutdown
14:06:02     INFO -  3171 INFO Passed:  1873
14:06:06     INFO -  3172 INFO Failed:  0
14:06:06     INFO -  3173 INFO Todo:    0
14:06:06     INFO -  3174 INFO Slowest: 27950ms - /tests/layout/base/tests/test_bug399284.html
14:06:06     INFO -  3175 INFO SimpleTest FINISHED
14:06:06     INFO -  3176 INFO TEST-INFO | Ran 1 Loops
14:06:06     INFO -  3177 INFO SimpleTest FINISHED
14:06:06     INFO -  NOTE: child process received `Goodbye', closing down
14:06:06     INFO -  System JS : ERROR resource://gre/modules/ObjectWrapper.jsm:75 - Error: Expected an object as the target scope
14:06:06     INFO -  System JS : ERROR resource://gre/modules/ObjectWrapper.jsm:75 - Error: Expected an object as the target scope
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  NOTE: child process received `Goodbye', closing down
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:06:06     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:14     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/baMochitest INFO | runtestsb2g.py | Running tests: end.
14:07:19     INFO -  se/process_util_posix.cc, line 254
14:07:19     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:19     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:19     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:19     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:19     INFO -  [Parent 673] WARNING: waitpid failed pid:718 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
14:07:19     INFO - Return code: 0
14:07:19     INFO - Copying /builds/slave/test/build/emulator-5554.log to /builds/slave/test/build/blobber_upload_dir/emulator-5554.log
14:07:19     INFO - TinderboxPrint: mochitest<br/>1873/0/0
14:07:19     INFO - # TBPL SUCCESS #

BAD:
15:09:50     INFO -  04-21 22:08:30.441   720   720 I GeckoDump: 3170 INFO TEST-START | Shutdown
15:09:50     INFO -  04-21 22:08:30.451   720   720 I GeckoDump: 3171 INFO Passed:  1873
15:09:50     INFO -  04-21 22:08:30.451   720   720 I GeckoDump: 3172 INFO Failed:  0
15:09:50     INFO -  04-21 22:08:30.471   720   720 I GeckoDump: 3173 INFO Todo:    0
15:09:50     INFO -  04-21 22:08:30.481   720   720 I GeckoDump: 3174 INFO Slowest: 30477ms - /tests/layout/base/tests/test_bug399284.html
15:09:50     INFO -  04-21 22:08:30.481   720   720 I GeckoDump: 3175 INFO SimpleTest FINISHED
15:09:50     INFO -  04-21 22:08:30.512   720   720 I GeckoDump: 3176 INFO TEST-INFO | Ran 1 Loops
15:09:50     INFO -  04-21 22:08:30.531   720   720 I GeckoDump: 3177 INFO SimpleTest FINISHED
15:09:50  WARNING -  04-21 22:08:32.361   674   674 E GeckoConsole: [JavaScript Error: "Error: Expected an object as the target scope" {file: "resource://gre/modules/ObjectWrapper.jsm" line: 75}]
15:09:50  WARNING -  04-21 22:08:32.371   674   674 E GeckoConsole: [JavaScript Error: "Error: Expected an object as the target scope" {file: "resource://gre/modules/ObjectWrapper.jsm" line: 75}]
15:09:50     INFO -  04-21 22:08:32.391   674   680 I Gecko   : [Parent 674] WARNING: waitpid failed pid:720 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
15:09:50     INFO -  04-21 22:08:33.431   674   693 E Profiler: BPUnw: [1 total] thread_unregister_for_profiling(me=0x22a90)  (NOT REGISTERED)
15:09:50     INFO -  04-21 22:08:33.501   674   789 E Profiler: BPUnw: [1 total] thread_unregister_for_profiling(me=0x22f60)  (NOT REGISTERED)
15:09:50     INFO -  04-21 22:08:33.821   674   680 I Gecko   : [Parent 674] WARNING: waitpid failed pid:720 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
15:09:50     INFO -  04-21 22:08:33.821   674   680 I Gecko   : [Parent 674] WARNING: waitpid failed pid:720 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
15:09:50     INFO -  04-21 22:08:33.831   674   680 I Gecko   : [Parent 674] WARNING: waitpid failed pid:720 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
15:09:50     INFO -  04-21 22:08:35.361   674   680 I Gecko   : [Parent 674] WARNING: waitpid failed pid:720 errno:10: file ../../../gecko/ipc/chromium/src/base/process_util_posix.cc, line 254
15:09:50     INFO -  04-21 22:08:35.361   674   680 I Gecko   : [Parent 674] WARNING: Failed to deliver SIGKILL to 720!(3).: file ../../../gecko/ipc/chromium/src/chrome/common/process_watcher_posix_sigchld.cc, line 118
15:09:50     INFO -  04-21 22:08:35.492    33    33 I ServiceManager: service 'media.resource_manager' died
15:09:50     INFO -  04-21 22:08:35.501    33    33 I ServiceManager: service 'permission' died
15:09:50     INFO - Return code: 0
15:09:50     INFO - Copying /builds/slave/test/build/emulator-5554.log to /builds/slave/test/build/blobber_upload_dir/emulator-5554.log
15:09:50     INFO - TinderboxPrint: mochitest<br/><em class="testfail">T-FAIL</em>
15:09:50  WARNING - # TBPL WARNING #

---

## Comment 36 by cervantes.yu@gmail.com
*2014-04-22T12:55:06Z*

Doesn't look like a deadlock in mochitest-8. The difference is that we failed to kill the child process because it's already dead:
Failed to deliver SIGKILL to 720!(3) shows that we kill the process with SIGKILL and the errno is ESRCH, no such process.

It looks like the warnings like
15:09:50  WARNING -  04-21 22:08:32.361   674   674 E GeckoConsole: [JavaScript Error: "Error: Expected an object as the target scope" {file: "resource://gre/modules/ObjectWrapper.jsm" line: 75}]
makes it T-FAIL, but I don't think the fix itself should cause such damage to the test.

Retest with only the fix: https://tbpl.mozilla.org/?tree=Try&rev=23aa0eecbc09

---

## Comment 37 by ryanvm@gmail.com
*2014-04-22T17:17:19Z*

(In reply to Cervantes Yu from comment #36)
> Retest with only the fix: https://tbpl.mozilla.org/?tree=Try&rev=23aa0eecbc09

Looks good :)

---

## Comment 38 by cervantes.yu@gmail.com
*2014-04-23T13:18:30Z*

Once the test case comes in, mochitest-8 starts to see intermittent failures:

https://tbpl.mozilla.org/?tree=Try&rev=e1db3226c01c

while the test case is added to mochitest-9

---

## Comment 39 by cervantes.yu@gmail.com
*2014-04-28T08:08:08Z*

With part 1 and 3, the test also looks good:

https://tbpl.mozilla.org/?tree=Try&rev=2844357baa2b

It's strange that the test case is run in mochitest-9 but once checked in mochitest-8 is failing.

Can we uplift the fix only?

---

## Comment 40 by ryanvm@gmail.com
*2014-04-28T14:54:08Z*

It's probably changing the chunking around (so a test that previously ran in one chunk is now running in a different one).

---

## Comment 41 by cervantes.yu@gmail.com
*2014-04-29T11:54:18Z*

Bhavana, what's your suggestion to uplifting? Uplifting to 1.3 and 1.3t of this bug is now blocked by the added test, not the fix itself. Can we uplift the fix and then track the why the new test case if offending to other tests? If you agree, I will open a bug for tracking the uplifting of the test case.

---

## Comment 42 by bajaj.bhavana@gmail.com
*2014-05-05T18:36:15Z*

(In reply to Cervantes Yu from comment #41)
> Bhavana, what's your suggestion to uplifting? Uplifting to 1.3 and 1.3t of
> this bug is now blocked by the added test, not the fix itself. Can we uplift
> the fix and then track the why the new test case if offending to other
> tests? If you agree, I will open a bug for tracking the uplifting of the
> test case.

:cyu, are you able to repro the mochitest failure locally as well ? If you are confident the failure is isolated and nothing to the code change, I would recommend checking-in the offending test later once its fully investigated and fixed by opening a new bug as the fix has stuck on 1.4 and 2.0.

---

## Comment 43 by cervantes.yu@gmail.com
*2014-05-12T11:24:47Z*

I ran mochitest-8 locally many times and each passed. I will check in the fix and handle the test failure in a followup bug.

---

## Comment 44 by cervantes.yu@gmail.com
*2014-05-12T11:56:39Z*

Uplift to 1.3

https://hg.mozilla.org/releases/mozilla-b2g28_v1_3/rev/942bd6926694

---
