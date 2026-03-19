# Comments for MOZILLA-1983168

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-08-14T22:12:22Z*

**Filed by:** chorotan [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=522432338&repo=mozilla-central
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/KOxDRAdRRh6Qc1Q99L_Paw/runs/0/artifacts/public/logs/live_backing.log

---
```
task 2025-08-14T22:05:58.690+00:00] 22:05:58     INFO -  TEST-PASS | xpcshell.toml:toolkit/components/search/tests/xpcshell/test_notifications.js | took 6043ms
[task 2025-08-14T22:05:58.698+00:00] 22:05:58     INFO -  TEST-START | xpcshell.toml:toolkit/components/search/tests/xpcshell/test_remove_profile_engine.js
[task 2025-08-14T22:06:02.205+00:00] 22:06:02  WARNING -  TEST-UNEXPECTED-FAIL | xpcshell.toml:toolkit/components/search/tests/xpcshell/test_remove_profile_engine.js | xpcshell return code: -6
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  TEST-INFO took 3508ms
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  >>>>>>>
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test MAIN run_test pending (1)
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test run_next_test 0 pending (2)
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test MAIN run_test finished (2)
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  running event loop
[task 2025-08-14T22:06:02.206+00:00] 22:06:02     INFO -  xpcshell.toml:toolkit/components/search/tests/xpcshell/test_remove_profile_engine.js | Starting setup
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test pending (2)
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test run_next_test 0 finished (2)
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test run_next_test 1 pending (2)
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test finished (2)
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  xpcshell.toml:toolkit/components/search/tests/xpcshell/test_remove_profile_engine.js | Starting run_test
[task 2025-08-14T22:06:02.207+00:00] 22:06:02     INFO -  (xpcshell/head.js) | test run_test pending (2)
```

---

## Comment 1 by orangefactor@bots.tld
*2025-08-18T06:12:26Z*

2 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-central: 1
* autoland: 1

## Table
| |**no_variant**|
|---|:-:|
|**linux1804-x86_64/tsan**|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1983168&startday=2025-08-11&endday=2025-08-17&tree=all

---

## Comment 2 by standard8@mozilla.com
*2025-08-19T18:37:51Z*

From the logs:

```
INFO -  PID 22138 | WARNING: ThreadSanitizer: data race (pid=22138)
INFO -  PID 22138 |   Read of size 8 at 0x7fbf1ef11e78 by thread T29:
INFO -  PID 22138 |     #0 get /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:45:27 (libxul.so+0x71ab046) (BuildId: 591b174c4d438341d65e124268b7ad4faffba5a4)
INFO -  PID 22138 |     #1 operator mozilla::gfx::gfxVars * /builds/worker/workspace/obj-build/dist/include/mozilla/StaticPtr.h:47:32 (libxul.so+0x71ab046)
INFO -  PID 22138 |     #2 GetAllowWebGPUExternalTextureOrDefault /builds/worker/workspace/obj-build/dist/include/mozilla/gfx/gfxVars.h:259:3 (libxul.so+0x71ab046)
INFO -  PID 22138 |     #3 mozilla::webgpu::Instance::ExternalTextureEnabled(JSContext*, JSObject*) /builds/worker/checkouts/gecko/dom/webgpu/Instance.cpp:61:10 (libxul.so+0x71ab046)
INFO -  PID 22138 |     #4 mozilla::dom::PrefableDisablers::isEnabled(JSContext*, JS::Handle<JSObject*>) const /builds/worker/workspace/obj-build/dist/include/mozilla/dom/DOMJSClass.h:141:25 (libxul.so+0x6cb01f3) (BuildId: 591b174c4d438341d65e124268b7ad4faffba5a4)
INFO -  PID 22138 |     #5 isEnabled /builds/worker/workspace/obj-build/dist/include/mozilla/dom/DOMJSClass.h:173:23 (libxul.so+0x6c91196) (BuildId: 591b174c4d438341d65e124268b7ad4faffba5a4)
```
`mozilla::webgpu::Instance::ExternalTextureEnabled` appears to have been added in bug 1982866, so I think this is a regression from that bug.

---

## Comment 3 by standard8@mozilla.com
*2025-08-19T18:38:40Z*

*** Bug 1983173 has been marked as a duplicate of this bug. ***

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2025-08-19T18:42:20Z*

Set release status flags based on info from the regressing bug 1982866

:jnicol, since you are the author of the regressor, bug 1982866, could you take a look? Also, could you set the severity field?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#needinfo_regression_author.py).

---

## Comment 5 by jnicol@mozilla.com
*2025-08-20T08:41:48Z*

Created attachment 9508086
Bug 1983168 - Avoid using gfxVars to determine whether Device.importExternalTexture() webidl is enabled. r?#webgpu-reviewers


To determine whether this function is enabled we use the annotation
`[Func="mozilla::webgpu::Instance::ExternalTextureEnabled"]`. This
function currently checks the value of a gfxVar, which itself is
determined via a combination of a pref and blocklist status.

Unfortuntely using a gfxVar is problematic in certain tests which may
not have initialized gfxPlatform by the time we generate these bindings.

To avoid this, make this function only check the value of the pref
rather than the gfxVar. As a consequence, in cases where the pref is
enabled but the feature is blocklisted, the function will unfortunately
still be enabled. However, the C++ implementation does still check the
gfxVar value and will throw an error if the feature is blocklisted.

---

## Comment 6 by pulsebot@bmo.tld
*2025-08-21T05:55:44Z*

Pushed by jnicol@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/f7a24d24070d
https://hg.mozilla.org/integration/autoland/rev/18bfdea19739
Avoid using gfxVars to determine whether Device.importExternalTexture() webidl is enabled. r=webgpu-reviewers,webidl,teoxoy,smaug

---

## Comment 7 by nbeleuzu@mozilla.com
*2025-08-22T04:03:15Z*

https://hg.mozilla.org/mozilla-central/rev/18bfdea19739

---

## Comment 8 by release-mgmt-account-bot@mozilla.tld
*2025-08-22T12:02:22Z*

The patch landed in nightly and beta is affected.
:jnicol, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox143` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 9 by jnicol@mozilla.com
*2025-08-22T12:52:42Z*

Created attachment 9508775
Bug 1983168 - Avoid using gfxVars to determine whether Device.importExternalTexture() webidl is enabled. r?#webgpu-reviewers


To determine whether this function is enabled we use the annotation
`[Func="mozilla::webgpu::Instance::ExternalTextureEnabled"]`. This
function currently checks the value of a gfxVar, which itself is
determined via a combination of a pref and blocklist status.

Unfortuntely using a gfxVar is problematic in certain tests which may
not have initialized gfxPlatform by the time we generate these bindings.

To avoid this, make this function only check the value of the pref
rather than the gfxVar. As a consequence, in cases where the pref is
enabled but the feature is blocklisted, the function will unfortunately
still be enabled. However, the C++ implementation does still check the
gfxVar value and will throw an error if the feature is blocklisted.

Original Revision: https://phabricator.services.mozilla.com/D261704

---

## Comment 10 by phab-bot@bmo.tld
*2025-08-22T12:55:20Z*

### firefox-beta Uplift Approval Request
- **User impact if declined**: Intermittent test failure on CI. No user impact AFAIK
- **Code covered by automated testing**: yes
- **Fix verified in Nightly**: no
- **Needs manual QE test**: no
- **Steps to reproduce for manual QE testing**: N/A
- **Risk associated with taking this patch**: Low
- **Explanation of risk level**: Users who explicitly change a pref will now have the importExternalTexture function available, but calling it will just throw an error. previously it was hidden
- **String changes made/needed**: N/A
- **Is Android affected?**: no

---

## Comment 11 by pulsebot@bmo.tld
*2025-08-22T20:11:21Z*

https://github.com/mozilla-firefox/firefox/commit/e7c642356f33
https://hg.mozilla.org/releases/mozilla-beta/rev/54a2c34302ef

---

## Comment 12 by orangefactor@bots.tld
*2025-08-25T06:28:07Z*

14 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* autoland: 7
* mozilla-central: 4
* mozilla-beta: 3

## Table
| |**no_variant**|**nofis**|
|---|:-:|:-:|
|**linux1804-x86_64/tsan**|12|2|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1983168&startday=2025-08-18&endday=2025-08-24&tree=all

---
