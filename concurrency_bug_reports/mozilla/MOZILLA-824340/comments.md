# Comments for MOZILLA-824340

## Comment 0 by neil@httl.net
*2012-12-23T12:36:36Z*

Created attachment 695299
thread apply all bt

I created a DMD-enabled build and it deadlocked while restoring my session.

Thread 1 was doing something with fonts that was causing an shlib to be released. This locks the internal list of loaded libraries, but also calls free, which of course DMD tries to track, and needs to lock its mutex to do so.

Thread 4 was trying to allocate memory, so DMD had locked its mutex, and then tried to walk the stack, which internally needs the list of loaded libraries.

---

## Comment 1 by n.nethercote@gmail.com
*2012-12-23T23:43:26Z*

Created attachment 695371
DMD: fix a deadlock when getting stack traces.

Thanks for the clear analysis, Neil.

We have some existing windows-only code to protect against this case.  Clearly
it's needed on other platforms.  This patch does that.

(trace-malloc has similar deadlock-avoidance code enabled on all platforms,
and when transferring it to DMD it got made Windows-only because the comment
only mentioned Windows!)

---

## Comment 2 by n.nethercote@gmail.com
*2012-12-23T23:44:39Z*

Comment on attachment 695371
DMD: fix a deadlock when getting stack traces.

Review of attachment 695371:
-----------------------------------------------------------------

Neil, can you test this patch?  Thanks.

---

## Comment 3 by justin.lebar+bug@gmail.com
*2012-12-24T01:19:56Z*

Comment on attachment 695371
DMD: fix a deadlock when getting stack traces.

Can't argue with this.

---

## Comment 4 by n.nethercote@gmail.com
*2012-12-24T02:09:02Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/eb1a9250d68a

---

## Comment 5 by ryanvm@gmail.com
*2012-12-24T13:16:29Z*

https://hg.mozilla.org/mozilla-central/rev/eb1a9250d68a

---
