# Comments for MOZILLA-1984952

## Comment 0 by hskupin@gmail.com
*2025-08-25T06:52:52Z*

In several wdspec jobs for TSAN builds I see the following ThreadSanitizer deadlock being reported:

https://treeherder.mozilla.org/logviewer?job_id=523823583&repo=mozilla-central&lineNumber=41648-41653

```
[task 2025-08-23T22:16:18.086+00:00] 22:16:18     INFO - PID 12644 | 1755987378083	RemoteAgent	TRACE	Received command script.evaluate for destination ROOT
[task 2025-08-23T22:16:18.090+00:00] 22:16:18     INFO - PID 12644 | 1755987378086	RemoteAgent	TRACE	Received command script.evaluateExpression for destination WINDOW_GLOBAL
[task 2025-08-23T22:16:18.169+00:00] 22:16:18     INFO - PID 12644 | ThreadSanitizer: CHECK failed: sanitizer_deadlock_detector1.cpp:166 "((!dd.isHeld(&lt->dd, m->id))) != (0)" (0x0, 0x0) (tid=12727)
[task 2025-08-23T22:19:18.912+00:00] 22:19:18     INFO - TEST-UNEXPECTED-TIMEOUT | /webdriver/tests/bidi/network/set_cache_behavior/contexts.py | expected OK
[task 2025-08-23T22:19:18.912+00:00] 22:19:18     INFO - TEST-INFO took 205004ms
[task 2025-08-23T22:19:28.925+00:00] 22:19:28  WARNING - Forcibly terminating runner process
```

This happens for different WebDriver commands and is most likely the reason why IPC calls for normal builds (as reported on bug 1935939 ) are sometimes timing out. 

Christian, can the above build being used with Pernosco to find out what's causing this deadlock or do we need more (fine granular) logging if possible in CI? It might not happen that often so it's most likely not that easy to reproduce.

---

## Comment 1 by hskupin@gmail.com
*2025-08-25T07:30:56Z*

I wonder why we do not set any further `TSAN_OPTIONS` for TSAN jobs run in CI. It would be good to have this enabled by default and logging to a file (`TSAN_OPTIONS=log_path=/tmp/tsan.log`) for uploading as artifact. 

Maybe we could run our tests with: `TSAN_OPTIONS="halt_on_error=1 report_signal_unsafe=1 print_stacktrace=1 second_deadlock_stack=1 verbosity=2 history_size=7"`?

---

## Comment 2 by choller@mozilla.com
*2025-08-28T09:35:24Z*

TSan Options are set in code here: https://searchfox.org/firefox-main/rev/995b0c65366602cbb70a65131f9a848c82a8d19d/build/sanitizers/TsanOptions.cpp#27-29 rather than relying on environment variables which is more fragile. For each standalone binary, this is added to the final build using `USE_LIBS += ["sanitizer-options"]` in the respective mozbuild file (it used to be part of mozglue but apparently we refactored this). If you see failures in other binaries than the `firefox` binary, make sure that the sanitizer options are properly attached to it.

For Firefox, you can modify these for a try push and see if you can reproduce it. Note that I haven't been working on TSan for a long time. Note that this is a CHECK failure (i.e. assertion within TSan itself). This could be caused by a compiler update, a bug in TSan itself or some weird things we started doing. I don't think we support this configuration in Pernosco. If we can't figure out the root cause, I suggest reaching out to the thread-sanitizer mailing list.

---

## Comment 3 by hskupin@gmail.com
*2025-09-01T07:08:35Z*

Thanks Christian. I'll try to get to running a try build the next days.

Aryx, is there a way to get the line `ThreadSanitizer: CHECK failed: ` highlighted as warning or such in the log so that a bug suggestion is actually made? Right now this is not visible for Sheriffs when classifying a failure and I can see a lot of mis-classifications due to that at least for the wdspec jobs.

---

## Comment 4 by hskupin@gmail.com
*2025-09-01T20:22:20Z*

I pushed a try build. Lets see if it is reproducible and actually gives a better statck with the passed-in environment variables:

https://treeherder.mozilla.org/jobs?repo=try&revision=d74e71d35f2d010ccbd964f16d4be44a0e0d2ddb

---

## Comment 5 by hskupin@gmail.com
*2025-09-02T07:37:12Z*

There was a failure but still no stack with the above TSAN env variables set:
https://treeherder.mozilla.org/logviewer?job_id=525185418&repo=try&task=DJsExijPRsujV29D2rCtVw.0&lineNumber=101134

Looks like I may have to modify the options in `TsanOptions.cpp` as Christian suggested - maybe we replace them - and do a full build instead of just an artifact build. Here a new try build:

https://treeherder.mozilla.org/jobs?repo=try&revision=6cfc0e27bc992d7cf28a4a518cad860ba08aa77a

---

## Comment 6 by hskupin@gmail.com
*2025-09-02T11:24:52Z*

Here is a test failure caused by the deadlock but again without any further output:
https://treeherder.mozilla.org/logviewer?job_id=525200694&repo=try&task=BRi8xlRNQKaTxUNPh70VFw.0&lineNumber=24564

