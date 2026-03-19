# Comments for MOZILLA-1132572

## Comment 0 by froydnj+bz@gmail.com
*2015-02-12T19:55:37Z*

Created attachment 8563572
netwerk-telemetry-races.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

There are a number of races shown in the attached log, all related to how the networking code records time stamps for reporting to telemetry.  I'm not sure how to make these atomic, and locking around recording them seems rather silly...

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by mcmanus@ducksong.com
*2015-02-12T20:23:01Z*

nathan, thanks. This one is more interesting..

it shows main thread things accessing channel timing information while the socket thread is changing it. That's a decidedly non-atomic data structure.

valentin said he'll look at it - very likely related to https://bugzilla.mozilla.org/show_bug.cgi?id=1079837

---

## Comment 2 by valentin.gosu@gmail.com
*2015-02-17T14:12:12Z*

Created attachment 8565405
Lock nsHttpTransaction.mLock when accessing nsHttpTransaction.mTimings

---

## Comment 3 by mcmanus@ducksong.com
*2015-02-17T18:14:44Z*

Comment on attachment 8565405
Lock nsHttpTransaction.mLock when accessing nsHttpTransaction.mTimings

Review of attachment 8565405:
-----------------------------------------------------------------

I think nsHttpTransaction:Timings() should also be locked.

::: netwerk/protocol/http/nsHttpTransaction.h
@@ +148,5 @@
>      }
>      void SetPushedStream(Http2PushedStream *push) { mPushedStream = push; }
>  
> +    // nsHttpChannel needs a lock to access the timing info from the main thread
> +    Mutex& GetMutexRef() { return mLock; }

This isn't a workable api.. callers have to get the mutex, lock it, and then know what data can be accessed. It made the channel code fragile.

I think we are better off with

a] a timings() method that gets a private lock and makes a copy of the structure. that can be used for the "channel is done with the transaction" code path that is make a copy through assignment anyhow

b] nsHttpTransaction accessors for the various members of timingStruct.. so they can handle the locking without doing a copy via method [a]

---

## Comment 4 by valentin.gosu@gmail.com
*2015-02-20T23:11:30Z*

Created attachment 8567363
Fix data race for nsHttpTransaction's timing info

---

## Comment 5 by mcmanus@ducksong.com
*2015-02-23T20:39:50Z*

Comment on attachment 8567363
Fix data race for nsHttpTransaction's timing info

Review of attachment 8567363:
-----------------------------------------------------------------

::: netwerk/protocol/http/nsHttpTransaction.cpp
@@ +708,5 @@
>          return NS_BASE_STREAM_CLOSED; // stop iterating
>  
> +    if (trans->TimingEnabled()) {
> +        if (trans->Timings().responseStart.IsNull()) {
> +            trans->SetResponseStart(TimeStamp::Now());

how about SetResponseStartOnce() ? That will avoid getting the lock twice.. which is both overhead and maybe racy.

This comment would apply to all of TimingStruct::Set* methods

@@ +1842,5 @@
>      }
>  }
>  
> +const TimingStruct
> +nsHttpTransaction::Timings() {

nit brace

non nit - I would have to read the asm (or google :)).. but I think this is making two copies of the TminigStruct.. one on the stack and then one into the lvalue.

Can't we just make it nsHttpTransaction::Timings(TimingStruct &outVal) ?

Alternatively, it looks like maybe only nsHttpChannel uses Timings() and it is really always accessing a single member of the structure.. so maybe we just need GetDomainLookupStart(), etc.. and can get rid of Timings() entirely.

---

## Comment 6 by valentin.gosu@gmail.com
*2015-02-24T02:42:38Z*

Created attachment 8568335
Fix data race for nsHttpTransaction's timing info

---

## Comment 7 by valentin.gosu@gmail.com
*2015-02-24T03:01:08Z*

