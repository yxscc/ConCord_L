# Comments for MOZILLA-942118

## Comment 0 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-22T13:20:33Z*

After looking at the locking code of mMonitor in ipc/glue/MessageChannel, there is a couple of call sites where we are making use of mListener while holding a lock on mMonitor.

---

## Comment 1 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-22T13:21:05Z*

ipc/glue/MessageChannel.cpp:1305:    mListener->OnProcessingError(MsgDropped);
  ipc/glue/MessageChannel.cpp:233:   ReportConnectionError("MessageChannel");
    -> called under lock, took at ipc/glue/MessageChannel.cpp:230
    --> possible issue

  ipc/glue/MessageChannel.cpp:257:   ReportConnectionError("MessageChannel");
    -> called under lock, took at ipc/glue/MessageChannel.cpp:255
    --> possible issue

  ipc/glue/MessageChannel.cpp:494:   ReportConnectionError("MessageChannel::SendAndWait");
    ipc/glue/MessageChannel.cpp:479  if (!SendAndWait(aMsg, aReply))
      -> called under lock, took at ipc/glue/MessageChannel.cpp:470
      --> possible issue

  ipc/glue/MessageChannel.cpp:514:   ReportConnectionError("MessageChannel::SendAndWait");
    ipc/glue/MessageChannel.cpp:479  if (!SendAndWait(aMsg, aReply))
      -> called under lock, took at ipc/glue/MessageChannel.cpp:470
      --> possible issue at least for the first iteration of loop

  ipc/glue/MessageChannel.cpp:575:   ReportConnectionError("MessageChannel::Call");
    -> called under lock, took at ipc/glue/MessageChannel.cpp:573
    --> possible issue

  ipc/glue/MessageChannel.cpp:602:   ReportConnectionError("MessageChannel::InterruptCall");
    -> called under lock, took at ipc/glue/MessageChannel.cpp:573
    --> possible issue at least for the first iteration of loop
    
  ipc/glue/MessageChannel.cpp:833:   ReportConnectionError("MessageChannel::OnMaybeDequeueOne");
    ipc/glue/MessageChannel.cpp:869: if (!DequeueOne(&recvd))
      -> called under lock, took at ipc/glue/MessageChannel.cpp:868
      --> possible issue

---

## Comment 2 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-22T14:09:06Z*

On all those call sites, I see only one set:
  ipc/glue/MessageChannel.cpp:233:   ReportConnectionError("MessageChannel");
  ipc/glue/MessageChannel.cpp:257:   ReportConnectionError("MessageChannel");
  ipc/glue/MessageChannel.cpp:575:   ReportConnectionError("MessageChannel::Call");
  ipc/glue/MessageChannel.cpp:602:   ReportConnectionError("MessageChannel::InterruptCall");
  ipc/glue/MessageChannel.cpp:833:   ReportConnectionError("MessageChannel::OnMaybeDequeueOne");
  ipc/glue/MessageChannel.cpp:494:   ReportConnectionError("MessageChannel::SendAndWait");
  ipc/glue/MessageChannel.cpp:514:   ReportConnectionError("MessageChannel::SendAndWait");

    -> This set of call sites must perform a MonitorAutoLock() before callong ReportConnectionError() because they are referring to the Connected() method, which makes use of mMonitor.

In other words, every ReportConnectionError() call MUST NOT have a lock on mMonitor(), but all those have one because of Connected() being called just before.

---

## Comment 3 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-22T14:15:34Z*

In fast, those call sides are also concerned:

  ipc/glue/MessageChannel.cpp:664:   ReportConnectionError("MessageChannel::DispatchMessage");
  ipc/glue/MessageChannel.cpp:722:   ReportConnectionError("MessageChannel::DispatchInterruptMessage");
  ipc/glue/MessageChannel.cpp:775:   ReportConnectionError("MessageChannel::DispatchUrgentMessage");
  ipc/glue/MessageChannel.cpp:812:   ReportConnectionError("MessageChannel::DispatchRPCMessage");

