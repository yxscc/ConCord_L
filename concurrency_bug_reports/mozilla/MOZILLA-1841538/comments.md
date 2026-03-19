# Comments for MOZILLA-1841538

## Comment 0 by rjesup@jesup.org
*2023-07-03T16:33:27Z*

I hit a deadlock when running the profiler.   Looking at the stacks, it appears PHC was deadlocked with one thread trying to call MOZ_CRASH in response to a mmap failure, and that thread seems to be waiting on some crashreporter lock.

Search the backtraces attached for threads with PHC.cpp on the stack, etc.

---

## Comment 1 by rjesup@jesup.org
*2023-07-03T16:34:45Z*

Created attachment 9342126
thread_bt.log.gz

---

## Comment 2 by pbone@mozilla.com
*2023-07-04T05:22:21Z*

Thanks jesup!

I see the problem, the crash reporter asks PHC about the cause of the crash - which causes it to reenter and deadlock.  There's two things we should do and IMHO we should do both:

 * Unlock PHC before executing MOZ_CRASH.
 * Use a try-lock while querying PHC so that if we did crash within PHC the crash reporter can continue.

---

## Comment 3 by pbone@mozilla.com
*2023-07-11T09:22:44Z*

Created attachment 9343229
Bug 1841538 - Unlock the PHC mutex before crashing r=jesup,glandium

---

## Comment 4 by pbone@mozilla.com
*2023-07-11T09:22:53Z*

Created attachment 9343230
Bug 1841538 - Use a try lock while retreiving PHC information r=jesup,glandium



Depends on D183241

---

## Comment 5 by pbone@mozilla.com
*2023-07-11T09:23:02Z*

Created attachment 9343231
Bug 1841538 - Fix punctuation r=jesup,glandium



Depends on D183242

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2023-07-18T12:11:09Z*

The severity field is not set for this bug.
:glandium, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity.py).

---

## Comment 7 by pulsebot@bmo.tld
*2023-07-20T06:24:57Z*

Pushed by pbone@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/052b5225dd18
Unlock the PHC mutex before crashing r=glandium
https://hg.mozilla.org/integration/autoland/rev/564bee2d9b2c
Use a try lock while retreiving PHC information r=jesup
https://hg.mozilla.org/integration/autoland/rev/57f9fc8d9487
Fix punctuation r=glandium

---

## Comment 8 by imoraru@mozilla.com
*2023-07-20T16:21:02Z*

https://hg.mozilla.org/mozilla-central/rev/052b5225dd18
https://hg.mozilla.org/mozilla-central/rev/564bee2d9b2c
https://hg.mozilla.org/mozilla-central/rev/57f9fc8d9487

---