(In reply to Patrick McManus [:mcmanus] from comment #5)
> Comment on attachment 8567363
> Fix data race for nsHttpTransaction's timing info
> 
> Review of attachment 8567363:
> -----------------------------------------------------------------
> 
> ::: netwerk/protocol/http/nsHttpTransaction.cpp
> @@ +708,5 @@
> >          return NS_BASE_STREAM_CLOSED; // stop iterating
> >  
> > +    if (trans->TimingEnabled()) {
> > +        if (trans->Timings().responseStart.IsNull()) {
> > +            trans->SetResponseStart(TimeStamp::Now());
> 
> how about SetResponseStartOnce() ? That will avoid getting the lock twice..
> which is both overhead and maybe racy.
> 
> This comment would apply to all of TimingStruct::Set* methods
> 

I added a default bool onlyIfNull = false parameter to the set methods.

> non nit - I would have to read the asm (or google :)).. but I think this is
> making two copies of the TminigStruct.. one on the stack and then one into
> the lvalue.
> 
> Can't we just make it nsHttpTransaction::Timings(TimingStruct &outVal) ?
> 

According to this it seems it should be just fine: http://stackoverflow.com/a/4986802
Also it's a little less verbose. But I can change it if you prefer it like that :)

> Alternatively, it looks like maybe only nsHttpChannel uses Timings() and it
> is really always accessing a single member of the structure.. so maybe we
> just need GetDomainLookupStart(), etc.. and can get rid of Timings()
> entirely.

It's also accessed in OnStopRequest, where it copies the entire TimingStruct.

---

## Comment 8 by mcmanus@ducksong.com
*2015-02-24T14:01:36Z*

(In reply to Valentin Gosu [:valentin] from comment #7)
> 
> According to this it seems it should be just fine:
> http://stackoverflow.com/a/4986802

interesting - thanks for doing the homework

---

## Comment 9 by froydnj+bz@gmail.com
*2015-02-24T14:17:56Z*

(In reply to Patrick McManus [:mcmanus] from comment #8)
> (In reply to Valentin Gosu [:valentin] from comment #7)
> > 
> > According to this it seems it should be just fine:
> > http://stackoverflow.com/a/4986802
> 
> interesting - thanks for doing the homework

That's a very different use-case from what you're doing here, though.  With a std::vector<>, you really don't want to copy all the allocated memory (and the contained things, if they were more complicated than ints), and moving just a couple pointers around is a lot cheaper.  For TimingStruct, a move is essentially equivalent to a copy (possibly even more expensive, if you null out the members of the TimingStruct you move'd from).

---

## Comment 10 by valentin.gosu@gmail.com
*2015-02-24T16:29:51Z*

Right, the move operators aren't really useful for a struct of this size, but the return-value-optimizations should ensure that only one copy is performed.
Patrick, is that acceptable overhead, or would you rather we had Getters for every timing field?

---

## Comment 11 by valentin.gosu@gmail.com
*2015-02-24T17:36:43Z*

(In reply to Valentin Gosu [:valentin] from comment #10)
> Right, the move operators aren't really useful for a struct of this size,
> but the return-value-optimizations should ensure that only one copy is
> performed.
> Patrick, is that acceptable overhead, or would you rather we had Getters for
> every timing field?

Answering my own question: In bug 1123920 I need to get requestStart in OnTransportStatus, which gets called several times, so the additional overhead is probably unfortunate there.

Sorry for the extra bugmail :)

---

## Comment 12 by valentin.gosu@gmail.com
*2015-02-25T00:49:02Z*

Created attachment 8568886
Fix data race for nsHttpTransaction's timing info

---

## Comment 13 by valentin.gosu@gmail.com
*2015-02-25T18:26:17Z*

Try:
https://treeherder.mozilla.org/#/jobs?repo=try&revision=5ac031a44452

Inbound:
https://hg.mozilla.org/integration/mozilla-inbound/rev/924e81b9fbf5

---

## Comment 14 by kwierso@gmail.com
*2015-02-26T01:22:16Z*

https://hg.mozilla.org/mozilla-central/rev/924e81b9fbf5

---

## Comment 15 by valentin.gosu@gmail.com
*2015-03-12T14:47:14Z*

Created attachment 8576678
[Beta] Fix data race for nsHttpTransaction's timing info

---

## Comment 16 by lmandel@mozilla.com
*2015-03-12T17:17:48Z*

Comment on attachment 8568886
Fix data race for nsHttpTransaction's timing info

Approving for Aurora as a prereq of bug 1123920. Approval request in bug 1123920 comment 21. Aurora+

---

## Comment 17 by lmandel@mozilla.com
*2015-03-12T17:22:36Z*

Comment on attachment 8576678
[Beta] Fix data race for nsHttpTransaction's timing info

Required as prereq for bug 1123920. See bug 1123920 comment 21 for uplift request.

---

## Comment 18 by ryanvm@gmail.com
*2015-03-13T02:28:55Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/2a03194aed0e

---

## Comment 19 by ryanvm@gmail.com
*2015-03-16T15:20:23Z*

https://hg.mozilla.org/releases/mozilla-b2g37_v2_2/rev/ee290d245921

---
