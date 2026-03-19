# Comments for MOZILLA-1257186

## Comment 0 by jseward@acm.org
*2016-03-16T14:17:20Z*

Created attachment 8731255
race-getAllocKind

The attached logfile shows a data race detected by TSan (ThreadSanitizer).

* Specific information about this bug

This looks like a bitfield race, on fields in the class Arena in
js/src/gc/Heap.h.  Specifically, the following fields are packed
into a single machine word

  size_t allocKind : 8;
  size_t hasDelayedMarking : 1;
  size_t allocatedDuringIncremental : 1;
  size_t markOverflow : 1;
  size_t auxNextLink : JS_BITS_PER_WORD - 8 - 1 - 1 - 1;

auxNextLink will have size 21 or 53 bits on a 32 or 64 bit platform,
respectively.  Assignments to auxNextLink cannot be done atomically
and necessarily involve a read-modify-write of the entire word, which
includes the preceding 4 fields.

Hence the following apparently harmless fragment

   T1: allocKind = X       T2: auxNextLink = Y

can lead to the allocKind assignment being lost, in the following
interleaving:

       T1                         T2

                                  uint32_t temp = (read containing word)
       allocKind = X  (8 bit atomic store to one byte of the word)
                                  temp = temp & ~MASK
                                  temp = temp | ((X << SHIFT) & MASK)
                                  (write containing word) = temp

* General information about TSan, data races, etc.

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause unacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1][2].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong
[2] _How to miscompile programs with "benign" data races_: https://www.usenix.org/legacy/events/hotpar11/tech/final_files/Boehm.pdf

---

## Comment 1 by jcoppeard@mozilla.com
*2016-03-16T16:12:39Z*

We can change the way compacting works to not use the auxNextLink pointer by handing list of arenas to background update tasks as (first, list) arena pointer pairs.  This would make the thread coordination less efficient as we wouldn't be able to have a list encompassing more than one arena kind (we have to traverse using the arena's next pointer) but I don't think that would make much difference in practice.

---

## Comment 2 by jcoppeard@mozilla.com
*2016-03-17T09:48:53Z*

Created attachment 8731610
bug1257186-compacting-race

As described above plus a little refactoring.

---

## Comment 3 by jcoppeard@mozilla.com
*2016-03-17T11:34:51Z*

Created attachment 8731656
bug1257186-compacting-race

...and uploading non-empty patch this time.

---

## Comment 4 by jseward@acm.org
*2016-03-17T12:23:07Z*

(In reply to Jon Coppeard (:jonco) from comment #3)
> bug1257186-compacting-race
> ...and uploading non-empty patch this time.

This does appear to get rid of the races, yes!  +1 from me.

---

## Comment 5 by terrence.d.cole@gmail.com
*2016-03-17T17:40:53Z*

Comment on attachment 8731656
bug1257186-compacting-race

Review of attachment 8731656:
-----------------------------------------------------------------

That's a nice cleanup too!

---

## Comment 6 by pulsebot@bmo.tld
*2016-03-18T10:16:20Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/162fce03a86b

---

## Comment 7 by ryanvm@gmail.com
*2016-03-19T15:41:54Z*

https://hg.mozilla.org/mozilla-central/rev/162fce03a86b

---
