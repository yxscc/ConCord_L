# Comments for MOZILLA-1647406

## Comment 0 by jkratzer@mozilla.com
*2020-06-22T18:19:02Z*

Created attachment 9158297
log_ffp_asan_67585.log.89005.txt

The attached crash information was detected while running CI tests with ThreadSanitizer on mozilla-central revision 20200619-590d76562067.

For detailed crash information, see attachment.
General information about TSan reports
Why fix races?

Data races are undefined behavior and can cause crashes as well as correctness issues. Compiler optimizations can cause racy code to have unpredictable and hard-to-reproduce behavior.
Rating

If you think this race can cause crashes or correctness issues, it would be great to rate the bug appropriately as P1/P2 and/or indicating this in the bug. This makes it a lot easier for us to assess the actual impact that these reports make and if they are helpful to you.
False Positives / Benign Races

Typically, races reported by TSan are not false positives [1], but it is possible that the race is benign. Even in this case it would be nice to come up with a fix if it is easily doable and does not regress performance. Every race that we cannot fix will have to remain on the suppression list and slows down the overall TSan performance. Also note that seemingly benign races can possibly be harmful (also depending on the compiler, optimizations and the architecture) [2][3].

[1] One major exception is the involvement of uninstrumented code from third-party libraries.
[2] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[3] How to miscompile programs with "benign" data races: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf
Suppressing unfixable races

If the bug cannot be fixed, then a runtime suppression needs to be added in mozglue/build/TsanOptions.cpp. The suppressions match on the full stack, so it should be picked such that it is unique to this particular race. The bug number of this bug should also be included so we have some documentation on why this suppression was added.

---

## Comment 1 by a.beingessner@gmail.com
*2021-02-03T18:08:08Z*

This is racing on the value of the mConnectionShutdown RefPtr. The main thread is moving it out (nulling it out) while one of the mozStorage threads is checking it and then dereferencing it. This is a potential use-after-free.

Potentially introducing a lock is sufficient here, but it's always tricky when we're actively shutting a system down.

Permalink to problematic lines:

[Database::Shutdown](https://searchfox.org/mozilla-central/rev/927e525f481a93a8f63d27a78ae6201e42b1b1fb/toolkit/components/places/Database.cpp#2297-2298)

vs

[Database::GetStatement](https://searchfox.org/mozilla-central/rev/927e525f481a93a8f63d27a78ae6201e42b1b1fb/toolkit/components/places/Database.cpp#416)

---

## Comment 2 by a.beingessner@gmail.com
*2021-02-03T18:24:48Z*

Hey mak, could we get someone who knows this code to look into this?

---

## Comment 3 by mak@mozilla.com
*2021-02-04T15:05:34Z*

Good point, IsShutdownStarted can be used by multiple threads, so there should be some protection around mConnectionShutdown.
I'll see what we can do here.

---

## Comment 4 by mak@mozilla.com
*2021-02-11T17:40:40Z*

Created attachment 9202632
Bug 1647406 - Avoid a possible thread data race in PlacesShutdown. r=Standard8

---

## Comment 5 by pulsebot@bmo.tld
*2021-02-15T15:37:40Z*

Pushed by mak77@bonardo.net:
https://hg.mozilla.org/integration/autoland/rev/0a179c199826
Avoid a possible thread data race in PlacesShutdown. r=Standard8

---

## Comment 6 by btara@mozilla.com
*2021-02-16T03:16:54Z*

https://hg.mozilla.org/mozilla-central/rev/0a179c199826

---
