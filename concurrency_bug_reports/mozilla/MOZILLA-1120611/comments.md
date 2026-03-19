# Comments for MOZILLA-1120611

## Comment 0 by froydnj+bz@gmail.com
*2015-01-12T20:29:17Z*

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

I don't think this particular race is complicated, TSan is just not happy that multiple threads are reading and writing to gCMSIntent{,Initialized}.  Blacklisting them or turning them into lightweight Atomic<> variables is probably sufficient.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by froydnj+bz@gmail.com
*2015-01-12T21:19:33Z*

Created attachment 8547774
tsan-gfx-race.txt

Ah, the log would be helpful.

---

## Comment 2 by froydnj+bz@gmail.com
*2015-01-12T21:20:34Z*

*** Bug 1120610 has been marked as a duplicate of this bug. ***

---

## Comment 3 by continuation@gmail.com
*2015-01-12T21:21:10Z*

Looks like two image decoder threads racing.

---

## Comment 4 by continuation@gmail.com
*2015-01-12T21:22:09Z*

Specifically, on gCMSIntent.

---

## Comment 5 by continuation@gmail.com
*2015-01-12T21:24:21Z*

It looks like this was added in bug 910860.

---

## Comment 6 by continuation@gmail.com
*2015-01-13T15:57:50Z*

Jeff had a comment on this in the duped bug:

(In reply to Jeff Muizelaar [:jrmuizel] from comment #1)
> I expect this is mostly benign. The global that's being shared is basically
> just an optimization. Having the function run multiple times shouldn't
> really be a big deal.
> 
> That being said, the right way to fix this is probably to always call
> GetRenderingIntent from the main thread and pass the information through.

---

## Comment 7 by kats@bugmash.staktrace.com
*2015-01-13T20:33:21Z*

If all that's needed is an assignee then as the author of bug 910860 Milan should be it by default, or he can pass it on to somebody else.

---

## Comment 8 by milaninbugzilla@gmail.com
*2015-01-13T21:51:50Z*

I like Jeff's idea, just want to make sure we don't have a dependency on bug 971126 or worse, bug 972099.

Bug 910860 didn't introduce the race, but made the consequences worse, in that we went from:

if (gCMSIntent == -2) {
   ... bunch of stuff
   gCMSIntent = something not -2;
}

to:

if (!gCMSIntentIntialized) {
  gCMSIntentInitialized = true;
   ... bunch of stuff
}

so we would set the flat to "initialized" before we actually had the value set, so instead of doing the work twice, there is a better chance of returning the wrong (e.g., -2) value.

---

## Comment 9 by milaninbugzilla@gmail.com
*2015-01-13T22:19:01Z*

Created attachment 8548466
Don't cache the cms intent, it's already cached in the prefs. r=jrmuizelaar

---

## Comment 10 by milaninbugzilla@gmail.com
*2015-01-14T21:27:53Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=d54775f6e6dd

---

## Comment 11 by milaninbugzilla@gmail.com
*2015-01-15T18:03:48Z*

(In reply to Milan Sreckovic [:milan] from comment #10)
> https://treeherder.mozilla.org/#/jobs?repo=try&revision=d54775f6e6dd

Looks green.

---

## Comment 12 by milaninbugzilla@gmail.com
*2015-01-28T22:54:54Z*

Review ping.

---

## Comment 13 by cbook@mozilla.com
*2015-02-09T08:44:20Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/8b9ef69e9cfd

---

## Comment 14 by ryanvm@gmail.com
*2015-02-09T21:39:59Z*

https://hg.mozilla.org/mozilla-central/rev/8b9ef69e9cfd

---
