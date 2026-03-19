# Comments for MOZILLA-1602009

## Comment 0 by choller@mozilla.com
*2019-12-06T16:25:00Z*

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 6989fcd6bab3.

I briefly looked into this and it looks like it is simply racing on assigning `mSecurityObserver` vs. checking it in `TLSServerConnectionInfo::HandshakeCallback`. The `TLSServerConnectionInfo::SetSecurityObserver` uses a mutex for setting the observer, but `TLSServerConnectionInfo::HandshakeCallback` is reading `mSecurityObserver` without it.

Is this intended behavior? I guess even with the mutex being used to check `mSecurityObserver` the order between these two is still not defined and it could lead to the observer not being notified for the handshake callback (unless there is some kind of invisible guarantee that synchronizes these).

I've only seen this race happening on XPCShell tests so far.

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
*2019-12-06T16:25:02Z*

Created attachment 9114184
Detailed Crash Information

---

## Comment 2 by kershaw@mozilla.com
*2019-12-12T13:02:55Z*

Created attachment 9115440
Bug 1602009 - Make sure mSecurityObserver can be only accessed within a lock

---

## Comment 3 by pulsebot@bmo.tld
*2019-12-12T13:43:46Z*

Pushed by kjang@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ac461b0e7204
Make sure mSecurityObserver can be only accessed within a lock r=valentin

---

## Comment 4 by csabou@mozilla.com
*2019-12-12T21:57:14Z*

https://hg.mozilla.org/mozilla-central/rev/ac461b0e7204

---

## Comment 5 by ehenry@mozilla.com
*2019-12-27T17:52:53Z*

May need uplift (if we uplift the work in bug 1527242).

---

## Comment 6 by CuveeHsu@gmail.com
*2019-12-27T17:54:14Z*

Comment on attachment 9115440
Bug 1602009 - Make sure mSecurityObserver can be only accessed within a lock

### Beta/Release Uplift Approval Request
* **User impact if declined**: high intermittent rate of treeherder
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: Yes
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: Bug 1527242, Bug 1602009
* **List of other uplifts needed**: None
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: small change. Note that we should uplift this first and then uplift Bug 1527242
* **String changes made/needed**:

---

## Comment 7 by ehenry@mozilla.com
*2019-12-27T18:02:27Z*

Comment on attachment 9115440
Bug 1602009 - Make sure mSecurityObserver can be only accessed within a lock

Fix for test failures, OK for uplift to beta. This should not affect 72 since we've built and released the last 72 beta, but maybe it will help with 73 early betas.

---

## Comment 8 by nerli@mozilla.com
*2019-12-27T21:12:05Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/4ca29ff7ef60

---

## Comment 9 by kershaw@mozilla.com
*2019-12-29T17:36:24Z*

(In reply to Junior [:junior] from comment #6)
> Comment on attachment 9115440
> Bug 1602009 - Make sure mSecurityObserver can be only accessed within a lock
> 
> ### Beta/Release Uplift Approval Request
> * **User impact if declined**: high intermittent rate of treeherder
> * **Is this code covered by automated tests?**: Yes
> * **Has the fix been verified in Nightly?**: Yes
> * **Needs manual test from QE?**: No
> * **If yes, steps to reproduce**: Bug 1527242, Bug 1602009
> * **List of other uplifts needed**: None
> * **Risk to taking this patch**: Low
> * **Why is the change risky/not risky? (and alternatives if risky)**: small change. Note that we should uplift this first and then uplift Bug 1527242
> * **String changes made/needed**:

Thanks for doing this for me.

---
