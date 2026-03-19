# Comments for MOZILLA-1716028

## Comment 0 by kmaork@gmail.com
*2021-06-11T16:31:31Z*

Created attachment 9226555
reproduce_crossbeam_deque_race.rs

User Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.77 Safari/537.36

Steps to reproduce:

I have encountered a bug (a very slippery race condition) in the latest version of the crossbeam crate, and after some research I verified it exists in older versions too, specifically one that is used inside firefox as well. The bug involves the combined use of three functions from the deque.rs module - Worker::push, Worker::pop, Stealer::steal_batch. Later I discovered that similar race conditions exist with the other steal functions - Stealer::steal and Stealer::steal_batch_and_pop. I attached a script that reproduces the bug.


Actual results:

The bug had caused random memory corruption issues in my purely safe rust program. Specifically, it caused both a logical bug in my program, followed by a double-free.
I spent two weeks now researching and fixing this bug in my free time.
I intend to open a pull request with my fix, but wanted to let you guys know before I do that, so you'll have time to evaluate the security repercussions.
I looked into the usage of crossbeam inside firefox, and it seems to be used quite widely.
More specifically, I see it is used in Gecko. I dug into the usages a little bit, and it seems that at least one potential place for the bug to occur is in the rayon crate. The rayon crate is used widely throughout Gecko, specifically in gfx, servo and additional third-party libraries.
The good news is that the steal_batch and steal_batch_and_pop functions, when used on lifo worker queues, are much more susceptible to the race condition than the other scenarios, and I didn't find examples for such usage in firefox.
The result of the race condition is that one or more tasks in the worker queue can be stolen twice instead of other tasks that are forgotten and never stolen. If tasks are allocated on the heap, this can cause double free and a memory leak. If not, this still can cause a logical bug.


Expected results:

I have prepared a fix which I'm ready to open a pull-request for. Please let me know when I can progress with the PR without causing any harm. This is the diff if you're interested:
https://github.com/crossbeam-rs/crossbeam/compare/master...kmaork:deque_race_fix?expand=1

---

## Comment 1 by dveditz@mozilla.com
*2021-06-16T08:52:53Z*

Emilio: I see you've updated crossbeam and rayon in the past few months. Do you know who would own this issue?

---

## Comment 2 by emilio@crisal.io
*2021-06-16T14:30:50Z*

I'm not super-familiar with crossbeam's internals.

The fix looks sensible (harmless at best), but I'm not sure if it's 100% correct... Why can the buffer be swapped after reading it in line 635, but not after the check that the reporter is introducing?

