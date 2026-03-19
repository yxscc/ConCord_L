# Comments for MOZILLA-1651449

## Comment 0 by twsmith@mozilla.com
*2020-07-08T18:49:34Z*

Created attachment 9162257
Detailed Crash Information

The attached crash information was detected by ThreadSanitizer while opening youtube.com and waiting for the page to load on mozilla-central 20200708-34fb169ef962. Marking this as s-s to be safe.

### General information about TSan reports

#### Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.

#### Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.

#### False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

#### Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in `mozglue/build/TsanOptions.cpp`. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by dveditz@mozilla.com
*2020-07-09T17:22:46Z*

Looks like this runnable changed recently. Is this related?

---

## Comment 2 by dveditz@mozilla.com
*2020-07-09T17:23:19Z*

Apparently using TSAN on this code is also fairly recent so it might be pre-existing

---

## Comment 3 by dothayer@mozilla.com
*2020-07-09T17:37:07Z*

I would be surprised if this is related? The runnable only changed insofar as we now bail out of this runnable for performance reasons if we're shutting down (as indicated by an atomic boolean). That boolean does not appear to be what we're racing on, so I can't see a way for my patch to have caused this - though maybe I'm misunderstanding something.

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2020-07-23T12:12:12Z*

The severity field is not set for this bug.
:jcj, could you have a look please?

For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#workflow.2Fno_severity.py).

---

## Comment 5 by jc@insufficient.coffee
*2020-07-28T20:32:05Z*

The core problem here is that `CERTCertificate` types are not threadsafe and cannot be shared across threads. The `SaveIntermediateCerts` method constructs a shallow copy of the to-be-imported intermediates like this:

