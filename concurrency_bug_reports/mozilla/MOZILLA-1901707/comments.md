# Comments for MOZILLA-1901707

## Comment 0 by apehrson@mozilla.com
*2024-06-11T08:32:14Z*

The use of SyncRunnable in DoCreateTicketAfterAppShutdownOffMain is incorrect -- it doesn't actually block until the runnable has run in the background. It seems to pass surprisingly often, however.

---

## Comment 1 by apehrson@mozilla.com
*2024-06-11T09:56:01Z*

Created attachment 9406605
Bug 1901707 - In DoCreateTicketAfterAppShutdownOffMain use SyncRunnable::DispatchToThread so it is actually sync. r?karlt!

---

## Comment 2 by pulsebot@bmo.tld
*2024-06-12T11:25:07Z*

Pushed by pehrsons@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/e1175b8595a2
In DoCreateTicketAfterAppShutdownOffMain use SyncRunnable::DispatchToThread so it is actually sync. r=karlt

---

## Comment 3 by sstanca@mozilla.com
*2024-06-12T21:55:33Z*

https://hg.mozilla.org/mozilla-central/rev/e1175b8595a2

---