In any case, this seems like the kind of thing that would be pretty hard to reliably exploit (though please correct me if I'm wrong). Not sure if we'd want to rush and cherry-pick such thing without even going for review to upstream? I took a look, and it doesn't seem like crossbeam has a dedicated security contact / etc. If we consider this a sec-high/crit, we might want to contact their maintainers privately before sending the PR and such. But otherwise I'd say that the reporter should send the patch upstream and see what the relevant maintainers say about the correctness of the fix.

In any case I'm happy to cherry-pick the fix either once it lands, or asap if you think it's worth it? This affects both stylo and webrender, afaict.

---

## Comment 3 by kmaork@gmail.com
*2021-06-16T20:19:28Z*

Regarding correctness of the fix - the problem is that we first load the pointer to the buffer, and then read a task from the buffer. Between loading the buffer and reading the task from the buffer, the buffer may have been swapped and we find ourselves reading stale data. But, if we verify that the buffer hasn't been swapped, the task is valid and we can increment/decrement the relevant atomic counter to steal the task. From this point onward we don't care if the buffer is swapped, because we already read a task from it and we're not planning to touch it again.

Regarding probability of exploit, I'm not sure as well. It will probably be hard to exploit at the very least, and will probably be a statistical exploit and not the 100% reliable kind. I'm willing to open a PR if needed.

---

## Comment 4 by dveditz@mozilla.com
*2021-06-16T21:55:49Z*

> This is the diff if you're interested: https://github.com/crossbeam-rs/crossbeam/compare/master...kmaork:deque_race_fix?expand=1

I guess your repo is private -- can't see that. But we'd love to see the fix if you wouldn't mind attaching the diff here.

According to our fuzzing team, TSAN has sometimes found crashes in crossbeam, but they looked like false positives at the time.

We also hit a UAF in WebRender using crossbeam once (bug 1683981) but could never reproduce. This could be the cause?

---

## Comment 5 by emilio@crisal.io
*2021-06-16T22:20:26Z*

Created attachment 9227553
Patch from reporter.

---

## Comment 6 by emilio@crisal.io
*2021-06-16T22:22:07Z*

(In reply to Daniel Veditz [:dveditz] from comment #4)
> > This is the diff if you're interested: https://github.com/crossbeam-rs/crossbeam/compare/master...kmaork:deque_race_fix?expand=1
> 
> I guess your repo is private -- can't see that. But we'd love to see the fix if you wouldn't mind attaching the diff here.

Not sure why you can't see it (I can even in priv. mode), but anyhow, I attached the commit from the reporter

---

## Comment 7 by jmuizelaar@mozilla.com
*2021-06-16T22:50:25Z*

What would a test case that reproduces the problem using rayon look like?

---

## Comment 8 by dveditz@mozilla.com
*2021-06-17T02:08:55Z*

> Not sure why you can't see it (I can even in priv. mode), but anyhow, I attached the commit from the reporter

D'oh, now I can. I can't reproduce what i did earlier.

---

## Comment 9 by kmaork@gmail.com
*2021-06-17T21:51:18Z*

Regarding exploitation using rayon - to exploit the bug, two things must happen:

1. The buffer must be swapped during a steal.
2. The data read from the old buffer must be different from the data at the same index in the new buffer.

Note that the buffer is both growable and shrinkable (shrinks when `size <= capacity / 4`). Therefore lots of pushing, popping and stealing will satisfy condition #1. For me it worked best with one pusher/popper thread and one stealer thread (as can be seen in the attached script).

To satisfy condition #2 we need to empty the queue after the buffer had been swapped and then push (at least) one task. If that happens before the stealer finished reading the task, the stealer will "declare" it has stolen the newly pushed task, while it actually read an old task. Now the two threads had popped the same task (the newly pushed task is lost) and the program has entered an undefined state.

Note that both conditions are things that must happen between loading the buffer and reading from it in the stealer thread. For that reason the bug is very likely to occur when using the `steal_batch` and `steal_batch_and_pop` functions with a lifo queue, as these functions load the buffer once and repetitively read tasks from it. In the other cases, the likelihood might depend more heavily on the environment. For example, if many threads are running on the target system, the chances the OS will preempt a thread at the "right" time for an exploit grows. 

Anyway, assuming we figured out how to prepare the environment for the exploit, I think the most likely scenario for an exploit is:
1. Thread A creates a new lifo queue (initial capacity is the minimum which is 32)
2. Thread A pushes 33 items so it grows to capacity of 64
3. Thread A pops 16 items, so we are left with 17 items and capacity of 64
4. Thread B starts a steal operation, and loads the buffer pointer
5. Thread A pops 17 items and pushes one item. The first pop shrinks the queue, so the buffer is replaced.
6. Thread B reads a task from the old buffer and increments the front index. The task it read has already been popped by thread A.

To make that happen with rayon we'll need to loop over a workload that consists of 33 tasks enough times to thread B is preempted at the right time.

---

## Comment 10 by kmaork@gmail.com
*2021-07-02T22:52:10Z*

Hey, so what happens now? I'd like to open a PR to crossbeam and open a CVE at some point, should I wait for you guys to do something first? And by the way, is this eligible for some kind of bounty/credit?

---

## Comment 11 by kmaork@gmail.com
*2021-07-24T08:40:59Z*

Hey, what's up? I've been waiting for a month now...

---

## Comment 12 by dveditz@mozilla.com
*2021-07-26T15:48:56Z*

(In reply to kmaork from comment #10)
> Hey, so what happens now? I'd like to open a PR to crossbeam and open a CVE at some point, should I wait for you guys to do something first? And by the way, is this eligible for some kind of bounty/credit?

As Emilio said in comment 2, we'd like this patch to go through the crossbeam-rs folks before we incorporate it. And since it's not originally our code we can't issue a CVE for it. The crossbeam folks can (through GitHub) and have in the past: https://github.com/crossbeam-rs/crossbeam/security/advisories/GHSA-v5m7-53cv-f3hx. I believe only repo owners can open security advisories (I don't see a way to do it on crossbeam-rs, anyway, and I can on my own repo) so you should contact them first because issues and PRs are public. The contributor who pushed that advisory, @taiki-e, is still actively committing to crossbeam-rs as of yesterday.

This would be a tough condition to exploit in Firefox, but the "See Also" bug Emilio linked to shows it may be causing memory corruption crashes in Firefox so it's not impossible. Not speaking for the bounty committee, but IMHO this is would likely be awarded a bounty consistent with its `sec-moderate` rating.

---

## Comment 13 by emilio@crisal.io
*2021-08-02T16:37:28Z*

The patch was merged upstream, thanks kmaork!

---

## Comment 14 by emilio@crisal.io
*2021-08-02T17:04:42Z*

Created attachment 9234297
Bug 1716028 - Update crossbeam-deque. r=jrmuizel,nical

---

## Comment 15 by emilio@crisal.io
*2021-08-02T17:06:48Z*

Comment on attachment 9234297
Bug 1716028 - Update crossbeam-deque. r=jrmuizel,nical

### Beta/Release Uplift Approval Request
* **User impact if declined**: Potential memory corruption crashes and co.
* **Is this code covered by automated tests?**: Yes
* **Has the fix been verified in Nightly?**: No
* **Needs manual test from QE?**: No
* **If yes, steps to reproduce**: 
* **List of other uplifts needed**: none
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: It's a pretty harmless patch, at best it retries a couple times more.
* **String changes made/needed**: none

---

## Comment 16 by ryanvm@gmail.com
*2021-08-03T13:53:36Z*

This is too late for 91 since we're already in RC week, but we can take it for the 91.1esr release shipping alongside Fx92 next cycle.

---

## Comment 17 by aryx.bugmail@gmx-topmail.de
*2021-08-04T15:57:02Z*

Update crossbeam-deque. r=jrmuizel
https://hg.mozilla.org/integration/autoland/rev/73955857ba2bb0d2ed1d40dde3f97bc712b6b6bd
https://hg.mozilla.org/mozilla-central/rev/73955857ba2b

---

## Comment 18 by ryanvm@gmail.com
*2021-08-11T20:12:22Z*

Comment on attachment 9234297
Bug 1716028 - Update crossbeam-deque. r=jrmuizel,nical

Approved for 91.1esr.

---

## Comment 19 by ryanvm@gmail.com
*2021-08-11T20:19:10Z*

https://hg.mozilla.org/releases/mozilla-esr91/rev/b8bab1920c25

---

## Comment 20 by kmaork@gmail.com
*2021-08-11T22:11:27Z*

Thank you for the bounty! How do I receive it?

---

## Comment 21 by tom@mozilla.com
*2021-08-13T03:11:26Z*

(In reply to kmaork from comment #20)
> Thank you for the bounty! How do I receive it?

I will be contacting you within a few days to begin the bounty payment process; please be on the lookout for an email from me.

---

## Comment 22 by fbraun@mozilla.com
*2021-09-02T11:54:54Z*

This doesn't need an advisory after all. Advisory and CVE exist in <https://github.com/crossbeam-rs/crossbeam/security/advisories/GHSA-pqqp-xmhj-wgcw>. My bad.

---
