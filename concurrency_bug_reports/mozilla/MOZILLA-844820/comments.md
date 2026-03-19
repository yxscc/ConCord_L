# Comments for MOZILLA-844820

## Comment 0 by cdiehl@mozilla.com
*2013-02-25T14:21:14Z*

Created attachment 717860
trace

During Firefox start-up with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by khuey@kylehuey.com
*2013-02-25T15:11:43Z*

This is probably the nsTArray empty header thing.

---

## Comment 2 by justin.lebar+bug@gmail.com
*2013-02-25T16:41:23Z*

We should just fix this issue; it's a simple bug.

---

## Comment 3 by justin.lebar+bug@gmail.com
*2013-02-25T16:45:21Z*

The helgrind bug is bug 828947.

---

## Comment 4 by justin.lebar+bug@gmail.com
*2013-02-25T17:00:11Z*

Created attachment 717915
Patch, v1

---

## Comment 5 by justin.lebar+bug@gmail.com
*2013-02-25T17:02:47Z*

https://tbpl.mozilla.org/?tree=Try&rev=7b53a7a6885e

---

## Comment 6 by justin.lebar+bug@gmail.com
*2013-02-25T17:04:36Z*

Comment on attachment 717915
Patch, v1

Erm, this isn't exactly what I meant.

---

## Comment 7 by justin.lebar+bug@gmail.com
*2013-02-25T17:06:29Z*

Created attachment 717917
Patch, v2

---

## Comment 8 by justin.lebar+bug@gmail.com
*2013-02-25T17:07:30Z*

https://tbpl.mozilla.org/?tree=Try&rev=d98080210c95

---

## Comment 9 by justin.lebar+bug@gmail.com
*2013-02-26T03:54:42Z*

I wonder if those reftest failures are just an unlucky coincidence...

---

## Comment 10 by bzbarsky@mit.edu
*2013-02-26T15:04:20Z*

Comment on attachment 717917
Patch, v2

r=me

---

## Comment 11 by justin.lebar+bug@gmail.com
*2013-02-26T16:25:19Z*

I'm going to guess that the frequent orange isn't my fault here.

https://hg.mozilla.org/integration/mozilla-inbound/rev/dfb8986b9c14

---

## Comment 12 by emorley@mozilla.com
*2013-02-27T13:51:08Z*

https://hg.mozilla.org/mozilla-central/rev/dfb8986b9c14

---
