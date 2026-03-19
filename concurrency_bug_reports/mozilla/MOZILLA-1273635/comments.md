# Comments for MOZILLA-1273635

## Comment 0 by bugzilla@dblohm7.ca
*2016-05-17T20:25:07Z*

tbsaunde pointed out a potential deadlock scenario with a11y clients that have injected into our parent process.

If the client's injected DLL makes a synchronous COM call into the content process, but the content process is waiting on a sync IPDL message that is enqueued in the parent, the COM call will never make it onto the main thread.

I've put a lot of thought into this, and I think that the best way to take care of this is to modify the wait functions for both the main message loop and sync IPC in content to do an alertable wait.

Any a11y requests coming in on COM MTA background threads will be routed to the main thread via QueueUserAPC(), which can be roughly considered equivalent to (but much safer than) UNIX signals.

I have already built a POC locally that makes everything work. IMHO this is not much different than dispatching a11y calls in GetMessage, other than the fact that APCs are much more performant.

Currently my implementation sets the alertable stuff when ACCESSIBILITY is defined and we're in a content process. I might further refine this code to only do it when a11y is actually active.

---

## Comment 1 by bugzilla@dblohm7.ca
*2016-05-18T16:58:43Z*

Created attachment 8753933
WIP

---

## Comment 2 by bugzilla@dblohm7.ca
*2016-07-18T21:51:04Z*

Created attachment 8772180
Bug 1273635: Enable alertable waits in content process main thread;

Review commit: https://reviewboard.mozilla.org/r/65056/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/65056/

---

## Comment 3 by bugzilla@dblohm7.ca
*2016-07-20T22:01:21Z*

Comment on attachment 8772180
Bug 1273635: Enable alertable waits in content process main thread;

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/65056/diff/1-2/

---

## Comment 4 by jmathies@mozilla.com
*2016-07-21T15:57:26Z*

Comment on attachment 8772180
Bug 1273635: Enable alertable waits in content process main thread;

https://reviewboard.mozilla.org/r/65056/#review62932

---

## Comment 5 by pulsebot@bmo.tld
*2016-07-27T18:16:10Z*

Pushed by aklotz@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/48d06bcb9c65
Enable alertable waits in content process main thread; r=jimm

---

## Comment 6 by pulsebot@bmo.tld
*2016-07-28T06:36:15Z*

Backout by ihsiao@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0d97ff06ef63
Backed out changeset 48d06bcb9c65 for Mochitest failures

---

## Comment 7 by ihsiao@mozilla.com
*2016-07-28T07:09:03Z*

I have backed this push out for Mochitest failures, e.g. Windows XP Mochitest failures from your push, https://treeherder.mozilla.org/logviewer.html#?job_id=1055273&repo=autoland#L3104
Please help to check the issues, thanks.

---

## Comment 8 by bugzilla@dblohm7.ca
*2016-07-28T21:56:08Z*

CoWaitForMultipleHandles in the child process IPC channel wait is failing with E_ACCESSDENIED on XP.

Why? We don't know. I can probably change this to just use WaitForMultipleObjectsEx instead.

---

## Comment 9 by bugzilla@dblohm7.ca
*2016-08-05T18:37:01Z*

Comment on attachment 8772180
Bug 1273635: Enable alertable waits in content process main thread;

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/65056/diff/2-3/

---

## Comment 10 by bugzilla@dblohm7.ca
*2016-08-05T18:40:19Z*

Try is taking > 48 hours. I disabled Windows XP for now.

---

## Comment 11 by bugzilla@dblohm7.ca
*2016-08-05T18:51:53Z*

Comment on attachment 8772180
Bug 1273635: Enable alertable waits in content process main thread;

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/65056/diff/3-4/

---

## Comment 12 by pulsebot@bmo.tld
*2016-08-05T18:54:10Z*

Pushed by aklotz@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/0372c7296be3
Enable alertable waits in content process main thread; r=jimm

---

## Comment 13 by philringnalda@gmail.com
*2016-08-07T06:47:06Z*

https://hg.mozilla.org/mozilla-central/rev/0372c7296be3

---

## Comment 14 by kwierso@gmail.com
*2016-08-08T23:49:22Z*

Bug 1293480 appears to have started with this patch's initial landing to autoland.

---

## Comment 15 by bugzilla@dblohm7.ca
*2016-08-15T18:08:58Z*

Created attachment 8781202
Follow-up - reset the channel's event

I mistakenly missed the fact that MessageChannel uses a manual-reset event. This patch brings WaitForSyncNotifyWithA11yRentry into sync with the other WaitFor* functions with respect to resetting the event and handling errors from the wait function.

---

## Comment 16 by bugzilla@dblohm7.ca
*2016-08-15T19:45:45Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=1e1b1bab46e9

---

## Comment 17 by bill.mccloskey@gmail.com
*2016-08-15T23:21:07Z*

Comment on attachment 8781202
Follow-up - reset the channel's event

Review of attachment 8781202:
-----------------------------------------------------------------

Could you please put an assertion somewhere that REQUIRE_A11Y_REENTRY and REQUIRE_DEFERRED_MESSAGE_PROTECTION aren't both set?

Also, does the a11y COM stuff ever cause a Win32 window in the child process to be created and somehow have its event loop attached to the main process?

---

## Comment 18 by bugzilla@dblohm7.ca
*2016-08-16T18:10:09Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=d210b682f07a
This is fixing the talos problem.

---

## Comment 19 by bugzilla@dblohm7.ca
*2016-08-16T18:12:17Z*

(In reply to Bill McCloskey (:billm) from comment #17)
> Comment on attachment 8781202
> Follow-up - reset the channel's event
> 
> Review of attachment 8781202:
> -----------------------------------------------------------------
> 
> Could you please put an assertion somewhere that REQUIRE_A11Y_REENTRY and
> REQUIRE_DEFERRED_MESSAGE_PROTECTION aren't both set?

Will do.

> 
> Also, does the a11y COM stuff ever cause a Win32 window in the child process
> to be created and somehow have its event loop attached to the main process?

There already is a window by virtue of the fact that we've always initialized our main thread in the single-threaded apartment. But it is not attached to anything.

---

## Comment 20 by bugzilla@dblohm7.ca
*2016-08-16T18:15:39Z*

Also, I specifically designed the a11y code to avoid sending a11y IPC through the Windows message pump. We're using the multithreaded apartment to send stuff to content background threads using MSRPC, and then forwarding those requests to the main thread via asynchronous procedure calls (hence the need for alertable waiting).

---

## Comment 21 by bill.mccloskey@gmail.com
*2016-08-16T20:00:43Z*

OK, cool.

---

## Comment 22 by bugzilla@dblohm7.ca
*2016-08-16T21:38:38Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/0e32b3372e2309fa7dc6b00f1a9e2fcf3ea763fc
Bug 1273635: Follow-up - ensure that MessageChannel's event is reset when signalled; r=jimm, billm

---

## Comment 23 by jmaher@mozilla.com
*2016-08-17T16:47:26Z*

this improves talos for damp on win7 by 3.28%:
https://treeherder.mozilla.org/perf.html#/alerts?id=2509

---

## Comment 24 by kwierso@gmail.com
*2016-08-17T23:41:29Z*

https://hg.mozilla.org/mozilla-central/rev/0e32b3372e23

---
