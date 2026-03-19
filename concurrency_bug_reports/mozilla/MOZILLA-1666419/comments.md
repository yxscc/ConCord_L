# Comments for MOZILLA-1666419

## Comment 0 by ckerschb@christophkerschbaumer.com
*2020-09-22T08:19:05Z*

We have received a number crashes that occur in crash-stats due to very difficult to reproduce data races. We were able to trace a few of them and found that even the most common of these crashes were so dependent on internal timing we couldn't cause them to reproduce.

I think we should be able to prevent more from being introduced while we burn down the backlog.

If you need more info, please let me know and I add you to the internal document.

---

## Comment 1 by ckerschb@christophkerschbaumer.com
*2020-09-25T07:27:17Z*

Created attachment 9177816
Bug 1666419: Assert IsSafeToRunScript. r=emilio

---

## Comment 2 by pulsebot@bmo.tld
*2020-09-28T07:28:52Z*

Pushed by cbrindusan@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/1f667dc68332
Assert IsSafeToRunScript. r=emilio

---

## Comment 3 by btara@mozilla.com
*2020-09-28T21:32:37Z*

https://hg.mozilla.org/mozilla-central/rev/1f667dc68332

---

## Comment 4 by fbraun@mozilla.com
*2023-05-11T14:14:56Z*

Christoph, do you think this machinery should crash in fuzzing builds (`#ifdef FUZZING`)? Maybe during the check? I guess not in the constructor..

---

## Comment 5 by ckerschb@christophkerschbaumer.com
*2023-05-23T08:13:06Z*

(In reply to Frederik Braun [:freddy] from comment #5)
> Christoph, do you think this machinery should crash in fuzzing builds (`#ifdef FUZZING`)? Maybe during the check? I guess not in the constructor..

I looked at it in more detail and at this point I don't think we should crash in fuzzing builds. However, once we have eliminated more of the cases maybe we can crash in fuzzing builds.

---
