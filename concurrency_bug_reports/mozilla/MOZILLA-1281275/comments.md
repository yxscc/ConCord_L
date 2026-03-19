# Comments for MOZILLA-1281275

## Comment 0 by jdemooij@mozilla.com
*2016-06-21T20:18:47Z*

The main thread calls Debugger::setupTraceLogger -> TraceLogEnableTextId

A background compilation thread does CodeGeneratorShared::emitTracelogScript -> TraceLogTextIdEnabled.

Should we cancel compilations before we change TraceLogger settings?

---

## Comment 1 by hv1989@gmail.com
*2016-06-21T20:25:53Z*

we call ReleaseAllJITCode in TraceLoggerThreadState::enableTextId.
IIUC that should cancel all compilations currently happening, right?

---

## Comment 2 by jdemooij@mozilla.com
*2016-06-22T05:38:35Z*

Created attachment 8764126
Patch

(In reply to Hannes Verschore [:h4writer] from comment #1)
> we call ReleaseAllJITCode in TraceLoggerThreadState::enableTextId.
> IIUC that should cancel all compilations currently happening, right?

Ah yes, we just have to cancel before we change the arrays. This fixes the TSan failure.

---

## Comment 3 by pulsebot@bmo.tld
*2016-07-04T07:51:28Z*

Pushed by jandemooij@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/5dd168681220
Fix a TSan data race in TraceLogger enabledTextIds. r=h4writer

---

## Comment 4 by philringnalda@gmail.com
*2016-07-04T22:04:51Z*

https://hg.mozilla.org/mozilla-central/rev/5dd168681220

---
