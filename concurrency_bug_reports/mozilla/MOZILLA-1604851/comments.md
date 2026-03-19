# Comments for MOZILLA-1604851

## Comment 0 by choller@mozilla.com
*2019-12-18T17:28:55Z*

The attached crash information refers to mozilla-central revision 20191217-83fc8cf83221.

We don't have a reproducible crash report for this one, but we keep hitting this assertion as well as variations like

```
Assertion failure: IsIdle(oldState) || IsRead(oldState), at xpcom/ds/PLDHashTable.h:130
```

in the Websockets fuzzing target. This has now reached a rate that it impacts fuzzing (in particular coverage measurements). If the problem is not obvious from the stacks, we could try to record it in RR or a developer could run the target for a while (it takes maybe about an hour to hit this).

---

## Comment 1 by choller@mozilla.com
*2019-12-18T17:28:58Z*

Created attachment 9116744
Detailed Crash Information

---

## Comment 2 by choller@mozilla.com
*2019-12-18T17:28:59Z*

Created attachment 9116745
Testcase

---

## Comment 3 by CuveeHsu@gmail.com
*2019-12-18T19:13:20Z*

Hello Emilio,
you set this release assertion
https://searchfox.org/mozilla-central/rev/6305f6935f496b3a302c7afcc579399a4217729c/xpcom/ds/PLDHashTable.h#142

Do you think it's the problem inside PLDHashTable?

---

## Comment 4 by emilio@crisal.io
*2019-12-18T19:17:49Z*

No, this is a bug with the code. This means that something is reading from a hash table while something else is writing to it. So this is a security bug, and probably a sec-high at that.

---

## Comment 5 by emilio@crisal.io
*2019-12-18T19:21:30Z*

From comment 0 it's probably a data race. Probably someone is writing to [`mBlacklistedSpdyOrigins`](https://searchfox.org/mozilla-central/rev/6305f6935f496b3a302c7afcc579399a4217729c/netwerk/protocol/http/nsHttpHandler.cpp#2673), while some other thread is reading from it.

Does that sound possible Junior?

---

## Comment 6 by CuveeHsu@gmail.com
*2019-12-18T19:25:03Z*

Right, the getter and setter are definitely on different threads.

---

## Comment 7 by emilio@crisal.io
*2019-12-18T19:28:17Z*

Sounds like it needs a mutex around it then.

---

## Comment 8 by emilio@crisal.io
*2019-12-18T19:29:41Z*

Do you plan to fix it? I could do it though I'm a bit busy with other things atm, so probably would need to wait till tomorrow.

---

## Comment 9 by CuveeHsu@gmail.com
*2019-12-18T19:36:11Z*

Yes, I'll put it in my queue.
I'm more favored in not blocking nsHttpChannel::AsyncOpen stack on the main thread. 
Given no occurrences in the wild, we could have days to think about it.

---

## Comment 10 by CuveeHsu@gmail.com
*2019-12-18T19:36:31Z*

Move Networking: WebSockets → Networking since the stack is about H2

---

## Comment 11 by emilio@crisal.io
*2019-12-18T19:43:55Z*

Well, the consequence in the wild is subtle memory corruption, so I think it's worse. Those assertions only run in debug and fuzzing builds.

---

## Comment 12 by CuveeHsu@gmail.com
*2019-12-18T19:46:24Z*

