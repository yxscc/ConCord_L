# Comments for MOZILLA-920017

## Comment 0 by paolo.mozmail@amadzone.org
*2013-09-24T13:44:34Z*

The Downloads API tests surfaced a race condition that may happen in
BackgroundFileSaver. In append mode, the first call to setTarget should set
the file to append to, and subsequent calls should allow it to be renamed.
However, if setTarget is called rapidly for two times, the worker thread has
no chance to notice the first call, and we end up appending to the wrong file.

---

## Comment 1 by paolo.mozmail@amadzone.org
*2013-09-24T13:48:22Z*

Created attachment 809164
The patch

---

## Comment 2 by paolo.mozmail@amadzone.org
*2013-09-25T09:30:55Z*

Created attachment 809752
Fixed patch

Multithreading is hard, this code is complex, and regression tests are good.

This patch fixes the completion condition, and a similar version passed try:

https://tbpl.mozilla.org/?tree=Try&rev=ce27bf80cec1

---

## Comment 3 by paolo.mozmail@amadzone.org
*2013-10-09T08:15:41Z*

https://hg.mozilla.org/integration/fx-team/rev/c82c6b643f87

---

## Comment 4 by ryanvm@gmail.com
*2013-10-09T19:30:46Z*

https://hg.mozilla.org/mozilla-central/rev/c82c6b643f87

---

## Comment 5 by paolo.mozmail@amadzone.org
*2013-10-12T09:14:16Z*

Comment on attachment 809752
Fixed patch

We might uplift this to Aurora to fix intermittent test failures.

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 887425
User impact if declined: Virtually none, but fixes intermittent test failures.
Testing completed (on m-c, etc.): m-c
Risk to taking this patch (and alternatives if risky): Low, has tests
String or IDL/UUID changes made by this patch: None

---

## Comment 6 by ryanvm@gmail.com
*2013-10-14T21:13:32Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/6c3224b0b2a7

---
