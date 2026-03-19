# Comments for MOZILLA-658177

## Comment 0 by chris@pearce.org.nz
*2011-05-19T05:31:34Z*

Created attachment 533538
Patch

No good deed goes unpunished. I landed Bug 652475 today, but that introduced a potential deadlock with `make xpcshell-tests`. It never showed up on TryServer for some reason, but aborts locally for me with a warning about potential deadlock.

http://pastebin.mozilla.org/1229597

The problem is I take the gVolumeScaleLock  and then read the media.volume_sale pref. I imagine that's taking a lock.

---

## Comment 1 by roc@ocallahan.org
*2011-05-19T05:39:15Z*

Comment on attachment 533538
Patch

Review of attachment 533538:
-----------------------------------------------------------------

---

## Comment 2 by chris@pearce.org.nz
*2011-05-19T09:02:30Z*

http://hg.mozilla.org/mozilla-central/rev/7ef763ba534b

---
