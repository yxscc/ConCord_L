# Comments for MOZILLA-1266458

## Comment 0 by jseward@acm.org
*2016-04-21T16:20:17Z*

ObjectGroup::flags_ appears to be a collection of bitfields with
various uses.  I am seeing races on it during GC,
in ObjectGroup::setGeneration.

STR: do a TSan-enabled build.  Then:

TSAN_OPTIONS=suppressions=/home/sewardj/MOZ/SUPPS/tsan-empty.txt \
   DISPLAY=:1.0 ./mach xpcshell-test --sequential --log-mach - \
   browser/extensions/loop/chrome/test/xpcshell/test_looprooms.js 2>&1 \
   | tee spew-23-tsan-2 | grep SUMMARY

It doesn't always happen, but maybe on every other run.  Run the above
till you get a line containing this

  js/src/vm/ObjectGroup.h:417:16 in setGeneration

---

## Comment 1 by jseward@acm.org
*2016-04-21T16:22:37Z*

Created attachment 8743924
race-setGeneration

TSan complaints (one of several).  Note that the read size is
always missing -- jonco says, probably due to it being in JIT
generated code.

---

## Comment 2 by jseward@acm.org
*2016-04-21T16:23:13Z*

s/read size/read side/.  Duh.

---

## Comment 3 by jdemooij@mozilla.com
*2016-04-21T16:57:29Z*

It's a bit weird, the write is by the main thread, but the read is by a DOM worker. Maybe the shared self-hosting compartment?

---

## Comment 4 by jcoppeard@mozilla.com
*2016-04-29T13:15:31Z*

The problem here is update of the ObjectGroup's generation when it is lazily swept racing with reads of other parts of the flags words on another thread.

I'm not sure what the best solution is to this.  Some ideas:
 - make that flags atomic
    - only works if the generation bits are updated by a single thread (as is the case)
    - would need to compile atomic access instructions if the flags are access by JIT code
 - split the flags into multiple words
    - increases object size
 - store the generation count on the arena
    - would need to lazily sweep whole arenas in one go
    - storing it in the arena flags leads to a race there as these are also read off main thread

---

## Comment 5 by kwright@mozilla.com
*2021-01-27T01:34:35Z*

Looks like the flags were removed in Bug 1673553 so this is no longer an issue.

---
