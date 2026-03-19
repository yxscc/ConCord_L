# Comments for MOZILLA-1716850

## Comment 0 by stransky@redhat.com
*2021-06-16T18:30:46Z*

When popup is closed there's a message on debug build:

###!!! ERROR: Potential deadlock detected:
=== Cyclical dependency starts at
--- Mutex : WindowSurfaceWayland lock calling context
  [stack trace unavailable]

--- Next dependency:
--- Mutex : MozContainer lock (currently acquired)
 calling context
  [stack trace unavailable]

=== Cycle completed at
--- Mutex : WindowSurfaceWayland lock calling context
  [stack trace unavailable]

Deadlock may happen for some other execution

[Parent 31358, Main Thread] WARNING: Potential deadlock detected:
Cyclical dependency starts at
Mutex : WindowSurfaceWayland lock
Next dependency:
Mutex : MozContainer lock (currently acquired)
Cycle completed at
Mutex : WindowSurfaceWayland lock
Deadlock may happen for some other execution

: file /raid/src3/xpcom/threads/BlockingResourceBase.cpp:247

---

## Comment 1 by stransky@redhat.com
*2021-06-16T19:56:20Z*

Created attachment 9227526
Bug 1716850 [Wayland] Don't lock WindowSurfaceWayland at WindowSurfaceWayland::Reset(), r?rmader

---

## Comment 2 by stransky@redhat.com
*2021-06-16T19:56:23Z*

Created attachment 9227527
Bug 1716850 [Wayland] Call WindowSurfaceWayland::Reset() from moz_container_wayland_surface_create_locked(), r?rmader



Depends on D118078

---

## Comment 3 by robert.mader@posteo.de
*2021-06-16T20:15:28Z*

For the record, issues like these make me even more eager to land bug 1708416 so we can hopefully avoid some complexity involved here.

---

## Comment 4 by pulsebot@bmo.tld
*2021-06-16T20:40:07Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/09e90d1b7c7b
[Wayland] Don't lock WindowSurfaceWayland at WindowSurfaceWayland::Reset(), r=rmader
https://hg.mozilla.org/integration/autoland/rev/8f1b77b41092
[Wayland] Call WindowSurfaceWayland::Reset() from moz_container_wayland_surface_create_locked(), r=rmader

---

## Comment 5 by abutkovits@mozilla.com
*2021-06-17T04:31:17Z*

https://hg.mozilla.org/mozilla-central/rev/09e90d1b7c7b
https://hg.mozilla.org/mozilla-central/rev/8f1b77b41092

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2021-06-17T12:16:48Z*

Set release status flags based on info from the regressing bug 1716563

---
