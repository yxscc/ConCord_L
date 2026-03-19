# Comments for MOZILLA-1219401

## Comment 0 by froydnj+bz@gmail.com
*2015-10-28T19:19:56Z*

Created attachment 8680164
TSan stack trace

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

This race happens fairly frequently.  In the attached race (which is typical), we have the main thread calling JSScript::setIonScript, and a helper thread noticing that (I guess for compiling the script?).  TSan says there is a lock held for the read side of the race, but I'm guessing this is related to the pool of helper threads, rather than a lock guaranteed to guard access to this member.

Turning this variable into a relaxed atomic seems like a possibility, but that seems like a sloppy way to take care of it.  ni? to Jan to straighten out my hypothesis.

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by jdemooij@mozilla.com
*2015-11-06T11:35:08Z*

Sorry for the delay. Is it possible this started when bug 1212469 landed 3 weeks ago, or did you see similar reports before that?

---

## Comment 2 by froydnj+bz@gmail.com
*2015-11-06T13:49:48Z*

(In reply to Jan de Mooij [:jandem] from comment #1)
> Sorry for the delay. Is it possible this started when bug 1212469 landed 3
> weeks ago, or did you see similar reports before that?

I haven't been running TSan builds regularly.  This was the first time I've seen it, though, so I assume it started fairly recently (in the last several weeks or so).

---

## Comment 3 by jdemooij@mozilla.com
*2015-11-06T13:54:34Z*

(In reply to Nathan Froyd [:froydnj] from comment #2)
> I haven't been running TSan builds regularly.  This was the first time I've
> seen it, though, so I assume it started fairly recently (in the last several
> weeks or so).

Thanks!

---

## Comment 4 by jseward@acm.org
*2015-11-09T12:48:21Z*

This is one of our most frequent races now, at least when running xpcshell tests.
(1473 out of a total of 12343 total reported races.)

STR: apply patch from bug 1222043, then:

TSAN_OPTIONS=suppressions=/home/sewardj/MOZ/SUPPS/tsan-empty.txt DISPLAY=:1.0 \
   ./mach xpcshell-test --sequential --log-mach - \
   browser/components/newtab/tests/xpcshell/test_RemoteNewTabUtils.js 2>&1

---

## Comment 5 by jdemooij@mozilla.com
*2015-11-09T13:45:52Z*

I'll fix it this week.

---

## Comment 6 by jdemooij@mozilla.com
*2015-11-12T16:15:08Z*

Created attachment 8686646
Patch

With this patch we don't call script->hasIonScript() from background compilation threads, but use a bool on the builder instead.

---

## Comment 7 by hv1989@gmail.com
*2015-11-12T16:30:40Z*

Comment on attachment 8686646
Patch

Review of attachment 8686646:
-----------------------------------------------------------------

lgtm

---

## Comment 8 by jseward@acm.org
*2015-11-13T11:42:17Z*

(In reply to Jan de Mooij [:jandem] from comment #6)
> Created attachment 8686646
> Patch

This appears to remove the race, as far as tsan is concerned.  So, lgtm too.

---

## Comment 9 by pulsebot@bmo.tld
*2015-11-13T14:50:43Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/d8527c812156

---

## Comment 10 by philringnalda@gmail.com
*2015-11-14T21:25:10Z*

https://hg.mozilla.org/mozilla-central/rev/d8527c812156

---
