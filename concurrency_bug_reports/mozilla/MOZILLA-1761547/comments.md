# Comments for MOZILLA-1761547

## Comment 0 by nika@thelayzells.com
*2022-03-25T19:47:02Z*

Due to the way that ports are locked (often in large groups in address order) these mutexes seem to overwhelm the deadlock detector with very long chains of lock dependencies, sometimes leading to stack overflow issues. 

As the imported code from chromium is already quite careful about avoiding deadlocks with these locks, this patch switches them to use a custom mutex which is not registered with the deadlock detector to avoid these issues.

---

## Comment 1 by nika@thelayzells.com
*2022-03-25T19:48:21Z*

Created attachment 9269499
Bug 1761547 - Avoid the deadlock detector for mojo Port mutexes, r=#ipc-reviewers


Due to the way that ports are locked (occasionally in large groups in
address order) these mutexes seem to occasionally overwhelm the deadlock
detector with very long chains of lock dependencies, sometimes leading
to stack overflow issues. 

As the imported code from chromium is already quite careful about
avoiding deadlocks with these locks, this patch switches them to use a
custom mutex which is not registered with the deadlock detector to avoid
these issues.

---

## Comment 2 by pulsebot@bmo.tld
*2022-04-13T16:14:31Z*

Pushed by nlayzell@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/45536e4f0cf1
Avoid the deadlock detector for mojo Port mutexes, r=ipc-reviewers,mccr8

---

## Comment 3 by imoraru@mozilla.com
*2022-04-14T03:51:05Z*

https://hg.mozilla.org/mozilla-central/rev/45536e4f0cf1

---
