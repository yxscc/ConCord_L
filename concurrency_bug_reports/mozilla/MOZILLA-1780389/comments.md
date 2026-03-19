# Comments for MOZILLA-1780389

## Comment 0 by stransky@redhat.com
*2022-07-20T13:08:02Z*

See https://bugzilla.mozilla.org/show_bug.cgi?id=1780190#c1
moz_container_wayland_add_initial_draw_callback() can cause deadlock.

---

## Comment 1 by stransky@redhat.com
*2022-07-20T13:21:33Z*

Created attachment 9286236
Bug 1780389 [Wayland] Implement RAII class MozContainerSurfaceLock to get&lock wl_surface of moz_container r?emilio


With this patch moz_container_wayland_surface_lock() always locks MozContainer and needs to be paired with moz_container_wayland_surface_unlock() even if it fails and returns nullptr.
Split moz_container_wayland_add_initial_draw_callback() to two new functions:

- moz_container_wayland_add_initial_draw_callback_locked() is called on locked container and only adds draw callback.
  It asserts when MozContainer is already to draw as we don't expect it.

- moz_container_wayland_add_or_fire_initial_draw_callback() is called on unlocked container as it has it's own lock.
  It behaves as original moz_container_wayland_add_initial_draw_callback(), i.e. stores draw callback when MosContainer is not visible
  and fires draw callback when we're ready to draw.

---

## Comment 2 by pulsebot@bmo.tld
*2022-07-21T07:57:33Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/d2c2f810bf14
[Wayland] Call moz_container_wayland_add_initial_draw_callback() on locked container, always lock MozContainer for access r=rmader

---

## Comment 3 by mlaza@mozilla.com
*2022-07-21T15:56:48Z*

https://hg.mozilla.org/mozilla-central/rev/d2c2f810bf14

---

## Comment 4 by pulsebot@bmo.tld
*2022-07-22T08:43:20Z*

Backout by bszekely@mozilla.com:
https://hg.mozilla.org/mozilla-central/rev/856755f2ddc6
Backed out changeset d2c2f810bf14 for causing Bug 1780679 a=backout

---

## Comment 5 by ctuns@mozilla.com
*2022-07-22T09:05:28Z*

Backed out for causing causing Bug 1780679
* [Backout link](https://hg.mozilla.org/mozilla-central/rev/856755f2ddc6)

---

## Comment 6 by stransky@redhat.com
*2022-08-15T09:13:09Z*

try: https://treeherder.mozilla.org/#/jobs?repo=try&revision=5e0f54be05d610cdc8a335af40398b37370ec5f9

---

## Comment 7 by pulsebot@bmo.tld
*2022-08-15T19:38:21Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/e4b5b93592b0
[Wayland] Implement RAII class MozContainerSurfaceLock to get&lock wl_surface of moz_container r=rmader

---

## Comment 8 by nfay@mozilla.com
*2022-08-15T19:51:10Z*

Backed out for causing build bustages on MozContainerWayland.h

[Backout link](https://hg.mozilla.org/integration/autoland/rev/b4f81826dcf4217997049eef3de7af656e9d3e4a)

[Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&resultStatus=testfailed%2Cbusted%2Cexception&revision=e4b5b93592b0778df8303c2fbcefed2904f77215&searchStr=build&selectedTaskRun=QV9K2GqZTg2XSMcDDwfvaw.0)

[Failure log](https://treeherder.mozilla.org/logviewer?job_id=387396793&repo=autoland&lineNumber=8839)

---

## Comment 9 by stransky@redhat.com
*2022-08-16T08:46:51Z*

Updated, Thanks.

---

## Comment 10 by pulsebot@bmo.tld
*2022-08-16T09:02:55Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/26adc3b79354
[Wayland] Implement RAII class MozContainerSurfaceLock to get&lock wl_surface of moz_container r=rmader

---

## Comment 11 by ctuns@mozilla.com
*2022-08-16T16:02:46Z*

https://hg.mozilla.org/mozilla-central/rev/26adc3b79354

---

## Comment 12 by stransky@redhat.com
*2022-08-16T18:40:46Z*

Failed to land.

---

## Comment 13 by stransky@redhat.com
*2022-08-17T08:35:23Z*

Okay, looks fixed.

---

## Comment 14 by emilio@crisal.io
*2022-09-02T11:10:22Z*

*** Bug 1782534 has been marked as a duplicate of this bug. ***

---
