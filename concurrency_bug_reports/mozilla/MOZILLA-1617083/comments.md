# Comments for MOZILLA-1617083

## Comment 0 by mozilla@intuitionlibrary.com
*2020-02-21T02:48:22Z*



---

## Comment 1 by mozilla@intuitionlibrary.com
*2020-02-21T02:49:02Z*

Created attachment 9128027
Bug 1617083 - Fix race condition with memory pressure events.

If a memory pressure event arrives _after_ a new scene has
been published that writes persistent targets (i.e. cached
render tasks to the texture cache, or picture cache tiles)
but _before_ the next update/render loop, those targets
will not be updated due to the active_documents list being
cleared at the end of this message. To work around that,
if any of the existing documents have not rendered yet, and
have picture/texture cache targets, force a render so that
those targets are updated.

---

## Comment 2 by pulsebot@bmo.tld
*2020-02-21T08:45:41Z*

Pushed by gwatson@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/c43cfbdad216
Fix race condition with memory pressure events. r=nical

---

## Comment 3 by cbrindusan@mozilla.com
*2020-02-21T16:34:32Z*

https://hg.mozilla.org/mozilla-central/rev/c43cfbdad216

---