The structure for those is:
     {
         // In order to send the parent RPC messages and guarantee it will
         // wake up, we must re-use its transaction.
         AutoEnterRPCTransaction transaction(this, recvd);
 
         MonitorAutoUnlock unlock(*mMonitor);
         DispatchUrgentMessage(*recvd);
     }
     if (!Connected()) {
         ReportConnectionError("MessageChannel::DispatchUrgentMessage");
         return false;
     }

So we unlock mMonitor in its scope, meaning we re-lock it when we call Connected(). So we still have the lock on ReportConnectionError call.

---

## Comment 4 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-22T14:20:45Z*

The MaybeHandleError() method does the same kind of mListener call, but it is always called under an explicit MonitorAutoUnlock.

---

## Comment 5 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-23T10:31:08Z*

I've tested my patch against try, everything is green: https://tbpl.mozilla.org/?tree=Try&rev=4c2edea8fb28

---

## Comment 6 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-23T10:33:01Z*

Created attachment 8337230
0001-Bug-942118-Ensure-that-we-call-MessageChannel-Report.patch

---

## Comment 7 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-25T15:43:27Z*

Created attachment 8337760
locks.png

Please find attached an explanatory graph of the locking.

---

## Comment 8 by lissyx+mozillians@lissyx.dyndns.org
*2013-11-25T15:46:40Z*

Created attachment 8337763
locks.png

---

## Comment 9 by bent.mozilla@gmail.com
*2013-12-07T02:11:50Z*

Comment on attachment 8337230
0001-Bug-942118-Ensure-that-we-call-MessageChannel-Report.patch

Review of attachment 8337230:
-----------------------------------------------------------------

::: ipc/glue/MessageChannel.cpp
@@ +233,1 @@
>          ReportConnectionError("MessageChannel");

All of this looks right to me but I wonder if we can't make it cleaner.

Can we add |mMonitor->AssertCurrentThreadOwns()| to the beginning of ReportConnectionError, then add the |MonitorAutoUnlock unlock(*mMonitor);| there?

---

## Comment 10 by lissyx+mozillians@lissyx.dyndns.org
*2013-12-07T10:39:22Z*

(In reply to ben turner [:bent] (use the needinfo? flag!) from comment #9)
> Comment on attachment 8337230
> 0001-Bug-942118-Ensure-that-we-call-MessageChannel-Report.patch
> 
> Review of attachment 8337230:
> -----------------------------------------------------------------
> 
> ::: ipc/glue/MessageChannel.cpp
> @@ +233,1 @@
> >          ReportConnectionError("MessageChannel");
> 
> All of this looks right to me but I wonder if we can't make it cleaner.
> 
> Can we add |mMonitor->AssertCurrentThreadOwns()| to the beginning of
> ReportConnectionError, then add the |MonitorAutoUnlock unlock(*mMonitor);|
> there?

I was not sure it would be the correct way to deal with it, since we perform lock/unlocking before calling functions at all the other call sites. But if you prefer it this way, and since I see no callpath where it would not be valid, I'll update the patch :)

---

## Comment 11 by lissyx+mozillians@lissyx.dyndns.org
*2013-12-11T08:42:55Z*

Created attachment 8345743
0001-Bug-942118-Ensure-that-we-call-MessageChannel-Report.patch

Please find attached an updated version of the patch that addresses your comments.

The Try instance is available at https://tbpl.mozilla.org/?tree=Try&rev=3592891d1b2b

---

## Comment 12 by bent.mozilla@gmail.com
*2013-12-11T17:41:57Z*

Comment on attachment 8345743
0001-Bug-942118-Ensure-that-we-call-MessageChannel-Report.patch

Review of attachment 8345743:
-----------------------------------------------------------------

Looks great, thanks!

---

## Comment 13 by lissyx+mozillians@lissyx.dyndns.org
*2014-01-10T13:46:04Z*

Looks like this one has been forgotten :)

---

## Comment 14 by ryanvm@gmail.com
*2014-01-10T13:59:00Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/ee221e1e179f

---

## Comment 15 by ryanvm@gmail.com
*2014-01-10T19:55:14Z*

https://hg.mozilla.org/mozilla-central/rev/ee221e1e179f

---