```cpp
  for (CERTCertListNode* node = CERT_LIST_HEAD(certList);
       !CERT_LIST_END(node, certList); node = CERT_LIST_NEXT(node)) {
    //...
    UniqueCERTCertificate certHandle(CERT_DupCertificate(node->cert));
    if (CERT_AddCertToListTail(intermediates.get(), certHandle.get()) !=
        SECSuccess) {
      // If this fails, we're probably out of memory. Just return.
      return;
    }
    certHandle.release();  // intermediates now owns the reference
    numIntermediates++;
  }
````

but while releasing the UniqueCERTCertificate ensures that we don't leak memory, it doesn't change that `CERT_DupCertificate` makes a shallow copy. Because of that, it's possible for multiple simultaneous executions of the `importCertsRunnable` to collide, in the event that they contain a reference to the same CERTCertifcate and get unlucky.

NSS is not really all that thread-performant, particularly in its database implementation, so the simplest fix here would be to ensure that there's mutual exclusion between `importCertsRunnable`s. Another option would be to change the use of `CERT_DupCertificate` to something that will produce a deep copy, most likely `CERT_DecodeDERCertificate(node->cert->derCert, PR_FALSE, NULL)` or such a variant.

As it lies now though, this isn't something fixable directly in NSS, though perhaps we should introduce a `CERT_DupCertificate_Deep` method or something. I'm going to move this back to PSM for Dana to analyze further.

---

## Comment 6 by dkeeler@mozilla.com
*2020-08-05T18:25:59Z*

Created attachment 9168239
Bug 1651449 - rework intermediate caching to make use of nsNSSComponent's background task queue r?kjacobs,rmf


nsNSSComponent has a background task queue that can be used for importing
intermediates from TLS connections instead of using the certificate
verification thread pool.

This patch also addresses places where PSM was directly accessing the isperm
member of CERTCertificate, which is protected by a lock.

---

## Comment 7 by aryx.bugmail@gmx-topmail.de
*2020-08-09T20:28:25Z*

https://hg.mozilla.org/integration/autoland/rev/323e4aecc563981f5090ef9a01888888987f75f5

---

## Comment 8 by dkeeler@mozilla.com
*2020-08-10T21:11:05Z*

https://hg.mozilla.org/mozilla-central/rev/323e4aecc563981f5090ef9a01888888987f75f5

---

## Comment 9 by ryanvm@gmail.com
*2020-08-12T20:35:58Z*

Looks like this affects at least Beta (where it backports cleanly as-is), but it's not as clear to me whether ESR78 is also affected (doesn't backport cleanly there). Can you please nominate for approval when you get a chance, Dana? And attach a rebased patch for ESR78 if needed.

---

## Comment 10 by dkeeler@mozilla.com
*2020-08-13T00:06:37Z*

Created attachment 9169718
Bug 1651449 - rework intermediate caching to use a serial background task queue (for ESR78) r=kjacobs,rmf


nsNSSComponent now has a background task queue that is used for importing
intermediates from TLS connections instead of using the certificate
verification thread pool.

This patch also addresses places where PSM was directly accessing the isperm
member of CERTCertificate, which is protected by a lock.

---

## Comment 11 by dkeeler@mozilla.com
*2020-08-13T00:10:45Z*

Comment on attachment 9169718
Bug 1651449 - rework intermediate caching to use a serial background task queue (for ESR78) r=kjacobs,rmf

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: fixes a race condition
* **User impact if declined**: this is a long-standing issue, and I don't think we've seen many crashes as a result of it, but it would probably be best to not have this persist until the next esr
* **Fix Landed on Version**: 81
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: the fix is fairly small - it basically involves dispatching an event to a different event target than before
* **String or UUID changes made by this patch**: none

---

## Comment 12 by release-mgmt-account-bot@mozilla.tld
*2020-08-13T12:00:43Z*

The patch landed in nightly and beta is affected.
:keeler, is this bug important enough to require an uplift?
If not please set `status_beta` to `wontfix`.


For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#uplift_beta.py).

---

## Comment 13 by dkeeler@mozilla.com
*2020-08-13T15:45:02Z*

Comment on attachment 9168239
Bug 1651449 - rework intermediate caching to make use of nsNSSComponent's background task queue r?kjacobs,rmf

### Beta/Release Uplift Approval Request
* **User impact if declined**: potential crashes (also this might be exploitable)
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: the fix is small - it's basically dispatching an event to a different target than before
* **String changes made/needed**: none

---

## Comment 14 by ryanvm@gmail.com
*2020-08-13T16:32:59Z*

Comment on attachment 9168239
Bug 1651449 - rework intermediate caching to make use of nsNSSComponent's background task queue r?kjacobs,rmf

Approved for 80.0b8 and 78.2esr.

---

## Comment 15 by jcristau@mozilla.com
*2020-08-13T17:11:53Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/78c4aeb1bca3

---

## Comment 16 by ryanvm@gmail.com
*2020-08-13T21:36:26Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/a28c58add438

---

## Comment 17 by sarentz@mozilla.com
*2020-08-27T12:07:03Z*

Adding :acreskey and :liuche to this bug because there is a suspicion that it possibly has resulted in a 400% performance regression on some sites on Mobile.

Looking at this bug, am I correct that this landed in both Gecko(View) 80 and 81?

---

## Comment 18 by jcristau@mozilla.com
*2020-08-27T12:13:53Z*

(In reply to Stefan Arentz | :st3fan | ⏰ EST | he/him from comment #17)
> Looking at this bug, am I correct that this landed in both Gecko(View) 80 and 81?

Yes.

---

## Comment 19 by acreskey@mozilla.com
*2020-08-27T18:04:43Z*

We have some early but very strong evidence that is also causes a performance problem on low-end desktop machines.

These results are from a colleague who compares the build prior and the build with this change:
https://pastebin.com/raw/tVYNTSEe
This is on the 2017 "reference laptop".

---

## Comment 20 by ryanvm@gmail.com
*2020-08-28T17:55:24Z*

Reopening since this was backed out from all affected releases.

---

## Comment 21 by ryanvm@gmail.com
*2020-08-28T17:56:10Z*

Comment on attachment 9168239
Bug 1651449 - rework intermediate caching to make use of nsNSSComponent's background task queue r?kjacobs,rmf

Clearing approval flags to keep this off the needs-uplift radar.

---

## Comment 22 by dkeeler@mozilla.com
*2021-03-17T22:06:58Z*

Is tsan still seeing this on Nightly? Bug 1694542 should have addressed the issue, at least from Firefox's perspective.

---

## Comment 23 by twsmith@mozilla.com
*2021-03-17T22:13:59Z*

The fuzzers are no longer reporting anything that looks like this. Thanks!

---

## Comment 24 by ryanvm@gmail.com
*2021-03-24T23:15:11Z*

Given the rating of the bug and the bug which fixed it, I'm inclined to wontfix this for ESR and let the fix ride the trains. What are your thoughts, Dana.

---

## Comment 25 by dkeeler@mozilla.com
*2021-03-24T23:20:15Z*

I agree - the fix can ride the trains.

---

## Comment 26 by tom@mozilla.com
*2021-04-13T15:43:22Z*

Guess I'll leave the old advisory tags because I think it's still in that advisory...

---
