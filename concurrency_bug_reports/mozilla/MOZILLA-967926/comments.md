# Comments for MOZILLA-967926

## Comment 0 by choller@mozilla.com
*2014-02-05T00:27:30Z*

Created attachment 8370440
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision 44ba69cacd7e) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by jdemooij@mozilla.com
*2014-02-05T10:11:34Z*

This looks like a PJS race.

---

## Comment 2 by shu@rfrn.org
*2014-02-06T21:45:11Z*

This is a write-write race on |hasUncompiledCallTarget_ = true| on IonScripts. The value is never read in parallel. Looks benign to me. How do I annotate it as such?

---

## Comment 3 by shu@rfrn.org
*2014-02-06T22:07:38Z*

Can a compiler ever generate bad code for this kind of races? I don't know much about the ARM code that this would generate.

---

## Comment 4 by choller@mozilla.com
*2014-02-07T00:10:29Z*

This can likely be fixed with mozilla::Atomic<bool>, added in bug 965837.

---

## Comment 5 by shu@rfrn.org
*2014-02-07T01:27:10Z*

Created attachment 8371988
Make hasUncompiledCallTarget_ Atomic to be extra careful.

---

## Comment 6 by shu@rfrn.org
*2014-02-08T01:40:32Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/f4d4a49ca5bf
https://hg.mozilla.org/integration/mozilla-inbound/rev/8a4682dd96b6

---

## Comment 7 by philringnalda@gmail.com
*2014-02-09T03:27:38Z*

https://hg.mozilla.org/mozilla-central/rev/f4d4a49ca5bf
https://hg.mozilla.org/mozilla-central/rev/8a4682dd96b6

---
