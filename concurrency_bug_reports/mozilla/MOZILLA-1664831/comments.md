# Comments for MOZILLA-1664831

## Comment 0 by choller@mozilla.com
*2020-09-14T15:14:06Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on try (based on mozilla-central rev dc90a7a18c07).

For detailed crash information, see attachment.

Quick analysis: This is a race on a RefPtr which is potentially dangerous. Marking s-s due to potential use-after-free.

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

## Comment 1 by choller@mozilla.com
*2020-09-14T15:14:07Z*

Created attachment 9175536
Detailed Crash Information

---

## Comment 2 by mreavy@mozilla.com
*2020-10-03T18:22:19Z*

Hey Jim, Can you find an owner for this one?  It's a sec-high.  Thanks!

---

## Comment 3 by choller@mozilla.com
*2020-10-05T13:39:02Z*

Based on the signature, this *could* also be the root cause of bug 1235665, a crash that has been in the wild for years.

---

## Comment 4 by jmathies@mozilla.com
*2020-10-08T20:59:39Z*

Hey Sotaro, curious if you could take a look here? Might be in your area of expertise.

---

## Comment 5 by matt.woodrow@gmail.com
*2020-10-08T21:37:00Z*

This is a bit unfortunate.

ImageBridgeChild implements KnowsCompositor, which means that it claims to know details about a specific compositor, even though it's a singleton in the content process (and there might be multiple windows/compositors that render content from this process).

Each time we create a new tab/BrowserChild, we configure the ImageBridgeChild singleton with the details of the compositor for tab, overwriting what was previously there. If all tabs in a process belong to the same window, then it should be a no-op, but if there are multiple windows then it might not be.

Generally all windows have the same type of compositor (but not always!), so the details will usually be roughly the same. The one exception is the sync object, which is unique per compositor. If we configure the ImageBridge using the sync handle from one compositor, then attempts to use the sync handle from content in other compositors will be a no-op (and could cause racy rendering).

I guess the simple fix here might be to remove sync handle functionality from ImageBridge, and to add mutexes around writing/reading this KnowsCompositor data.

The real fix is for ImageBridge to not implement KnowsCompositor at all, and for consumers to find the data they need from the actual compositor connection that they want to render to.

---

## Comment 6 by matt.woodrow@gmail.com
*2020-10-23T03:32:35Z*

Created attachment 9183379
Bug 1664831. r?sotaro

---

## Comment 7 by matt.woodrow@gmail.com
*2020-11-05T21:39:04Z*

Comment on attachment 9183379
Bug 1664831. r?sotaro

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: Adding a mutex around a refptr is probably fairly obvious as to the problem, but it might be a bit harder to figure out how to trigger the code.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: All
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: No
* **If not, how different, hard to create, and risky will they be?**: Should be easy, this code hasn't changed much.
* **How likely is this patch to cause regressions; how much testing does it need?**: Very low risk, just adds mutex locks around an infrequent (and not highly contended) bit of initialization code.

---

## Comment 8 by tom@mozilla.com
*2020-11-06T16:32:23Z*

Comment on attachment 9183379
Bug 1664831. r?sotaro

sec-approved but please request uplift

---

## Comment 9 by ryanvm@gmail.com
*2020-11-07T13:30:12Z*

We're about to go into RC week. Would it be alright if we punted on this until the next cycle?

---

## Comment 10 by tom@mozilla.com
*2020-11-07T13:36:38Z*

Yes

---

## Comment 11 by ryanvm@gmail.com
*2020-11-16T15:16:51Z*

This needs rebasing before it can land.

---

## Comment 12 by matt.woodrow@gmail.com
*2020-11-16T22:44:39Z*

I've rebased the patch in phabricator.

---

## Comment 13 by ryanvm@gmail.com
*2020-11-17T18:53:05Z*

https://hg.mozilla.org/integration/autoland/rev/fab3a8df22c950649eaba1a292552e8308378570

---

## Comment 14 by ryanvm@gmail.com
*2020-11-17T18:54:32Z*

This grafts cleanly to Beta but will need a rebased patch and approval request for ESR78 still.

---

## Comment 15 by aryx.bugmail@gmx-topmail.de
*2020-11-17T22:09:04Z*

https://hg.mozilla.org/mozilla-central/rev/fab3a8df22c9

---

## Comment 16 by matt.woodrow@gmail.com
*2020-11-18T02:50:01Z*

Created attachment 9188486
Path for esr-78

---

## Comment 17 by matt.woodrow@gmail.com
*2020-11-18T02:50:45Z*

Comment on attachment 9188486
Path for esr-78

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: 
* **User impact if declined**: 
* **Fix Landed on Version**: 84
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: 
* **String or UUID changes made by this patch**:

---

## Comment 18 by ryanvm@gmail.com
*2020-11-18T16:17:14Z*

Comment on attachment 9183379
Bug 1664831. r?sotaro

Approved for 84.0b3.

---

## Comment 19 by ryanvm@gmail.com
*2020-11-18T16:24:00Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/7f9dde9423cd

---

## Comment 20 by release-mgmt-account-bot@mozilla.tld
*2020-11-18T17:00:12Z*

As part of a security bug pattern analysis, we are requesting your help with a high level analysis of this bug. It is our hope to develop static analysis (or potentially runtime/dynamic analysis) in the future to identify classes of bugs.

Please visit [this google form](https://docs.google.com/forms/d/e/1FAIpQLSe9uRXuoMK6tRglbNL5fpXbun_oEb6_xC2zpuE_CKA_GUjrvA/viewform?usp=pp_url&entry.2124261401=https%3A%2F%2Fbugzilla.mozilla.org%2Fshow_bug.cgi%3Fid%3D1664831) to reply.

---

## Comment 21 by matt.woodrow@gmail.com
*2020-11-20T00:58:46Z*

Done!

---

## Comment 22 by jcristau@mozilla.com
*2020-12-01T11:37:44Z*

Comment on attachment 9188486
Path for esr-78

approved for 78.6esr

---

## Comment 23 by jcristau@mozilla.com
*2020-12-01T17:27:51Z*

https://hg.mozilla.org/releases/mozilla-esr78/rev/bac0869c171b

---
