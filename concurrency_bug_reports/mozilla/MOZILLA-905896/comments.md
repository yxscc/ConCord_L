# Comments for MOZILLA-905896

## Comment 0 by dvander@alliedmods.net
*2013-08-16T02:33:13Z*

Created attachment 791083
timeouts.patch

Whether this approach will be good long-term is unknown - we may want to have a slow-script dialog, or to allow the child process to continue, or have a timeout backoff. For now let's see what happens if we just kill the process, since that's strictly better than a UI deadlock.

I put the logic in RPCChannel.cpp since ContentParent doesn't have access to RPCChannel, but it feels gross... if you prefer I could just static cast and hook ShouldContinueFromReplyTimeout in ContentParent.

---

## Comment 1 by cjones.bugs@gmail.com
*2013-08-20T00:32:09Z*

Comment on attachment 791083
timeouts.patch

>diff --git a/ipc/glue/RPCChannel.cpp b/ipc/glue/RPCChannel.cpp
>--- a/ipc/glue/RPCChannel.cpp
>+++ b/ipc/glue/RPCChannel.cpp
>@@ -634,11 +634,41 @@ RPCChannel::OnChannelErrorFromLink()
>     mMonitor->AssertCurrentThreadOwns();
> 
>     if (0 < StackDepth())
>         NotifyWorkerThread();
> 
>     SyncChannel::OnChannelErrorFromLink();
> }
> 
>+static bool sCheckedForDebuggingChildProcess = false;
>+static bool sDebuggingChildProcesses = false;

Nit:

  static enum { UNKNOWN, NOT_DEBUGGING, DEBUGGING } sDebuggingChildren;

or something to that effect.

>+bool
>+RPCChannel::ShouldContinueFromTimeout()

I don't understand why we're overriding this.  In the PContent case,
the only way the parent will block on the child is through urgent
messages, so the SyncChannel::ShouldContinueFromTimeout()
implementation seems fine for now.  If we need something fancier down
the road, I'd rather expose the "IPC stack" to the
ShouldContinueFromReplyTimeout() hook in actors than bake that kind
of logic into the IPC layer.

Thanks for the test :).

---

## Comment 2 by dvander@alliedmods.net
*2013-08-21T01:25:16Z*

Created attachment 793244
v2

w/ nits fixed

---

## Comment 3 by cjones.bugs@gmail.com
*2013-08-21T16:13:30Z*

Comment on attachment 793244
v2

>diff --git a/dom/ipc/ContentParent.cpp b/dom/ipc/ContentParent.cpp

>+bool
>+ContentParent::ShouldContinueFromReplyTimeout()
>+{
>+  // The only time ContentParent sends blocking messages is for CPOWs, so
>+  // timeouts should only ever occur in electrolysis-enabled sessions.

If there's some pref where pref <=> CPOWs enabled, it would be nice to
assert that here.

>diff --git a/ipc/glue/SyncChannel.cpp b/ipc/glue/SyncChannel.cpp

>+    static enum { UNKNOWN, NOT_DEBUGGING, DEBUGGING } sDebuggingChildren = UNKNOWN;

No need for the UNKNOWN, but I don't mind being explicit about the init.

r=me, would be nice to get CPOW assertion in.

---

## Comment 4 by cjones.bugs@gmail.com
*2013-08-21T16:15:02Z*

(In reply to Chris Jones [:cjones] [:warhammer] from comment #3)
> >+    static enum { UNKNOWN, NOT_DEBUGGING, DEBUGGING } sDebuggingChildren = UNKNOWN;
> 
> No need for the UNKNOWN, but I don't mind being explicit about the init.

No need for the | = UNKNOWN| init, I meant.  But I don't mind.

---

## Comment 5 by dvander@alliedmods.net
*2013-08-27T04:57:59Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/f3dce1d8c04f

---

## Comment 6 by emorley@mozilla.com
*2013-08-27T14:20:15Z*

https://hg.mozilla.org/mozilla-central/rev/f3dce1d8c04f

---