I assume that the deadlock detector simply crashes before it can print out all the stack information.

Mike, maybe you could help with that? Thanks.

---

## Comment 7 by orangefactor@bots.tld
*2025-09-15T06:40:17Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-central: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-09-08&endday=2025-09-14&tree=all

---

## Comment 8 by orangefactor@bots.tld
*2025-09-22T06:59:10Z*

2 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 1
* mozilla-central: 1

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|1|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-09-15&endday=2025-09-21&tree=all

---

## Comment 9 by hskupin@gmail.com
*2025-09-22T06:59:19Z*

Glandium, do you have an advice in how to modify, build and fetch the clang modifications for TSAN to get it tested in our CI? I would like to add some log statements to retrieve the stack before it actually crashes. Thanks.

---

## Comment 10 by hskupin@gmail.com
*2025-09-22T07:52:25Z*

(In reply to Intermittent Failures Robot from comment #8)
> ## Repository breakdown:
> * autoland: 1
> * mozilla-central: 1

We had only 2 failures because of a wrong classification. I've informed sheriffs to check for this TSAN deadlock detector log entry to classify the failure correctly. As such it might get a high rank on the orange factor failure list.

I've checked failures for web-platform tests related test failures around timeouts and the very first time this TSAN deadlock detector entry appeared was on August 22nd ([see Treeherder](https://treeherder.mozilla.org/jobs?repo=mozilla-central&resultStatus=testfailed%2Cbusted%2Cexception%2Cretry%2Cusercancel%2Crunning%2Cpending%2Crunnable&searchStr=tsan%2Cplatform&revision=fd9ad3129f48160bbab90981d02ec898d392d8cb)). Before that I wasn't able to find it.

Do we know if something build system related changed around this time or some changes to the Linux workers landed? CC'ing Joel as well.

---

## Comment 11 by hskupin@gmail.com
*2025-09-22T08:00:53Z*

In the changelist for this merge appeared bug 1984136 which is clang related but it only disabled the tests. Nevertheless checking the following folder shows timestamps for all files updated to August 22nd:

https://hg-edge.mozilla.org/mozilla-central/file/5bbeb9a484dc3db9122dd1b5378ca07caa94d0af/build/clang-plugin/

But when I check the file history for each of the files I do not see any entry for a recent change for that day which would explain why all timestamps have been updated.

---

## Comment 12 by hskupin@gmail.com
*2025-09-22T08:04:47Z*

Actually there was as well bug 1976947 which landed on mozilla-central on August 22nd. I wonder if this might have caused the TSAN deadlock.

---

## Comment 13 by aryx.bugmail@gmx-topmail.de
*2025-09-26T12:48:18Z*

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #3)
> is there a way to get the line `ThreadSanitizer: CHECK failed: ` highlighted as warning or such in the log so that a bug suggestion is actually made? Right now this is not visible for Sheriffs when classifying a failure and I can see a lot of mis-classifications due to that at least for the wdspec jobs.

Based on [this log](https://treeherder.mozilla.org/logviewer?job_id=523823583&repo=mozilla-central&lineNumber=41650), these lines look like this:

```
ThreadSanitizer: CHECK failed: sanitizer_deadlock_detector1.cpp:166 "((!dd.isHeld(&lt->dd, m->id))) != (0)" (0x0, 0x0) (tid=12727)
```

There are variable integer values in the line (line number and thread ID) which will be an issue to get suggestions. That's in addition to the need of an additional filter pick the line up as failure.

Can the line be formatted in the standard `TEST-UNEXPECTED-FAIL | test name or other unique identifier | test step or failure information`?

---

## Comment 14 by orangefactor@bots.tld
*2025-09-29T06:45:55Z*

19 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* try: 5
* mozilla-central: 3
* autoland: 6
* mozilla-beta: 5

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|16|3|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-09-22&endday=2025-09-28&tree=all

---

## Comment 15 by hskupin@gmail.com
*2025-09-29T10:28:27Z*

(In reply to Sebastian Hengst [:aryx] (needinfo me if it's about an intermittent or backout) from comment #13)
> Can the line be formatted in the standard `TEST-UNEXPECTED-FAIL | test name or other unique identifier | test step or failure information`?

I don't know. Is there a way to replace certain lines from the log as produced in CI? Maybe Joel can help?

---

## Comment 16 by jmaher@mozilla.com
*2025-09-29T17:36:45Z*

this might not be so easy- this is web-platform-tests, so we need to look at that specifically for an output parser.  it would need to look at the output from Firefox to search for this error, store it and then when the test is marked as failed it would need to output the discovered test info.

I am not familiar with WPT harness and output parsing.  Maybe :Sasha is more familiar with that.

---

## Comment 17 by hskupin@gmail.com
*2025-09-29T19:15:59Z*

(In reply to Joel Maher ( :jmaher ) (UTC -8) from comment #16)
> this might not be so easy- this is web-platform-tests, so we need to look at that specifically for an output parser.  it would need to look at the output from Firefox to search for this error, store it and then when the test is marked as failed it would need to output the discovered test info.

So this is an OutputParser as run by the mozharness script, right? If yes, it's that one?

https://searchfox.org/firefox-main/rev/de18865294b1c5498af65a1bda6edb4738a9ab88/testing/mozharness/scripts/web_platform_tests.py#654-660

Would we then have to define a custom entry in one of the following error classes? Which one would be appropriate?

testing/mozharness/mozharness/base/errors.py
testing/mozharness/mozharness/mozilla/testing/errors.py

The wpt mozharness script is using `BaseErrorList + WptHarnessErrorList` for the `error_list` argument at the moment. Or would that be the wrong way to define? Sasha is out at the moment, so clearing the needinfo for now.

---

## Comment 18 by jmaher@mozilla.com
*2025-09-29T22:20:47Z*

yeah, I am not sure how wpt works, from what I see ^, this is structured logging and following the code, I don't see a lot of room for custom handlers.

In mochitest we have a lot of custom handlers:
https://searchfox.org/firefox-main/source/testing/mochitest/runtests.py#4139

we also do custom messages in mochitest:
https://searchfox.org/firefox-main/source/testing/mochitest/runtests.py#2952

it keeps track of the test and determines if a scenario (like timeout/crash/hang) it uses self.testLastSeen to build the error message.

I am not sure if this is easy to hack into wpt harness.  but there needs to be some raw line parser looking for specific error messages.

---

## Comment 19 by hskupin@gmail.com
*2025-09-30T06:46:43Z*

Thanks Joel! James, what would be your suggestion how to get something similar added to wpt jobs in CI so that we can better report ThreadSanitizer problemes like that?

---

## Comment 20 by hskupin@gmail.com
*2025-10-02T05:43:41Z*

*** Bug 1991992 has been marked as a duplicate of this bug. ***

---

## Comment 21 by jcristau@mozilla.com
*2025-10-02T07:35:19Z*

Looks like this is a dupe of bug 1973320?

---

## Comment 22 by hskupin@gmail.com
*2025-10-02T08:47:38Z*

This bug is now used for classification of failures and bug 1973320 seems to be a bit too generic. Lets use this bug as dependency to be fixed. There may be other TSAN issues as well which would further block bug 1973320.

---

## Comment 23 by james@hoppipolla.co.uk
*2025-10-03T10:41:26Z*

https://searchfox.org/firefox-main/rev/main/testing/web-platform/tests/tools/wptrunner/wptrunner/browsers/firefox.py#552-652 is handling process output in wptrunner.

In general making things print `TEST-UNEXPECTED-FAIL` when they don't actually correspond to structured log messages (and hence aren't things we can suppress with e.g. ini annotations) seems bad; it would be better to gather those things and turn them into actions we can emit with the structured logger.

---

## Comment 24 by orangefactor@bots.tld
*2025-10-06T06:26:08Z*

9 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 6
* mozilla-beta: 3

## Table
| |**no_variant**|
|---|:-:|
|**linux1804-x86_64/tsan**|1|
|**linux2404-x86_64/tsan**|8|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-09-29&endday=2025-10-05&tree=all

---

## Comment 25 by orangefactor@bots.tld
*2025-10-13T06:38:08Z*

3 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* try: 1
* mozilla-release: 2

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|3|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-10-06&endday=2025-10-12&tree=all

---

## Comment 26 by hskupin@gmail.com
*2025-10-13T09:54:42Z*

(In reply to James Graham [:jgraham] from comment #23)
> In general making things print `TEST-UNEXPECTED-FAIL` when they don't actually correspond to structured log messages (and hence aren't things we can suppress with e.g. ini annotations) seems bad; it would be better to gather those things and turn them into actions we can emit with the structured logger.

Thanks. My idea was not to print `TEST-UNEXPECTED-FAIL` but similar to assertions just print the line as logged by the TSAN build, so that it will make it [visible in the failure summary like this case](https://treeherder.mozilla.org/jobs?repo=mozilla-central&searchStr=&selectedTaskRun=eqNdrVTmSvCjjeyeAmZpfQ.0):

```
Assertion failure: aCompositionEvent.mMessage == eCompositionStart, at /builds/worker/checkouts/gecko/widget/ContentCache.cpp:X 
```

Is that then a wptrunner or Treeherder thing which needs to get improved?

---

## Comment 27 by orangefactor@bots.tld
*2025-10-20T06:53:01Z*

14 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-central: 3
* autoland: 8
* mozilla-beta: 3

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|14|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-10-13&endday=2025-10-19&tree=all

---

## Comment 28 by jmaher@mozilla.com
*2025-10-20T20:08:16Z*

Fixing this will allow us to run all web-platform-tests on ubuntu 24.04 tsan, right now these are still running on 18.04/tsan and the only tests running there.  As this has been the case for months, I am going to disable all wpt tests (if a subsuite is working ok, I will be happy to migrate it to 24.04/tsan) on November 26th.  I am going on PTO for almost the entire time, but there are enough people cc'd on this bug who can fix this issue.

I will verify this is still an issue and finish the 18.04 migration to be concluded November 26th.

---

## Comment 29 by hskupin@gmail.com
*2025-10-20T20:55:29Z*

Mike, could you please help us a bit with the customizations for the thread sanitizer code? What would I have to do to add some extra log lines to llvm, and make use of those changes for a Firefox build in CI?

---

## Comment 30 by sledru@mozilla.com
*2025-10-21T10:00:43Z*

I discussed with Mike this morning and we will try with clang 20 & 21 to see if it is fixed or now.

---

## Comment 31 by sledru@mozilla.com
*2025-10-21T10:01:41Z*

And if it doesn't fix the issue, I agree with Decoder that we should reach out to them

---

## Comment 32 by hskupin@gmail.com
*2025-10-21T13:50:17Z*

Based on the history of that file the last change was about 4 years ago which was the last upstream sync:

https://github.com/llvm/llvm-project/commits/7aa6c62bdba16731443dc0540f2addc58610a1a1/compiler-rt/lib/sanitizer_common/sanitizer_deadlock_detector1.cpp

So I don't think that we will see any change with clang 20 or 21.

---

## Comment 33 by hskupin@gmail.com
*2025-10-22T06:49:07Z*

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #29)
> Mike, could you please help us a bit with the customizations for the thread sanitizer code? What would I have to do to add some extra log lines to llvm, and make use of those changes for a Firefox build in CI?

Sylvestre, so it means that there is no way to test such a scenario? No way to patch clang and feed it as compiler for a try build?

---

## Comment 34 by mh+mozilla@glandium.org
*2025-10-22T07:16:51Z*

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #32)
> Based on the history of that file the last change was about 4 years ago which was the last upstream sync:
> 
> https://github.com/llvm/llvm-project/commits/7aa6c62bdba16731443dc0540f2addc58610a1a1/compiler-rt/lib/sanitizer_common/sanitizer_deadlock_detector1.cpp
> 
> So I don't think that we will see any change with clang 20 or 21.

That file is not the whole story. TSAN relies on compiler-emitted instrumentation that is controlled by other code and may have changed.

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #29)
> Mike, could you please help us a bit with the customizations for the thread sanitizer code? What would I have to do to add some extra log lines to llvm, and make use of those changes for a Firefox build in CI?

Create a patch for llvm, add it in build/build-clang/clang-19.json or build/build-clang/clang-20.json depending where your tree is at (autoland now defaults to clang-20, fingers crossed as to it not being backed out)

---

## Comment 35 by orangefactor@bots.tld
*2025-10-27T06:35:43Z*

21 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-release: 3
* autoland: 11
* mozilla-beta: 5
* mozilla-central: 2

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|21|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-10-20&endday=2025-10-26&tree=all

---

## Comment 36 by hskupin@gmail.com
*2025-10-27T07:48:00Z*

Note that based on the classified data this warning started to appear on mozilla-beta around 2025-09-17 and on mozilla-release around 2025-10-06. Both were merge days so it smells like a regression that was running along the trains.

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #11)
> In the changelist for this merge appeared bug 1984136 which is clang related but it only disabled the tests. Nevertheless checking the following folder shows timestamps for all files updated to August 22nd:
> 
> https://hg-edge.mozilla.org/mozilla-central/file/5bbeb9a484dc3db9122dd1b5378ca07caa94d0af/build/clang-plugin/
> 
> But when I check the file history for each of the files I do not see any entry for a recent change for that day which would explain why all timestamps have been updated.

(In reply to Henrik Skupin [:whimboo][⌚️UTC+2] from comment #12)
> Actually there was as well bug 1976947 which landed on mozilla-central on August 22nd. I wonder if this might have caused the TSAN deadlock.

Maybe one of these two bugs could have caused this particular issue? Looks like we completely ignored/forgot those two comments while discussing a way to show these kind of errors in the treeherder ui.

Mike, what do you think?

---

## Comment 37 by mh+mozilla@glandium.org
*2025-10-31T04:37:04Z*

The clang plugin is completely unrelated to tsan.

---

## Comment 38 by orangefactor@bots.tld
*2025-11-03T06:36:30Z*

12 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-beta: 3
* autoland: 5
* mozilla-central: 4

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|12|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-10-27&endday=2025-11-02&tree=all

---

## Comment 39 by hskupin@gmail.com
*2025-11-04T07:01:47Z*

(In reply to Mike Hommey [:glandium] from comment #34)
> Create a patch for llvm, add it in build/build-clang/clang-19.json or build/build-clang/clang-20.json depending where your tree is at (autoland now defaults to clang-20, fingers crossed as to it not being backed out)

Sorry, but I will not have the time to actually do this at the moment. 

But what I noticed is that this particular issue is only visible for jobs running on `Linux 24.04 TSAN`. I checked a lot of test jobs now on mozilla-central and was not able to find a single failure for this deadlock on Linux 18.04 TSAN.

---

## Comment 40 by orangefactor@bots.tld
*2025-11-10T06:31:48Z*

33 failures were associated with this bug in the last 7 days.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* try: 6
* autoland: 15
* mozilla-central: 12

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|31|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-03&endday=2025-11-09&tree=all

---

## Comment 41 by hskupin@gmail.com
*2025-11-11T08:03:49Z*

(In reply to Sylvestre Ledru [:Sylvestre] from comment #30)
> I discussed with Mike this morning and we will try with clang 20 & 21 to see if it is fixed or not.
 
Mike, do we have an update if trying that was successful or not?

---

## Comment 42 by orangefactor@bots.tld
*2025-11-17T06:20:45Z*

11 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 9
* mozilla-central: 1
* mozilla-release: 1

## Table
| |**no_variant**|**nofis**|
|---|:-:|:-:|
|**linux2204-x86_64/debug**|1| |
|**linux2404-x86_64/asan**| |1|
|**linux2404-x86_64/tsan**|9| |

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-10&endday=2025-11-16&tree=all

---

## Comment 43 by hskupin@gmail.com
*2025-11-17T07:02:55Z*

(In reply to Intermittent Failures Robot from comment #42)
> 11 failures were associated with this bug in the last 7 days.

This number is low because most of these failures were wrongly classified. Overall we had [at least 54 instances of it](https://treeherder.mozilla.org/intermittent-failures/bugdetails?startday=2025-11-10&endday=2025-11-17&tree=all&bug=1984952) for various test suites.

---

## Comment 44 by mh+mozilla@glandium.org
*2025-11-17T23:29:06Z*

This is still happening with clang 20 and 21. I'm yet to test trunk.

Additionally, I've gone through random failure logs in the link from orange factor, and it's worth noting that a bunch of TSAN issues that are *NOT* this bug have been lumped together with it.

---

## Comment 45 by hskupin@gmail.com
*2025-11-18T07:18:26Z*

(In reply to Mike Hommey [:glandium] from comment #44)
> Additionally, I've gone through random failure logs in the link from orange factor, and it's worth noting that a bunch of TSAN issues that are *NOT* this bug have been lumped together with it.

I was not able to find that many of those instances. I've correct 2 of them and informed the sheriffs again that they should only take timeout related failures into account. Note that in some cases you would still have to scroll back a little bit more in case of buffered output. If you have another example please let me know.

---

## Comment 46 by orangefactor@bots.tld
*2025-11-20T06:01:33Z*

22 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 11
* mozilla-beta: 3
* mozilla-central: 8

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|19|3|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-19&endday=2025-11-19&tree=all

---

## Comment 47 by orangefactor@bots.tld
*2025-11-24T06:38:06Z*

64 failures were associated with this bug in the last 7 days.
This is the #30 most frequent failure this week.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* mozilla-beta: 10
* mozilla-central: 13
* autoland: 34
* mozilla-release: 1
* try: 6

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|59|5|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-17&endday=2025-11-23&tree=all

---

## Comment 48 by jmaher@mozilla.com
*2025-11-25T18:23:16Z*

54 / 330 of [these tasks](https://treeherder.mozilla.org/jobs?repo=try&revision=05fce3d76d0faae0224feffdd0fac28cf8a57e22) show this error.  Given this is 16%, this is a problem.  As originally mentioned in [comment 28](https://bugzilla.mozilla.org/show_bug.cgi?id=1984952#c28) (~5 weeks ago), that I plan to migrate or disable the remaining 18.04 tsan tasks on Nov 26.

I will move forward with a patch to disable these.  When this issue is fixed, please remember to turn on linux 24.04/tsan:
 * web-platform-tests
 * web-platform-tests-canvas

---

## Comment 49 by orangefactor@bots.tld
*2025-11-28T06:01:17Z*

15 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 5
* mozilla-central: 5
* try: 4
* mozilla-release: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|15|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-27&endday=2025-11-27&tree=all

---

## Comment 50 by orangefactor@bots.tld
*2025-12-01T06:32:45Z*

52 failures were associated with this bug in the last 7 days.
This is the #29 most frequent failure this week.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* autoland: 18
* mozilla-beta: 14
* mozilla-central: 12
* try: 5
* mozilla-release: 3

## Table
| |**1proc**|**no_variant**|**s**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|1|49|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-11-24&endday=2025-11-30&tree=all

---

## Comment 51 by hskupin@gmail.com
*2025-12-01T08:06:34Z*

Mike or Sylvestre, can we please get someone assigned to this bug? Not sure if it will be you Mike or not.

---

## Comment 52 by sledru@mozilla.com
*2025-12-01T08:18:43Z*

I asked Mike

---

## Comment 53 by orangefactor@bots.tld
*2025-12-02T06:01:26Z*

15 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 14
* mozilla-beta: 1

## Table
| |**no_variant**|**nogpu**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|14|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-01&endday=2025-12-01&tree=all

---

## Comment 54 by orangefactor@bots.tld
*2025-12-04T06:01:36Z*

20 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 13
* mozilla-central: 4
* try: 3

## Table
| |**1proc**|**no_variant**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|1|19|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-03&endday=2025-12-03&tree=all

---

## Comment 55 by orangefactor@bots.tld
*2025-12-08T06:22:13Z*

70 failures were associated with this bug in the last 7 days.
This is the #18 most frequent failure this week.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* autoland: 49
* mozilla-central: 13
* try: 7
* mozilla-beta: 1

## Table
| |**1proc**|**headless**|**no_variant**|**nogpu**|
|---|:-:|:-:|:-:|:-:|
|**linux2404-x86_64/asan**| |1| | |
|**linux2404-x86_64/tsan**|1| |67|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-01&endday=2025-12-07&tree=all

---

## Comment 56 by orangefactor@bots.tld
*2025-12-09T06:01:16Z*

19 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 7
* mozilla-central: 6
* mozilla-release: 1
* try: 1
* mozilla-beta: 4

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|18|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-08&endday=2025-12-08&tree=all

---

## Comment 57 by orangefactor@bots.tld
*2025-12-10T06:01:35Z*

30 failures were associated with this bug yesterday.

## Repository breakdown:
* try: 6
* mozilla-central: 4
* mozilla-beta: 6
* autoland: 14

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|24|2|4|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-09&endday=2025-12-09&tree=all

---

## Comment 58 by orangefactor@bots.tld
*2025-12-11T06:01:51Z*

33 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-beta: 4
* autoland: 13
* mozilla-central: 12
* try: 4

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|31|1|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-10&endday=2025-12-10&tree=all

---

## Comment 59 by orangefactor@bots.tld
*2025-12-12T06:01:29Z*

39 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 22
* mozilla-beta: 8
* mozilla-release: 2
* mozilla-central: 7

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2204-x86_64/opt**|2| | |
|**linux2404-x86_64/asan**| | |1|
|**linux2404-x86_64/tsan**|31|4|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-11&endday=2025-12-11&tree=all

---

## Comment 60 by orangefactor@bots.tld
*2025-12-13T06:01:44Z*

35 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 19
* mozilla-central: 4
* mozilla-beta: 3
* try: 9

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|27|8|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-12&endday=2025-12-12&tree=all

---

## Comment 61 by orangefactor@bots.tld
*2025-12-14T06:01:10Z*

16 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 12
* mozilla-beta: 3
* try: 1

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|15|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-13&endday=2025-12-13&tree=all

---

## Comment 62 by orangefactor@bots.tld
*2025-12-15T06:16:05Z*

202 failures were associated with this bug in the last 7 days.
This is the #7 most frequent failure this week.

**This failure happened more than 75 times this week! Resolving this bug is a very high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled.** 

## Repository breakdown:
* autoland: 90
* mozilla-beta: 52
* mozilla-release: 3
* try: 21
* mozilla-central: 36

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2204-x86_64/opt**|2| | |
|**linux2404-x86_64/asan**| | |1|
|**linux2404-x86_64/tsan**|172|10|17|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-08&endday=2025-12-14&tree=all

---

## Comment 63 by orangefactor@bots.tld
*2025-12-16T06:01:37Z*

42 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 36
* try: 3
* mozilla-release: 2
* mozilla-central: 1

## Table
| |**condprof**|**no_variant**|**s**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/opt**|2| | |
|**linux2404-x86_64/tsan**| |38|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-15&endday=2025-12-15&tree=all

---

## Comment 64 by orangefactor@bots.tld
*2025-12-17T06:01:44Z*

38 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 18
* mozilla-release: 5
* mozilla-beta: 9
* try: 1
* mozilla-central: 5

## Table
| |**headless**|**no_variant**|**spi**|**swr**|
|---|:-:|:-:|:-:|:-:|
|**linux2404-x86_64/asan**|1|2| | |
|**linux2404-x86_64/tsan**| |30|1|4|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-16&endday=2025-12-16&tree=all

---

## Comment 65 by sledru@mozilla.com
*2025-12-17T07:43:35Z*

Mike is working on it

---

## Comment 66 by orangefactor@bots.tld
*2025-12-18T06:01:17Z*

46 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-esr140: 1
* autoland: 16
* mozilla-beta: 14
* mozilla-central: 6
* try: 5
* mozilla-release: 4

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux1804-x86_64/tsan**| | |1|
|**linux2404-x86_64/tsan**|42|1|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-17&endday=2025-12-17&tree=all

---

## Comment 67 by mh+mozilla@glandium.org
*2025-12-18T10:11:21Z*

Created attachment 9533877
Bug 1984952 - Allow corner case of recursive locking from libgallium.

---

## Comment 68 by mh+mozilla@glandium.org
*2025-12-18T12:23:07Z*

Created attachment 9533912
Bug 1984952 - Reenable wpt and wpt-canvas tasks on Ubuntu 24.04.

---

## Comment 69 by orangefactor@bots.tld
*2025-12-19T06:01:20Z*

21 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 17
* mozilla-central: 1
* mozilla-beta: 3

## Table
| |**no_variant**|**s**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|20|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-18&endday=2025-12-18&tree=all

---

## Comment 70 by orangefactor@bots.tld
*2025-12-20T06:01:18Z*

35 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-esr140: 1
* try: 6
* autoland: 18
* mozilla-beta: 7
* mozilla-central: 3

## Table
| |**1proc**|**no_variant**|**nogpu**|**s**|**swr**|
|---|:-:|:-:|:-:|:-:|:-:|
|**linux1804-x86_64/tsan**| |1| | | |
|**linux2404-x86_64/tsan**|1|28|1|1|3|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-19&endday=2025-12-19&tree=all

---

## Comment 71 by orangefactor@bots.tld
*2025-12-21T06:01:23Z*

15 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-beta: 3
* mozilla-central: 1
* autoland: 9
* try: 2

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/asan**|1| | |
|**linux2404-x86_64/tsan**|12|1|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-20&endday=2025-12-20&tree=all

---

## Comment 72 by orangefactor@bots.tld
*2025-12-22T06:14:33Z*

208 failures were associated with this bug in the last 7 days.
This is the #6 most frequent failure this week.

**This failure happened more than 75 times this week! Resolving this bug is a very high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled.** 

## Repository breakdown:
* mozilla-esr140: 2
* autoland: 119
* mozilla-release: 11
* mozilla-beta: 36
* mozilla-central: 20
* try: 20

## Table
| |**1proc**|**condprof**|**headless**|**no_variant**|**nogpu**|**s**|**spi**|**swr**|
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|**linux1804-x86_64/tsan**| | | |1| | | |1|
|**linux2404-x86_64/asan**| | |1|3| | | | |
|**linux2404-x86_64/opt**| |2| | | | | | |
|**linux2404-x86_64/tsan**|1| | |180|1|7|1|10|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-15&endday=2025-12-21&tree=all

---

## Comment 73 by orangefactor@bots.tld
*2025-12-23T06:01:20Z*

49 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 31
* mozilla-beta: 9
* mozilla-central: 6
* try: 2
* mozilla-release: 1

## Table
| |**no_variant**|**s**|**spi**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|44|4|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-22&endday=2025-12-22&tree=all

---

## Comment 74 by orangefactor@bots.tld
*2025-12-25T06:01:13Z*

26 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 12
* mozilla-beta: 9
* mozilla-central: 5

## Table
| |**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|23|2|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-24&endday=2025-12-24&tree=all

---

## Comment 75 by orangefactor@bots.tld
*2025-12-28T06:01:15Z*

15 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-central: 3
* try: 5
* autoland: 5
* mozilla-beta: 2

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|15|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-27&endday=2025-12-27&tree=all

---

## Comment 76 by orangefactor@bots.tld
*2025-12-29T06:25:02Z*

124 failures were associated with this bug in the last 7 days.
This is the #5 most frequent failure this week.

**This failure happened more than 75 times this week! Resolving this bug is a very high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled.** 

## Repository breakdown:
* mozilla-central: 23
* autoland: 67
* try: 9
* mozilla-beta: 24
* mozilla-release: 1

## Table
| |**no_variant**|**s**|**spi**|**swr**|
|---|:-:|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|112|9|1|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-22&endday=2025-12-28&tree=all

---

## Comment 77 by orangefactor@bots.tld
*2025-12-30T06:01:09Z*

20 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 11
* mozilla-central: 6
* mozilla-beta: 3

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|19|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-29&endday=2025-12-29&tree=all

---

## Comment 78 by orangefactor@bots.tld
*2025-12-31T06:01:09Z*

24 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-central: 5
* autoland: 7
* mozilla-beta: 4
* try: 8

## Table
| |**headless**|**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|:-:|
|**linux2404-x86_64/asan**|2| | | |
|**linux2404-x86_64/tsan**| |19|1|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-30&endday=2025-12-30&tree=all

---

## Comment 79 by orangefactor@bots.tld
*2026-01-01T06:01:07Z*

20 failures were associated with this bug yesterday.

## Repository breakdown:
* mozilla-esr140: 2
* mozilla-central: 3
* mozilla-beta: 1
* try: 1
* autoland: 13

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux1804-x86_64/tsan**|1|1|
|**linux2404-x86_64/asan**| |1|
|**linux2404-x86_64/tsan**|16|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-31&endday=2025-12-31&tree=all

---

## Comment 80 by orangefactor@bots.tld
*2026-01-02T06:01:16Z*

32 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 12
* mozilla-central: 5
* mozilla-beta: 5
* try: 10

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|29|3|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-01&endday=2026-01-01&tree=all

---

## Comment 81 by orangefactor@bots.tld
*2026-01-04T06:00:25Z*

23 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 16
* mozilla-central: 4
* mozilla-beta: 2
* try: 1

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|22|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-03&endday=2026-01-03&tree=all

---

## Comment 82 by orangefactor@bots.tld
*2026-01-05T06:13:20Z*

140 failures were associated with this bug in the last 7 days.
This is the #5 most frequent failure this week.

**This failure happened more than 75 times this week! Resolving this bug is a very high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 1 week, the affected test(s) may be disabled.** 

## Repository breakdown:
* mozilla-esr140: 2
* mozilla-central: 27
* autoland: 71
* try: 24
* mozilla-beta: 16

## Table
| |**headless**|**no_variant**|**s**|**swr**|
|---|:-:|:-:|:-:|:-:|
|**linux1804-x86_64/tsan**| |1| |1|
|**linux2404-x86_64/asan**|2| | |1|
|**linux2404-x86_64/tsan**| |122|2|11|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2025-12-29&endday=2026-01-04&tree=all

---

## Comment 83 by pulsebot@bmo.tld
*2026-01-05T21:48:11Z*

Pushed by mh@glandium.org:
https://github.com/mozilla-firefox/firefox/commit/bf1a754f6d3e
https://hg.mozilla.org/integration/autoland/rev/54b335592198
Allow corner case of recursive locking from libgallium. r=sergesanspaille
https://github.com/mozilla-firefox/firefox/commit/8a75d3888fba
https://hg.mozilla.org/integration/autoland/rev/2a014706223b
Reenable wpt and wpt-canvas tasks on Ubuntu 24.04. r=ci-and-tooling,aryx

---

## Comment 84 by pulsebot@bmo.tld
*2026-01-06T05:56:10Z*

Pushed by csabou@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/2ecf9d24c40f
https://hg.mozilla.org/integration/autoland/rev/26c0b469d91f
Update expectations for test-analyser-resume-after-suspended.html after reenabling wpts on tsan.

---

## Comment 85 by orangefactor@bots.tld
*2026-01-06T06:01:39Z*

30 failures were associated with this bug yesterday.

## Repository breakdown:
* autoland: 11
* mozilla-beta: 11
* mozilla-release: 4
* mozilla-central: 4

## Table
| |**no_variant**|**spi**|**swr**|
|---|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|25|1|4|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-05&endday=2026-01-05&tree=all

---

## Comment 86 by sstanca@mozilla.com
*2026-01-06T10:02:27Z*

https://hg.mozilla.org/mozilla-central/rev/54b335592198
https://hg.mozilla.org/mozilla-central/rev/2a014706223b

---

## Comment 87 by pulsebot@bmo.tld
*2026-01-06T10:14:40Z*

Pushed by sstanca@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/f542c32c99f4
https://hg.mozilla.org/integration/autoland/rev/f55678abf8a7
Update expectations for storage-access-headers.tentative.https.sub.window.html after reenabling wpts on tsan.

---

## Comment 88 by pulsebot@bmo.tld
*2026-01-06T11:14:39Z*

Pushed by sstanca@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/7cc2ad10ba90
https://hg.mozilla.org/integration/autoland/rev/61bec8840a73
Fixing typo error in storage-access-headers.tentative.https.sub.window.html.

---

## Comment 89 by hskupin@gmail.com
*2026-01-06T12:46:53Z*

*** Bug 1973320 has been marked as a duplicate of this bug. ***

---

## Comment 90 by imoraru@mozilla.com
*2026-01-06T16:35:40Z*

https://hg.mozilla.org/mozilla-central/rev/26c0b469d91f
https://hg.mozilla.org/mozilla-central/rev/f55678abf8a7
https://hg.mozilla.org/mozilla-central/rev/61bec8840a73

---

## Comment 91 by orangefactor@bots.tld
*2026-01-12T06:28:40Z*

52 failures were associated with this bug in the last 7 days.
This is the #23 most frequent failure this week.

**This failure happened more than 30 times this week! Resolving this bug is a high priority.**

**Try to resolve this bug as soon as possible. If unresolved for 2 weeks, the affected test(s) may be disabled.** 

## Repository breakdown:
* mozilla-beta: 22
* autoland: 20
* try: 2
* mozilla-release: 4
* mozilla-central: 4

## Table
| |**no_variant**|**s**|**spi**|**swr**|
|---|:-:|:-:|:-:|:-:|
|**linux2404-x86_64/tsan**|38|1|1|12|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-05&endday=2026-01-11&tree=all

---

## Comment 92 by hskupin@gmail.com
*2026-01-12T06:54:47Z*

Test failures went all down and those for beta should be fixed as well today with the merge from mozilla-central. Test failures on release we can most likely ignore given that those aren't that many as it looks like.

Thanks for fixing this Mike!

---

## Comment 93 by hskupin@gmail.com
*2026-01-12T07:16:40Z*

Just one more question, should we actually try to get this patch landed in the LLVM project?

---

## Comment 94 by orangefactor@bots.tld
*2026-01-26T06:29:07Z*

9 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-release: 9

## Table
| |**no_variant**|**swr**|
|---|:-:|:-:|
|**linux2404-x86_64/tsan**|8|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-19&endday=2026-01-25&tree=all

---

## Comment 95 by mh+mozilla@glandium.org
*2026-01-30T07:16:11Z*

(In reply to Henrik Skupin [:whimboo][⌚️UTC+1] from comment #93)
> Just one more question, should we actually try to get this patch landed in the LLVM project?

Not until we know for sure the behavior we're suppressing is a runtime bug or a libgallium bug.

---

## Comment 96 by orangefactor@bots.tld
*2026-02-02T06:29:37Z*

4 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-release: 4

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|4|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-01-26&endday=2026-02-01&tree=all

---

## Comment 97 by orangefactor@bots.tld
*2026-02-09T06:30:37Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-release: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux2404-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1984952&startday=2026-02-02&endday=2026-02-08&tree=all

---
