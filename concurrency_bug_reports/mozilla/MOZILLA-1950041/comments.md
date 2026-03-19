# Comments for MOZILLA-1950041

## Comment 0 by pbone@mozilla.com
*2025-02-24T08:42:24Z*

This doesn't happen in practice because nothing in Firefox deletes an arena off-main-thread.  But fixing this will make it safer to use arenas.

Thread 1: running MayPurgeStep, finds arena in the list, releases list lock.
Thread 2: Destroys arena.
Thread 1: Attempts to purge destroyed arena.

There's a couple of other related cases such as when a Purge() is already underway but releases the lock for the system call.  this wasn't previously a problem because although it released the lock it was synchronous with an explicit call to free() or realloc() or the arena collection lock was held for the duration of the purge.

---

## Comment 1 by pbone@mozilla.com
*2025-02-24T08:57:00Z*

Created attachment 9467921
Bug 1950041 - Fix a comment r=glandium

---

## Comment 2 by pbone@mozilla.com
*2025-02-24T08:57:15Z*

Created attachment 9467922
Bug 1950041 - Use an enum for Purge()'s return value r=glandium

---

## Comment 3 by pbone@mozilla.com
*2025-02-24T08:57:24Z*

Created attachment 9467923
Bug 1950041 - Delay destruction of an arena until purging is complete r=glandium

---

## Comment 4 by pbone@mozilla.com
*2025-02-24T08:59:48Z*

Beta is unaffected because no code currently deletes arenas off-main-thread and all delayed purge occurs on the main thread.

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2025-02-24T09:43:18Z*

Set release status flags based on info from the regressing bug 1903758

---

## Comment 6 by jstutte@mozilla.com
*2025-02-24T13:28:56Z*

(In reply to BugBot [:suhaib / :marco/ :calixte] from comment #5)
> Set release status flags based on info from the regressing bug 1903758

Note that we currently do not delete arenas off main thread, so there is no release impact.

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2025-03-04T14:45:11Z*

Set release status flags based on info from the regressing bug 1903758

---

## Comment 8 by pbone@mozilla.com
*2025-03-05T07:21:53Z*

Created attachment 9469894
Bug 1950041 - Use an enum for the kind of purge condition r=glandium

---

## Comment 9 by pbone@mozilla.com
*2025-03-06T09:38:55Z*

Note that this only applies to private arenas which were safe for deletion before Bug 1903758.  Thread-local (aka public) arenas aren't safe for deletion because they're used implicitly (Bug 1364359).

---

## Comment 10 by dsmith@mozilla.com
*2025-03-11T13:55:05Z*

Hi :pbone! were you going to land this on 138? Since this doesn't affect beta, wondering if you should land soon for it to get good bake time in nightly.

---

## Comment 11 by pbone@mozilla.com
*2025-03-13T01:12:11Z*

Hi Dianna,  Yes this should land soon.  Bug 1947687 is landing now which this depends on.

Nightly is also currently unaffected like beta,  It's a theoretical thing that we're not making use of yet in Firefox.

---

## Comment 12 by pulsebot@bmo.tld
*2025-03-13T05:40:58Z*

Pushed by pbone@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/70ec52f9316c
Fix a comment r=glandium
https://hg.mozilla.org/integration/autoland/rev/6771560ca736
Use an enum for the kind of purge condition r=glandium
https://hg.mozilla.org/integration/autoland/rev/2efb94b34159
Use an enum for Purge()'s return value r=glandium
https://hg.mozilla.org/integration/autoland/rev/267514795e90
Delay destruction of an arena until purging is complete r=glandium,jstutte

---

## Comment 13 by sstanca@mozilla.com
*2025-03-13T10:38:39Z*

https://hg.mozilla.org/mozilla-central/rev/70ec52f9316c
https://hg.mozilla.org/mozilla-central/rev/6771560ca736
https://hg.mozilla.org/mozilla-central/rev/2efb94b34159
https://hg.mozilla.org/mozilla-central/rev/267514795e90

---

## Comment 14 by pbone@mozilla.com
*2025-03-24T03:55:27Z*

*** Bug 1935086 has been marked as a duplicate of this bug. ***

---
