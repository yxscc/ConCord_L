# Comments for MOZILLA-1152047

## Comment 0 by honzab.moz@firemni.cz
*2015-04-07T20:27:49Z*

NtWaitForSingleObject
ntdll.dll@0x1e1d6
RtlpEnterCriticalSectionContended
RtlpEnterCriticalSectionContended
PR_Lock
mozilla::net::nsWSAdmissionManager::GetSessionCount(int&)
mozilla::net::WebSocketChannel::StopSession(nsresult)
mozilla::net::WebSocketChannel::ReleaseSession()
mozilla::net::WebSocketChannel::ProcessInput(unsigned char*, unsigned int)
mozilla::net::WebSocketChannel::OnInputStreamReady(nsIAsyncInputStream*)
nsInputStreamReadyEvent::Run()
nsThread::ProcessNextEvent(bool, bool*)
NS_ProcessNextEvent(nsIThread*, bool)
nsSocketTransportService::Run()

https://crash-stats.mozilla.com/report/index/5acfd3bf-631b-46fd-b67b-731e42150407#allthreads, thread 9 
https://crash-stats.mozilla.com/report/index/73b21efe-1098-4285-b57d-771342150402#allthreads, thread 8

---

## Comment 1 by mcmanus@ducksong.com
*2015-04-08T15:00:19Z*

hm. any ideas on what would cause this honza? The stacks don't actually show anything else holding that lock and its only ever used as an AutoLock.

StaticMutex.h does say this though

 * The same caveats that apply to StaticAutoPtr apply to StaticMutex.  In
 * particular, do not use StaticMutex as a stack variable or a class instance
 * variable, because this class relies on the fact that global variablies are
 * initialized to 0 in order to initialize mMutex.  It is only safe to use
 * StaticMutex as a global or static variable.

sLock is defined as a static member of a new'd object (a singleton that is lazy allocated). I wonder if the compiler trips up on that?

It would be easy enough to make sLock be genuinely global and static.

---

## Comment 2 by honzab.moz@firemni.cz
*2015-04-08T15:55:48Z*

I have seen happening this when the lock is reentered during a single stack, not necessarily during the one where the deadlock occurred.  When you reenter the lock, it gets into a bad state that later leads to a deadlock.

---

## Comment 3 by michal.novotny@gmail.com
*2015-05-13T14:29:05Z*

Created attachment 8605261
fix

(In reply to Patrick McManus [:mcmanus] from comment #1)
> sLock is defined as a static member of a new'd object (a singleton that is
> lazy allocated). I wonder if the compiler trips up on that?

This shouldn't be a problem, see http://stackoverflow.com/questions/1421671/when-are-static-c-class-members-initialized

Honza's theory might be right. Methods nsWSAdmissionManager::ConditionallyConnect(), nsWSAdmissionManager::OnConnected() and nsWSAdmissionManager::OnStopSession() can end up calling WebSocketChannel::BeginOpen() while holding the lock and if WebSocketChannel::BeginOpen() fails the lock is reentered in nsWSAdmissionManager::GetSessionCount(). I.e. the potential callstack is:

  nsWSAdmissionManager::GetSessionCount << lock
  WebSocketChannel::StopSession
  WebSocketChannel::AbortSession
  WebSocketChannel::BeginOpen
  FailDelayManager::DelayOrBegin
  FailDelayManager::ConnectNext
  nsWSAdmissionManager::OnStopSession  << lock

---

## Comment 4 by mcmanus@ducksong.com
*2015-05-15T21:26:55Z*

Comment on attachment 8605261
fix

Review of attachment 8605261:
-----------------------------------------------------------------

nice analysis!

---

## Comment 5 by pulsebot@bmo.tld
*2015-05-19T09:36:27Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/40155ce1f054

---

## Comment 6 by cbook@mozilla.com
*2015-05-20T13:59:23Z*

https://hg.mozilla.org/mozilla-central/rev/40155ce1f054

---

## Comment 7 by ehenry@mozilla.com
*2015-06-14T00:38:33Z*

Honza should this also get uplifted to aurora? Did it affect 39 at all? Thanks.

---

## Comment 8 by honzab.moz@firemni.cz
*2015-06-22T09:54:11Z*

Same here.  Dragana, can you request approvals?

---

## Comment 9 by ehenry@mozilla.com
*2015-06-22T17:08:21Z*

It's too late for 39 at this point unless we want to do an RC2. I still don't know if this affects 39. 
The fix could still make it into 40.

---

## Comment 10 by dd.mozilla@gmail.com
*2015-06-23T21:01:04Z*

I will needinfo Michal it is his bug

---

## Comment 11 by michal.novotny@gmail.com
*2015-06-24T17:55:53Z*

(In reply to Liz Henry (:lizzard) from comment #9)
> It's too late for 39 at this point unless we want to do an RC2. I still
> don't know if this affects 39. 
> The fix could still make it into 40.

Yes, 39 should be affected. But this fix introduced a new problem that was fixed in 1170645, so we would need to uplift that too. Anyway, I didn't see any crash report on the crash-stats for this bug, so I'm not sure how critical this problem really is.

---

## Comment 12 by sledru@mozilla.com
*2015-06-26T01:58:23Z*

Michael, can we have the uplift request to aurora? thanks

---

## Comment 13 by michal.novotny@gmail.com
*2015-06-26T17:04:44Z*

Comment on attachment 8605261
fix

Approval Request Comment
[Feature/regressing bug #]: don't know
[User impact if declined]: potential deadlock
[Describe test coverage new/current, TreeHerder]: there are websocket tests that should cover this code path
[Risks and why]: low as long as this lands together with 1170645 which fixed another problem introduced by this patch
[String/UUID change made/needed]: none

---

## Comment 14 by sledru@mozilla.com
*2015-06-26T17:11:13Z*

Comment on attachment 8605261
fix

Improve the stability, taking it.
Taking also Bug 1170645

---

## Comment 15 by ryanvm@gmail.com
*2015-06-26T18:28:56Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/9d730445138d

---
