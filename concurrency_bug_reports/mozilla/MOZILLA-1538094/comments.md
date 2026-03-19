# Comments for MOZILLA-1538094

## Comment 0 by lhansen@mozilla.com
*2019-03-22T08:41:05Z*

This at least needs investigation, and either a fix or a dead-comment removal.

Excerpt from a mail thread.  I wrote:

> In TraceDataRelocations() in the ARM64 assembler there are some comments about cache flushing, see https://searchfox.org/mozilla-central/source/js/src/jit/arm64/Assembler-arm64.cpp#605 et seq.
>
> It's not clear what those comments might be referring to but the best bet is icache, and given that the caller of this function carries a comment about writable jit code, that seems plausible.
> 
> Is this (a) missing work that must be completed for safety, (b) missing work that is just an optimization opportunity, (c) misleading comments?

and Jan responded:

> Yeah, I think this needs an icache flush..
>
> ARM32 does it here: https://searchfox.org/mozilla-central/rev/7c20ad925005fbad7b8e08813115f1ec7fa1c248/js/src/jit/arm/Assembler-arm.cpp#737-740
> (Is it true that icache flushing isn't necessary for pool entries, as that comment suggests? Might be ARM6 only.)

---

## Comment 1 by sean.stangl@gmail.com
*2019-03-22T14:27:45Z*

> Is it true that icache flushing isn't necessary for pool entries, as that comment suggests?

ARM architectures have a D cache and an I cache. Data is read out of the D cache, and instructions are read out of the I cache. When a memory address is modified, that change is made in the D cache. Eventually the D cache is synced to memory. The I cache can then be refreshed from that memory (but never from the D cache directly). The function `vixl::EnsureIAndDCacheCoherency()` syncs the D cache to memory, and then flushes the I cache so that it will reload from memory.

Pool entries only hit the D cache and therefore don't require explicit syncing, because if you're not involving the I cache, it's functionally identical to the L caches on x86_64.

> Yeah, I think this needs an icache flush.. ARM32 does it here:

The ARM32 code doesn't flush in case of `LDR`. The ARM64 code asserts that the instruction is always `LDR`.

So I think the comments were just worried about something that is not a problem. I believe we do not need to flush anything.

This is assuming of course that it's in the context of a single thread, which it is here.

---

## Comment 2 by nicolas.b.pierron@mozilla.com
*2019-03-25T18:30:38Z*

I agree with Sean comment (comment 1), and I will also note that I have not spotted any issue while testing with Bug 1441436, which implements the instruction cache flushing.

---

## Comment 3 by lhansen@mozilla.com
*2019-03-26T08:03:19Z*

Created attachment 9053519
Bug 1538094 - Remove misleading TODO comments. r?nbp

---

## Comment 4 by lhansen@mozilla.com
*2019-03-26T08:04:18Z*

Jan, can you open this?  It's not a security concern.

---

## Comment 5 by jdemooij@mozilla.com
*2019-03-26T08:30:35Z*

Opening as requested.

---

## Comment 6 by pulsebot@bmo.tld
*2019-03-26T12:54:42Z*

Pushed by lhansen@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/78d7e3aaf504
Remove misleading TODO comments. r=nbp

---

## Comment 7 by ncsoregi@mozilla.com
*2019-03-26T17:46:22Z*

https://hg.mozilla.org/mozilla-central/rev/78d7e3aaf504

---

## Comment 8 by peterv@propagandism.org
*2019-03-28T13:35:42Z*

https://hg.mozilla.org/projects/ash/rev/78d7e3aaf5042c3d33aaa5540357645eb3afb914
Bug 1538094 - Remove misleading TODO comments. r=nbp

---
