# Comments for MOZILLA-1281385

## Comment 0 by jdemooij@mozilla.com
*2016-06-22T06:27:26Z*

Created attachment 8764133
Patch

In CompileInfo::isObservableFrameSlot, we call fun->needsCallObject(), which can race on the function's flags.

While this might be harmless (unrelated flags), caching this bit on the CompileInfo is simple and it's also faster (needsCallObject has to do a number of checks).

---

## Comment 1 by pulsebot@bmo.tld
*2016-06-30T06:36:09Z*

Pushed by jandemooij@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/3edd30710d5e
Cache the needsCallObject bit in CompileInfo to fix a TSan race. r=nbp

---

## Comment 2 by cbook@mozilla.com
*2016-07-01T09:22:46Z*

https://hg.mozilla.org/mozilla-central/rev/3edd30710d5e

---
