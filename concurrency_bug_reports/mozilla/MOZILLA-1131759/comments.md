# Comments for MOZILLA-1131759

## Comment 0 by froydnj+bz@gmail.com
*2015-02-10T20:49:47Z*

Created attachment 8562298
js-gc-race.txt

[cribbing from decoder's script, hopefully he won't mind]

The attached logfile shows a thread/data race detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

I'm not entirely sure why TSan thinks the function is called "runtime"; it's pretty obviously called MarkScriptData:

http://mxr.mozilla.org/mozilla-central/source/js/src/jsscript.cpp#2205

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by froydnj+bz@gmail.com
*2015-02-10T20:50:51Z*

Here, let's put the bug in the correct component. >.<

---

## Comment 2 by continuation@gmail.com
*2015-02-10T21:27:19Z*

Do you know what you were running to trigger this?  It looks like two different worker threads were racing on something.

---

## Comment 3 by froydnj+bz@gmail.com
*2015-02-10T22:06:53Z*

I was running dom/archivereader/test/.  The log says it took place just after the test_zip_in_zip.html test.  I've gotten it to happen twice, so...

---

## Comment 4 by continuation@gmail.com
*2015-02-10T22:55:11Z*

That test may do something like fire off a bunch of workers at once, and run tests on them in parallel, which I could imagine would end up testing this sort of raciness in the JS engine.

---

## Comment 5 by continuation@gmail.com
*2015-02-12T21:48:46Z*

Shu, do you have some idea what is going on here?  It looks like two different DOM workers are relazifying during GC and end up writing to the same location in a racy fashion.

---

## Comment 6 by shu@rfrn.org
*2015-02-14T01:30:50Z*

This is racing on setting a flag to true on a shared thing. I'll put up a patch that changes the flag to a release-acquire atomic.

---

## Comment 7 by shu@rfrn.org
*2015-02-14T01:33:33Z*

Created attachment 8564444
Atomicize SharedScriptData::marked.

---

## Comment 8 by terrence.d.cole@gmail.com
*2015-02-15T04:18:00Z*

Comment on attachment 8564444
Atomicize SharedScriptData::marked.

Review of attachment 8564444:
-----------------------------------------------------------------

Makes sense.

---

## Comment 9 by dveditz@mozilla.com
*2015-02-17T18:48:55Z*

This looks fairly benign, but I don't know what "marked" is relied on for.

---

## Comment 10 by shu@rfrn.org
*2015-02-17T19:43:09Z*

It's for making sure something isn't collected by GC. I would say this is sec low at most.

---

## Comment 11 by froydnj+bz@gmail.com
*2015-02-17T19:45:08Z*

(In reply to Shu-yu Guo [:shu] from comment #10)
> It's for making sure something isn't collected by GC. I would say this is
> sec low at most.

Something isn't collected by GC?  Does that mean that without this patch, something could be collected by GC that wasn't supposed to, and we could have (the GC equivalent of) a UAF?

---

## Comment 12 by shu@rfrn.org
*2015-02-17T19:52:28Z*

On second thought this isn't s-s at all. Please correct me if I'm wrong Terrence.

---

## Comment 13 by shu@rfrn.org
*2015-02-17T19:55:02Z*

(In reply to Nathan Froyd [:froydnj] [:nfroyd] from comment #11)
> (In reply to Shu-yu Guo [:shu] from comment #10)
> > It's for making sure something isn't collected by GC. I would say this is
> > sec low at most.
> 
> Something isn't collected by GC?  Does that mean that without this patch,
> something could be collected by GC that wasn't supposed to, and we could
> have (the GC equivalent of) a UAF?

No, the race is on 2 threads setting a marked field to true. The race, regardless of which thread wins, will result in the thing getting marked. Falsifying the field happens in another phase and isn't racy.

---

## Comment 14 by shu@rfrn.org
*2015-02-17T19:59:15Z*

Reading the flag doesn't race either as far as I can tell.

---

## Comment 15 by shu@rfrn.org
*2015-02-17T20:00:23Z*

forgot to NI Terrence per comment 12.

---

## Comment 16 by ryanvm@gmail.com
*2015-02-17T20:25:41Z*

https://hg.mozilla.org/mozilla-central/rev/4a21032847e0

---

## Comment 17 by terrence.d.cole@gmail.com
*2015-02-17T20:32:50Z*

(In reply to Shu-yu Guo [:shu] from comment #15)
> forgot to NI Terrence per comment 12.

Your analysis looks correct. The instance here is acquired by walking the script via the bytecode, so the shared bits can be updated simultaneously. Sweeping appears to be accessed via the runtime though, so should not race with other threads. (Caveat: I'm not at all familiar with SharedScript's ownership model.)

---

## Comment 18 by shu@rfrn.org
*2015-02-19T18:52:48Z*

backed out to investigate tsvgx regression:

https://hg.mozilla.org/integration/mozilla-inbound/rev/8d38dc1dcdeb

---

## Comment 19 by ryanvm@gmail.com
*2015-02-19T23:57:50Z*

Merge of backout:
https://hg.mozilla.org/mozilla-central/rev/8d38dc1dcdeb

---

## Comment 20 by jdemooij@mozilla.com
*2015-11-13T14:13:51Z*

According to :jseward this is the most common race in js/ after bug 1219401 lands.

Can we do a Try push and see if tsvgx is still unhappy? :)

---

## Comment 21 by shu@rfrn.org
*2015-11-18T02:02:09Z*

I'm assuming tsvgx runs under svgr. Try push here:

https://treeherder.mozilla.org/#/jobs?repo=try&revision=df5ba8fa257f

---

## Comment 22 by pulsebot@bmo.tld
*2015-12-05T02:01:39Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/3d00b054f0b0

---

## Comment 23 by cbook@mozilla.com
*2015-12-07T13:20:55Z*

https://hg.mozilla.org/mozilla-central/rev/3d00b054f0b0

---
