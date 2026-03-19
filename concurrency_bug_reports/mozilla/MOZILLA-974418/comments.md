# Comments for MOZILLA-974418

## Comment 0 by choller@mozilla.com
*2014-02-19T16:04:07Z*

Created attachment 8378327
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision file/tsan-trace100.txt) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by choller@mozilla.com
*2014-03-04T12:53:16Z*

I think the revision here was meant to be 44ba69cacd7e.

---

## Comment 2 by froydnj+bz@gmail.com
*2015-01-14T21:06:11Z*

This race is still present.

---

## Comment 3 by froydnj+bz@gmail.com
*2015-02-25T18:59:18Z*

Created attachment 8569360
js-jit-header-race.txt

Here's a more modern trace showing the same problem.  Jan, do you know if anybody's able to take a look at this?

---

## Comment 4 by jdemooij@mozilla.com
*2015-03-10T11:46:33Z*

Created attachment 8575233
Patch

Nathan, sorry for the delay.

The problem is that we set/clear the convertDoubleElements flag on the NewArray template object in IonBuilder and CodeGenerator accesses this field. With this patch we no longer modify the template object but store the flag on MNewArray instead.

We now also pass the convertDoubleElements flag to the NewArray VM function, to avoid an unnecessary double conversion later on when that path is used (might matter for some large arrays).

---

## Comment 5 by froydnj+bz@gmail.com
*2015-03-10T13:40:33Z*

(In reply to Jan de Mooij [:jandem] from comment #4)
> Nathan, sorry for the delay.

No problem, thanks for looking at this!

---

## Comment 6 by froydnj+bz@gmail.com
*2015-03-10T14:44:47Z*

...and just to confirm, the posted patch eliminates the data race according to a TSan run.

---

## Comment 7 by jdemooij@mozilla.com
*2015-03-19T09:13:26Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/a3a293a7d9ea

---

## Comment 8 by kwierso@gmail.com
*2015-03-20T02:18:35Z*

https://hg.mozilla.org/mozilla-central/rev/a3a293a7d9ea

---
