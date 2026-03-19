# Comments for MOZILLA-1342774

## Comment 0 by thinker.li@gmail.com
*2017-02-26T16:41:25Z*

Firefox is blocked with the log

 ###!!! ERROR: Potential deadlock detected

The backtrace of the main thread of the chrome process is as following lines

#2  0x00007ffff64cbb52 in PR_Lock (lock=0x7ffff6bac920)
    at /home/thinker/progm/mozilla-central/nsprpub/pr/src/pthreads/ptsynch.c:177
#3  0x00007fffe79eb86f in mozilla::OffTheBooksMutex::Lock() (this=0x7ffff6b1a4e0)   
    at /home/thinker/progm/mozilla-central/xpcom/threads/BlockingResourceBase.cpp:382
#4  0x00007fffe9ef4441 in profiler_start(int, double, char const**, unsigned int, char const**, unsigned int) (aEntries=10000000, aInterval=1, aFeatures=0x7fffb710e490, aFeatureCount=6, aThreadNameFilters=0x7fffb7abda90, aFilterCount=<optimized out>)
    at /home/thinker/progm/mozilla-central/tools/profiler/core/platform.cpp:1992
#5  0x00007fffe9ef4a7a in nsProfiler::StartProfiler(unsigned int, double, char const**, unsigned int, char const**, unsigned int) (this=<optimized out>, aEntries=<optimized out>, aInterval=<optimized out>, aFeatures=<optimized out>, aFeatureCount=<optimized out>, aThreadNameFilters=<optimized out>, aFilterCount=<optimized out>)
    at /home/thinker/progm/mozilla-central/tools/profiler/gecko/nsProfiler.cpp:92
#6  0x00007fffe79fe776 in NS_InvokeByIndex ()
    at /home/thinker/progm/mozilla-central/xpcom/reflect/xptcall/md/unix/xptcinvoke_asm_x86_64_unix.S:88

---

## Comment 1 by thinker.li@gmail.com
*2017-02-27T03:28:50Z*

Created attachment 8841413
Fix the deadlock caused by TaskTracer

There is a deadlock in |TracedTaskCommon::Init()|.

---

## Comment 2 by thinker.li@gmail.com
*2017-03-01T08:57:40Z*

Created attachment 8842338
Fix the deadlock caused by TaskTracer

r=cervantes

---

## Comment 3 by pulsebot@bmo.tld
*2017-03-01T17:07:16Z*

Pushed by ryanvm@gmail.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/acf42887c8a7
Fix the deadlock caused by TaskTracer. r=cervantes

---

## Comment 4 by kwierso@gmail.com
*2017-03-02T01:24:11Z*

https://hg.mozilla.org/mozilla-central/rev/acf42887c8a7

---
