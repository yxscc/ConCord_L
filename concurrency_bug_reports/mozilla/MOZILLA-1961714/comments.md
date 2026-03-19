# Comments for MOZILLA-1961714

## Comment 0 by pbone@mozilla.com
*2025-04-22T02:28:20Z*

When replaying a memory log logalloc-replay will immediately lock up.  TLS storage creates a reenterant call to malloc and attempts to take the logalloc-replay lock a second time.

---

## Comment 1 by pbone@mozilla.com
*2025-04-22T03:36:43Z*

Created attachment 9480174
Bug 1961714 - Fix reenterant calls in logalloc r=glandium


TLS was causing a reenterant call to malloc which would deadlock in
logalloc.  If we take the logalloc lock after the call to the allocator we
avoid this.

---

## Comment 2 by pulsebot@bmo.tld
*2025-04-30T05:33:23Z*

Pushed by pbone@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/4dbd40895eaa
Fix reenterant calls in logalloc r=glandium

---

## Comment 3 by aryx.bugmail@gmx-topmail.de
*2025-04-30T21:08:25Z*

https://hg.mozilla.org/mozilla-central/rev/4dbd40895eaa

---
