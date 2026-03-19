# Comments for MOZILLA-1069605

## Comment 0 by kyle@nonpolynomial.com
*2014-09-18T20:53:38Z*

Continuation of bug 1068962.

There were two patches in bug 1068962 that were not as important to land as the others, and one of them caused a Mnw failure. This bug will continue work on figure out how/why that happened and get them landed without blocking bug 1068962 from landing and fixing eideticker/CI work.

---

## Comment 1 by kyle@nonpolynomial.com
*2014-09-18T20:59:24Z*

Created attachment 8491802
Patch 2 (v2) - Only send messages in SettingsLocks when window is live; r=bent

Ben already reviewed this patch in bug 1068962, but it may be causing Mnw failures. Checking here before landing.

---

## Comment 2 by kyle@nonpolynomial.com
*2014-09-18T21:00:07Z*

Created attachment 8491804
Patch 3 (v1) - Make sure settings lock exists before trying to remove it; r=bent

Ben already reviewed this patch in bug 1068962, but it may be causing Mnw failures. Checking here before landing.

---

## Comment 3 by kyle@nonpolynomial.com
*2014-09-19T00:23:58Z*

Now everything passes. With no changes. No idea why.

https://tbpl.mozilla.org/?tree=Try&rev=111fd93f30f3

---

## Comment 4 by kyle@nonpolynomial.com
*2014-09-19T00:24:13Z*

https://hg.mozilla.org/integration/b2g-inbound/rev/ba79aa341f34
https://hg.mozilla.org/integration/b2g-inbound/rev/674e62d19031

---

## Comment 5 by kyle@nonpolynomial.com
*2014-09-19T00:25:24Z*

Comment on attachment 8491802
Patch 2 (v2) - Only send messages in SettingsLocks when window is live; r=bent

Approval Request Comment
[Feature/regressing bug #]: Bug 900551
[User impact if declined]: Weird error messages if apps close while having messages queued to run.
[Describe test coverage new/current, TBPL]: tbpl logs, b2gperf runs
[Risks and why]: None
[String/UUID change made/needed]: None

---

## Comment 6 by kyle@nonpolynomial.com
*2014-09-19T00:25:49Z*

Comment on attachment 8491804
Patch 3 (v1) - Make sure settings lock exists before trying to remove it; r=bent

Approval Request Comment
[Feature/regressing bug #]: Bug 900551
[User impact if declined]: Weird error messages if apps close while having messages queued to run.
[Describe test coverage new/current, TBPL]: tbpl logs, b2gperf runs
[Risks and why]: None
[String/UUID change made/needed]: None

---

## Comment 7 by cbook@mozilla.com
*2014-09-19T12:08:50Z*

https://hg.mozilla.org/mozilla-central/rev/ba79aa341f34
https://hg.mozilla.org/mozilla-central/rev/674e62d19031

---

## Comment 8 by ryanvm@gmail.com
*2014-09-22T16:08:58Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/a7ad950df755
https://hg.mozilla.org/releases/mozilla-aurora/rev/a42a0e6d65fa

---
