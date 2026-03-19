# Comments for MOZILLA-1471261

## Comment 0 by rhunt@eqrion.net
*2018-06-26T15:49:47Z*

There are some crashes mentioned in bug 1432531 that are caused by race conditions in our freetype and cairo-ft code.

---

## Comment 1 by rhunt@eqrion.net
*2018-06-26T18:54:10Z*

Here's a green try run with OMTP enabled on linux with some patches lsalzman wrote.

https://treeherder.mozilla.org/#/jobs?repo=try&revision=a839483173552e4852624d6e6f86429657775d8e

---

## Comment 2 by rhunt@eqrion.net
*2018-06-26T18:55:24Z*

Created attachment 8987922
Bug 1471261 - Fix race condition in cairo-ft when checking whether face is being used.

Review commit: https://reviewboard.mozilla.org/r/253204/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/253204/

---

## Comment 3 by rhunt@eqrion.net
*2018-06-26T18:55:24Z*

Created attachment 8987923
Bug 1471261 - Add global locking around FT_Load_Glyph to work around postscript hinter global data.

Review commit: https://reviewboard.mozilla.org/r/253206/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/253206/

---

## Comment 4 by lsalzman@mozilla.com
*2018-06-26T19:29:36Z*

Comment on attachment 8987922
Bug 1471261 - Fix race condition in cairo-ft when checking whether face is being used.

https://reviewboard.mozilla.org/r/253204/#review259776

---

## Comment 5 by lsalzman@mozilla.com
*2018-06-26T19:31:24Z*

Comment on attachment 8987923
Bug 1471261 - Add global locking around FT_Load_Glyph to work around postscript hinter global data.

https://reviewboard.mozilla.org/r/253206/#review259778

---

## Comment 6 by pulsebot@bmo.tld
*2018-06-26T19:39:37Z*

Pushed by rhunt@eqrion.net:
https://hg.mozilla.org/integration/mozilla-inbound/rev/1163e09adf4e
Fix race condition in cairo-ft when checking whether face is being used. r=lsalzman
https://hg.mozilla.org/integration/mozilla-inbound/rev/bb3a0360cf74
Add global locking around FT_Load_Glyph to work around postscript hinter global data. r=lsalzman

---

## Comment 7 by dluca@mozilla.com
*2018-06-27T10:30:02Z*

https://hg.mozilla.org/mozilla-central/rev/1163e09adf4e
https://hg.mozilla.org/mozilla-central/rev/bb3a0360cf74

---
