# Comments for MOZILLA-1189698

## Comment 0 by neil@httl.net
*2015-07-31T10:04:21Z*

Created attachment 8641606
Stack backtrace

I have an add-on that invokes the nsISound API at certain times, however as of late it has become very crashy. Looking at the stack frames, I notice that the thread that nsSound is trying to shut down is already nullptr in the nsSound instance, and the value of "this" in the next lower frame points to deleted memory, so what I assume happened is that the sound releaser got dispatched while the main thread was trying to shut down the player thread. This would have caused the call to shutdown to fail, but the sound code doesn't check that.

---

## Comment 1 by neil@httl.net
*2015-07-31T13:18:57Z*

Created attachment 8641653
Proposed patch

By moving the value of mPlayerThread into a local the function becomes reentrant.

---

## Comment 2 by jmathies@mozilla.com
*2015-07-31T13:41:59Z*

Comment on attachment 8641653
Proposed patch

Review of attachment 8641653:
-----------------------------------------------------------------

::: widget/windows/nsSound.cpp
@@ +124,5 @@
>  
>  void nsSound::ShutdownOldPlayerThread()
>  {
> +  nsCOMPtr<nsIThread> playerThread(mPlayerThread.forget());
> +  if (playerThread)

nit - brace me

---

## Comment 3 by neil@httl.net
*2015-08-01T13:04:07Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a48677d48570

---

## Comment 4 by cbook@mozilla.com
*2015-08-03T12:05:19Z*

https://hg.mozilla.org/mozilla-central/rev/a48677d48570

---
