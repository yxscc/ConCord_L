# Comments for MOZILLA-1261344

## Comment 0 by paolo.mozmail@amadzone.org
*2016-04-01T13:02:03Z*

DownloadSaver objects should not change the state of Download objects directly. This bug fixes a possible race condition related to that issue when Application Reputation blocking occurs.

---

## Comment 1 by paolo.mozmail@amadzone.org
*2016-04-01T13:07:27Z*

Created attachment 8737171
MozReview Request: Bug 1261344 - Fix race condition with the state of Download objects when Application Reputation blocking occurs. r=mak

Review commit: https://reviewboard.mozilla.org/r/43783/diff/#index_header
See other reviews: https://reviewboard.mozilla.org/r/43783/

---

## Comment 2 by paolo.mozmail@amadzone.org
*2016-04-01T13:15:57Z*

This race condition occurred to me a while ago when looking at an unrelated bug about the placeholder file.

At some point we might want to refactor this logic to use a DownloadAttempt object or something similar, where Download provides a view onto the DownloadAttempt state thus making the filtering for past attempts unnecessary, but it's a major change and I'd leave that for the future.

It also occurs to me that the OS.File accesses we currently do in the Download object for blocking and unblocking should be ideally delegated to the DownloadSaver or the DownloadTarget. The Download object should only deal with the state handling and with making sure the DownloadSaver does not race with itself.

---

## Comment 3 by mak@mozilla.com
*2016-04-07T14:52:53Z*

Comment on attachment 8737171
MozReview Request: Bug 1261344 - Fix race condition with the state of Download objects when Application Reputation blocking occurs. r=mak

https://reviewboard.mozilla.org/r/43783/#review41533

LGTM

::: toolkit/components/jsdownloads/src/DownloadCore.jsm:444
(Diff revision 1)
> +      }
> +
> +      if ("hasBlockedData" in aOptions) {
> +        this.hasBlockedData = aOptions.hasBlockedData;
> +        changeMade = true;
> +      }

could also be rewritten as a loop through ["progress", "hasPartialData", "hasBlockedData"]
Maybe also including contentType?

Actually, is there a specific reason contentType checks if there's a difference in the value before setting changeMade while these don't?

---

## Comment 4 by paolo.mozmail@amadzone.org
*2016-04-18T10:35:00Z*

(In reply to Marco Bonardo [::mak] from comment #3)
> Actually, is there a specific reason contentType checks if there's a
> difference in the value before setting changeMade while these don't?

No, it was just not needed in the specific case, but I've added the checks when rewriting as a loop.

---

## Comment 5 by paolo.mozmail@amadzone.org
*2016-04-18T13:19:37Z*

Comment on attachment 8737171
MozReview Request: Bug 1261344 - Fix race condition with the state of Download objects when Application Reputation blocking occurs. r=mak

Review request updated; see interdiff: https://reviewboard.mozilla.org/r/43783/diff/1-2/

---

## Comment 6 by pulsebot@bmo.tld
*2016-04-19T10:30:00Z*

https://hg.mozilla.org/integration/fx-team/rev/29d7a174bdb4

---

## Comment 7 by cbook@mozilla.com
*2016-04-20T09:56:34Z*

https://hg.mozilla.org/mozilla-central/rev/29d7a174bdb4

---
