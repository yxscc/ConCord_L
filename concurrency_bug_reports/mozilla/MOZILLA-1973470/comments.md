# Comments for MOZILLA-1973470

## Comment 0 by stransky@redhat.com
*2025-06-23T10:31:54Z*

When we removed Shutdown() at Bug 1971968 we don't have tight control over layer shutdown which may lead to deadlock if WaylandSurface is used by widget compositor repeatedly.

---

## Comment 1 by stransky@redhat.com
*2025-06-23T10:34:37Z*

Created attachment 9496264
Bug 1973470 [HDR/Linux] Use explict shutdown of NativeLayerRootWayland() and ensure it's called from main thread r?emilio

---

## Comment 2 by pulsebot@bmo.tld
*2025-06-23T20:59:51Z*

Pushed by stransky@redhat.com:
https://github.com/mozilla-firefox/firefox/commit/71bd0afaac5d
https://hg.mozilla.org/integration/autoland/rev/2c66db3d1edc
[HDR/Linux] Use explict shutdown of NativeLayerRootWayland() and ensure it's called from main thread r=emilio

---

## Comment 3 by abutkovits@mozilla.com
*2025-06-24T09:52:26Z*

https://hg.mozilla.org/mozilla-central/rev/2c66db3d1edc

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2025-06-24T12:45:34Z*

Set release status flags based on info from the regressing bug 1971968

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2025-06-25T12:02:34Z*

The patch landed in nightly and beta is affected.
:stransky, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox141` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---
