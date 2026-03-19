# Comments for MOZILLA-1275582

## Comment 0 by jseward@acm.org
*2016-05-25T14:39:16Z*

STR currently unknown.  This was reported 5 times when using a TSan-enabled
build of m-c for general surfing for around half an hour, with 12 tabs.
I will endeavour to find repeatable STR.

From the thread names involved ...

  Thread T29 'SSL Cert #13' (tid=13287, running)
  Thread T73 'SSL Cert #12' (tid=13284, running)

... I'd guess that there are multiple instances of some worker thread to do
with SSL Certs, and they are racing each other.  Only a guess though.

---

## Comment 1 by jseward@acm.org
*2016-05-25T14:43:25Z*

Created attachment 8756384
race-SHA1_End

TSan's report (one of 5)

---

## Comment 2 by ttaubert@mozilla.com
*2016-05-26T10:36:34Z*

The culprit seems to be here:

https://hg.mozilla.org/mozilla-central/annotate/8d0aadfe7da7/security/pkix/lib/pkixocsp.cpp#l768

---

## Comment 3 by jseward@acm.org
*2016-05-26T11:34:05Z*

Yes, that global variable is passed along the following chain of calls

  MatchKeyHash
    KeyHash
      mozilla::psm::OCSPVerificationTrustDomain::DigestBuf
        mozilla::psm::NSSCertDBTrustDomain::DigestBuf
          DigestBufNSS
            PK11_HashBuf
              PK11_DigestFinal
                NSC_DigestFinal
                  SHA1_End
                    SHA1_End

and SHA1_End (the second one) writes the computed SHA1 into it.  Hence
the write-after-write race.

---

## Comment 4 by jseward@acm.org
*2016-05-26T11:36:46Z*

In a bit of random surfing for roughly 5 minutes with a profile containing
around 100 tabs, this was the third most commonly reported race in code 
under our control:

sewardj@dundee:~/MOZ/MC-RACE$ ../SCRIPTS/summarise_races.sh spew-44-10-tsan-surfing-without 
     11 js/src/gc/Barrier.h:450 in unbarrieredGet
      5 js/src/jsgc.h:1068 in isForwarded
      3 security/nss/lib/freebl/sha_fast.c:176 in SHA1_End  <-------------------
      3 js/src/jsgc.cpp:2349 in onScriptEdge
      1 netwerk/cache2/CacheEntry.cpp:557 in ReopenTruncated
      1 netwerk/cache2/CacheEntry.cpp:1217 in OpenOutputStreamInternal
      1 js/src/vm/Shape.h:753 in inDictionary
      1 js/src/vm/Runtime.cpp:854 in JSRuntime::setUsedByExclusiveThread(JS::Zone*)
      1 js/src/vm/ObjectGroup.h:95 in clasp
      1 js/src/jspubtd.h:164 in isHeapBusy
      1 js/src/jsobj.h:122 in getClass
      1 js/src/jsgc.cpp:5858 in AutoTraceSession
      1 js/src/jsgc.cpp:2365 in onBaseShapeEdge
      1 ff-O1-linux64-tsan/dist/include/mozilla/gfx/Types.h:271 in Color
      1 deadlock) nsprpub/pr/src/pthreads/ptsynch.c:177 in PR_Lock

---

## Comment 5 by jseward@acm.org
*2016-05-26T11:46:46Z*

Created attachment 8756810
bug1275582-1.cset

The obvious fix is to make this stack-local, hence thread-local.
It's only 20 bytes so there's no harm in that.  I don't understand
why it wasn't stack local to begin with.

Who can review / comment on this?

I do have one concern with this fix, which is that it leaves the
computed SHA1 sum on the stack below the stack pointer after the
function returns, where it could potentially be read by an attacker.
Is that of concern?  I guess it would be possible to zero out the
buffer before MatchKeyHash returns.  That would be easy and cheap
to do; my only concern with that is that the zeroing out would be
dead stores from the point of view of "legitimate C++ semantics" and
so a sufficiently clever compiler might optimise it away.

---

## Comment 6 by ttaubert@mozilla.com
*2016-05-26T12:08:57Z*

Comment on attachment 8756810
bug1275582-1.cset

Review of attachment 8756810:
-----------------------------------------------------------------

David can review this I hope, it looks good to me.

---

## Comment 7 by ttaubert@mozilla.com
*2016-05-26T12:10:25Z*

(In reply to Julian Seward [:jseward] from comment #5)
> I do have one concern with this fix, which is that it leaves the
> computed SHA1 sum on the stack below the stack pointer after the
> function returns, where it could potentially be read by an attacker.

I don't think this matters. It's the digest of the OCSP responder's public key which is transferred over HTTP anyway.

---

## Comment 8 by dkeeler@mozilla.com
*2016-05-26T17:22:54Z*

Comment on attachment 8756810
bug1275582-1.cset

Review of attachment 8756810:
-----------------------------------------------------------------

::: security/pkix/lib/pkixocsp.cpp
@@ +764,5 @@
>  {
>    if (keyHash.GetLength() != SHA1_DIGEST_LENGTH)  {
>      return Result::ERROR_OCSP_MALFORMED_RESPONSE;
>    }
> +  uint8_t hashBuf[SHA1_DIGEST_LENGTH] = { 0 };

We don't need the initializer, but otherwise LGTM.

---

## Comment 9 by jseward@acm.org
*2016-05-27T05:49:43Z*

(In reply to David Keeler [:keeler] (use needinfo?) from comment #8)
> We don't need the initializer, but otherwise LGTM.

Thanks.  Is it OK to land this in the normal way, or do I need any
special precautions?

---

## Comment 10 by dkeeler@mozilla.com
*2016-05-27T16:37:16Z*

According to https://wiki.mozilla.org/Security/Bug_Approval_Process since this is sec-moderate, you can go ahead and land like normal. It would be nice to uplift this as far as possible, too.

---

## Comment 11 by cbook@mozilla.com
*2016-05-31T12:33:06Z*

https://hg.mozilla.org/mozilla-central/rev/062aa1bd5487

---

## Comment 12 by ttaubert@mozilla.com
*2016-06-01T10:00:10Z*

Comment on attachment 8756810
bug1275582-1.cset

Approval Request Comment
[Feature/regressing bug #]: (long-standing)
[User impact if declined]: OCSP verification might fail on very rare occasions?
[Describe test coverage new/current, TreeHerder]: Lots of OCSP tests, not for this specific threading issue though.
[Risks and why]: Risk is low, a very tiny change.
[String/UUID change made/needed]: None.

---

## Comment 13 by sledru@mozilla.com
*2016-06-01T11:58:06Z*

Comment on attachment 8756810
bug1275582-1.cset

Fix a race condition, taking it.
Probably too late for beta..

---

## Comment 14 by ttaubert@mozilla.com
*2016-06-01T12:04:00Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/bf4d710c80531aa2c170f076716513e69206b05d

---

## Comment 15 by rkothari@mozilla.com
*2016-06-01T16:32:54Z*

Comment on attachment 8756810
bug1275582-1.cset

At this point in RC week, we are only taking fixes for issues that could lead to dot releases and this issue does not seem to meet the bar.

---
