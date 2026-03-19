# Comments for MOZILLA-1475270

## Comment 0 by mortimergoro@gmail.com
*2018-07-12T15:12:45Z*

Firefox Reality pauses the compositor when gfxVRExternal presentation begins.

There is a race condition which causes a deadlock. It happens when pausing the compositor while gfxVRExternal is waiting for a SubmitFrame result.

---

## Comment 1 by mortimergoro@gmail.com
*2018-07-12T15:25:28Z*

Created attachment 8991651
Fixes the deadlock race condition

Submited patch that fixes the deadlock race condition

---

## Comment 2 by kearwood@kearwood.com
*2018-07-12T18:55:24Z*

Comment on attachment 8991651
Fixes the deadlock race condition

Review of attachment 8991651:
-----------------------------------------------------------------

Thanks for tracking this down!  We need just a couple small modifications to land this:

Adding this flag is a good idea; however, it would be best to minimize the amount of platform specific members and code.  WE could rename to something describing its effect, in a way useful for all platforms.
I would suggest renaming to "mSuppressFrames" and removing the #ifdef around the early exit added to gfxVRExternal.cpp.
Also, any new members added to VRDisplayState need to be included in the IPC serialization code in VRMessageUtils.h.

---

## Comment 3 by mortimergoro@gmail.com
*2018-07-12T19:44:00Z*

Created attachment 8991725
supress_frames_api.diff

Latest patch with the modifications that Kip recommended

---

## Comment 4 by kearwood@kearwood.com
*2018-07-12T20:20:47Z*

Comment on attachment 8991725
supress_frames_api.diff

Looks good thanks!

---

## Comment 5 by pulsebot@bmo.tld
*2018-07-12T20:54:48Z*

Pushed by kgilbert@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/452da58e5a47
Avoid deadlock when pausing the compositor while gfxVRExternal is waiting for a SubmitFrame result; r=kip

---

## Comment 6 by ebalazs@mozilla.com
*2018-07-13T08:57:29Z*

https://hg.mozilla.org/mozilla-central/rev/452da58e5a47

---
