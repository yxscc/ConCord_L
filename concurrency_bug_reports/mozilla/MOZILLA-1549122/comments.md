# Comments for MOZILLA-1549122

## Comment 0 by dharvey@mozilla.com
*2019-05-04T23:25:38Z*

https://bugzilla.mozilla.org/show_bug.cgi?id=1549075#c12 explains a deadlock that could be hit if search extensions were upgraded on startup, that bug is being fixed in a different way so this will no longer get hit, but we should prevent against it

---

## Comment 1 by mixedpuppy@gmail.com
*2019-05-05T01:09:34Z*

I'm going to argue that this is a P1 since there is a potential for a deadlock if updates happen on startup, and if that happens we're all kinds of broke.

---

## Comment 2 by dharvey@mozilla.com
*2019-05-06T11:07:29Z*

Created attachment 9062890
Bug 1549122 - Duct tape to prevent deadlock when search extensions upgraded on startup.

---

## Comment 3 by pulsebot@bmo.tld
*2019-05-06T11:38:35Z*

Pushed by archaeopteryx@coole-files.de:
https://hg.mozilla.org/mozilla-central/rev/a40e9f3da7ac
Duct tape to prevent deadlock when search extensions upgraded on startup. r=mikedeboer a=Aryx

---

## Comment 4 by rob@robwu.nl
*2019-05-06T12:16:48Z*

I'm looking for a permanent fix.

---

## Comment 5 by ehenry@mozilla.com
*2019-05-06T16:38:06Z*

Assuming other branches are affected; please change the flag if that's not correct.

---

## Comment 6 by gijskruitbosch+bugs@gmail.com
*2019-05-06T16:43:03Z*

My understanding is this bustage relates to the new search-engines-as-addons code, so 66 and 67 are unaffected. Mike (or someone else on the search team), can you confirm and if so update the release flags accordingly? Thanks.

---

## Comment 7 by gijskruitbosch+bugs@gmail.com
*2019-05-06T16:43:18Z*

Hey look, a mid-air.

---

## Comment 8 by dharvey@mozilla.com
*2019-05-07T14:18:33Z*

*** Bug 1549277 has been marked as a duplicate of this bug. ***

---

## Comment 9 by mixedpuppy@gmail.com
*2019-06-04T16:08:12Z*

reassigning to dale since a patch has landed on this.  I'll create a new bug for overall refactoring of the search extension loading.

---

## Comment 10 by dharvey@mozilla.com
*2019-06-04T22:04:15Z*

Shanes refactor will likely fix this in a more elegant way on the addon side but will limit this bug for tracking the quick fix

---
