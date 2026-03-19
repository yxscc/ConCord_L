# Comments for MOZILLA-1805631

## Comment 0 by jcoppeard@mozilla.com
*2022-12-14T10:12:01Z*

This trace method can also cause a race during parallel marking as it always updates the view's data pointer regardless of whether it has changed.

---

## Comment 1 by jcoppeard@mozilla.com
*2022-12-14T11:45:21Z*

Created attachment 9308219
Bug 1805631 - Don't update array buffer view object's data pointer if it hasn't changed r?sfink


Along the same lines as recent changes, it is unnecessary to update this if it
hasn't changed and it can cause a data race when during parallel marking.

---

## Comment 2 by pulsebot@bmo.tld
*2022-12-14T20:54:10Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/9e1bb956dc0d
Don't update array buffer view object's data pointer if it hasn't changed r=sfink

---

## Comment 3 by smolnar@mozilla.com
*2022-12-15T09:32:32Z*

https://hg.mozilla.org/mozilla-central/rev/9e1bb956dc0d

---