(In reply to Emilio Cobos Álvarez (:emilio) from comment #11)
> Well, the consequence in the wild is subtle memory corruption, so I think it's worse. Those assertions only run in debug and fuzzing builds.

Oops, I wrongly think it's MOZ_DIAGNOSTIC_ASSERT (facepalm

---

## Comment 13 by continuation@gmail.com
*2019-12-18T23:39:33Z*

(In reply to Junior [:junior] from comment #12)
> Oops, I wrongly think it's MOZ_DIAGNOSTIC_ASSERT (facepalm

Yeah, I think that unfortunately there's too much of a perf hit to be able to run this check in release builds.

---

## Comment 14 by CuveeHsu@gmail.com
*2019-12-20T01:40:17Z*

Created attachment 9117160
Bug 1604851, r=dragana

---

## Comment 15 by CuveeHsu@gmail.com
*2019-12-24T16:17:29Z*

Comment on attachment 9117160
Bug 1604851, r=dragana

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: Not easy. It's a race condition which the timing is not easy to control. It's not revealed for a year until fuzzy.
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: No
* **Which older supported branches are affected by this flaw?**: all
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: 
* **How likely is this patch to cause regressions; how much testing does it need?**: should be low risk

---

## Comment 16 by emilio@crisal.io
*2019-12-24T18:45:23Z*

(In reply to Junior [:junior] from comment #15)
> * **How easily could an exploit be constructed based on the patch?**: Not easy. It's a race condition which the timing is not easy to control. It's not revealed for a year until fuzzy.

Well this is a bit misleading, the assertions were enabled in fuzzing builds in bug 1594401, so only a couple months really. But probably the point still stands.

---

## Comment 17 by CuveeHsu@gmail.com
*2019-12-24T19:13:35Z*

(In reply to Emilio Cobos Álvarez (:emilio) from comment #16)
> (In reply to Junior [:junior] from comment #15)
> > * **How easily could an exploit be constructed based on the patch?**: Not easy. It's a race condition which the timing is not easy to control. It's not revealed for a year until fuzzy.
> 
> Well this is a bit misleading, the assertions were enabled in fuzzing builds in bug 1594401, so only a couple months really. But probably the point still stands.

Right, it's revealed by both fuzzying + hashtable assertion, and the underlying race condition is introduced by Bug 1355858.
Thanks for the addendum, Emilio :)

---

## Comment 18 by tom@mozilla.com
*2020-01-09T16:12:34Z*

Comment on attachment 9117160
Bug 1604851, r=dragana

Approved to land and request uplift. Race condition so less valuable; and it's in a data structure relating to behavior of network connections so it's going to be even more difficult to control the timing of.

---

## Comment 19 by ryanvm@gmail.com
*2020-01-09T18:55:11Z*

https://hg.mozilla.org/integration/autoland/rev/e7d3c0687268

Hi Dragana, can you please request Beta and ESR68 approval on this since Junior is away? The patch grafts cleanly as-landed. Thanks!

---

## Comment 20 by aryx.bugmail@gmx-topmail.de
*2020-01-10T09:56:50Z*

https://hg.mozilla.org/integration/autoland/rev/e7d3c0687268354d8fc2dd194551750110af82ab
https://hg.mozilla.org/mozilla-central/rev/e7d3c0687268

---

## Comment 21 by dd.mozilla@gmail.com
*2020-01-10T10:10:40Z*

Comment on attachment 9117160
Bug 1604851, r=dragana

### Beta/Release Uplift Approval Request
* **User impact if declined**: A table is access on multiple threads without a lock. We can have memory corruption.
* **Is this code covered by automated tests?**: No
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: none
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: It is only adding a lock.
* **String changes made/needed**: none

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: it is sec-high.
* **User impact if declined**: A table is access on multiple threads without a lock. We can have memory corruption.
* **Fix Landed on Version**: 74
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: It is only adding a lock.
* **String or UUID changes made by this patch**: none

---

## Comment 22 by dd.mozilla@gmail.com
*2020-01-10T10:11:08Z*

(In reply to Ryan VanderMeulen [:RyanVM] from comment #19)
> https://hg.mozilla.org/integration/autoland/rev/e7d3c0687268
> 
> Hi Dragana, can you please request Beta and ESR68 approval on this since Junior is away? The patch grafts cleanly as-landed. Thanks!

done

---

## Comment 23 by ryanvm@gmail.com
*2020-01-10T15:23:18Z*

Comment on attachment 9117160
Bug 1604851, r=dragana

Approved for 73.0b4 and 68.5esr. Thanks!

---

## Comment 24 by ryanvm@gmail.com
*2020-01-10T15:26:04Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/ff5864fa16d8 (sorry for the a= typo in the commit message :\...)

---

## Comment 25 by ryanvm@gmail.com
*2020-01-10T21:28:25Z*

https://hg.mozilla.org/releases/mozilla-esr68/rev/ef4b199de7b4

---
