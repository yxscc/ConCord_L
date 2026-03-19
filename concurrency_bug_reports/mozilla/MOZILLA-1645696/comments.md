# Comments for MOZILLA-1645696

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2020-06-14T16:22:56Z*

**Filed by:** rmaries [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer.html#?job_id=306295631&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/XGXFzS9HR2KxhcKoH3RhfQ/runs/0/artifacts/public/logs/live_backing.log

---

[task 2020-06-14T15:26:15.183Z] 15:26:15     INFO - TEST-START | dom/credentialmanagement/tests/mochitest/test_credman_iframes.html
[task 2020-06-14T15:26:18.364Z] 15:26:18     INFO - GECKO(1612) |     #39 do_main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:217:22 (firefox+0xca433)
[task 2020-06-14T15:26:18.364Z] 15:26:18     INFO - GECKO(1612) |     #40 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:331:16 (firefox+0xca433)
[task 2020-06-14T15:26:18.365Z] 15:26:18     INFO - GECKO(1612) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/protocol/http/nsHttpHandler.cpp:1975:27 in mozilla::net::nsHttpHandler::PrefsChanged(char const*)
[task 2020-06-14T15:26:18.365Z] 15:26:18     INFO - GECKO(1612) | ==================
[task 2020-06-14T15:26:18.366Z] 15:26:18     INFO - GECKO(1612) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=11.3857) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-06-14T15:26:18.367Z] 15:26:18     INFO - GECKO(1612) | Exiting due to channel error.
[task 2020-06-14T15:26:18.367Z] 15:26:18     INFO - GECKO(1612) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=14.1084) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-06-14T15:26:18.367Z] 15:26:18     INFO - GECKO(1612) | Exiting due to channel error.
[task 2020-06-14T15:26:18.368Z] 15:26:18     INFO - GECKO(1612) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=25.7987) [GFX1-]: Receive IPC close with reason=AbnormalShutdown
[task 2020-06-14T15:26:18.368Z] 15:26:18     INFO - GECKO(1612) | Exiting due to channel error.
[task 2020-06-14T15:26:18.369Z] 15:26:18     INFO - GECKO(1612) | Exiting due to channel error.
[task 2020-06-14T15:26:19.378Z] 15:26:19     INFO - GECKO(1612) | Crash Annotation GraphicsCriticalError: |[C0][GFX1-]: Receive IPC close with reason=AbnormalShutdown (t=24.8695)
[task 2020-06-14T15:26:19.413Z] 15:26:19     INFO - TEST-INFO | Main app process: killed by SIGIOT

---

## Comment 1 by orangefactor@bots.tld
*2020-06-15T06:41:38Z*

1 failures in 5211 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1645696&startday=2020-06-08&endday=2020-06-14&tree=all

---

## Comment 2 by release-mgmt-account-bot@mozilla.tld
*2020-07-07T17:01:25Z*

https://wiki.mozilla.org/Bug_Triage#Intermittent_Test_Failure_Cleanup
For more information, please visit [auto_nag documentation](https://wiki.mozilla.org/Release_Management/autonag#close_intermittents.py).

---

## Comment 3 by nerli@mozilla.com
*2020-07-30T00:32:22Z*

recent failure: https://treeherder.mozilla.org/logviewer.html#/jobs?job_id=311449432&repo=autoland&lineNumber=2947

---

## Comment 4 by orangefactor@bots.tld
*2020-08-03T06:24:31Z*

1 failures in 4289 pushes (0.0 failures/push) were associated with this bug in the last 7 days.

Repository breakdown:
* autoland: 1

Platform breakdown:
* linux1804-64-tsan: 1

For more details, see:
https://treeherder.mozilla.org/intermittent-failures.html#/bugdetails?bug=1645696&startday=2020-07-27&endday=2020-08-02&tree=all

---

## Comment 5 by choller@mozilla.com
*2020-09-16T16:49:43Z*

This is an automated crash issue comment:

Summary: ThreadSanitizer: data race [@ ResponseTimeoutEnabled] vs. [@ mozilla::net::nsHttpHandler::PrefsChanged]
Build version: autoland revision c5704e3fc7fa5e48eb3f9edd4319f4ba2c0d6999

For detailed crash information, see attachment.

---

## Comment 6 by choller@mozilla.com
*2020-09-16T16:49:45Z*

Created attachment 9176101
Detailed Crash Information

---

## Comment 7 by kwright@mozilla.com
*2020-09-18T16:34:17Z*

This is specifically caused by the bool [mResponseTimeoutEnabled](https://searchfox.org/mozilla-central/rev/5efefd3ef214ed6d3234ba245c1da3004ead94e0/netwerk/protocol/http/nsHttpHandler.h#579), which we are [reading on the socket thread](https://searchfox.org/mozilla-central/rev/d410917833190ee08a62b38f8f9de65cea1e661b/netwerk/protocol/http/nsHttpConnection.cpp#842) during nsHTTPConnection::Activate. We're always going to call `PrefsChanged` on the main thread, so to avoid racing with the socket thread we probably ought to make `mResponseTimeoutEnabled` atomic or something. I haven't checked to see if anything else being read off that prefs list would have the same issue.

---

## Comment 8 by a.beingessner@gmail.com
*2020-12-21T21:48:47Z*

Gonna suppress this as I think Bug 1683730 makes it worse. That said, I think we should also send the naive fix to the netwerk team's desk and see what they think.

---

## Comment 9 by a.beingessner@gmail.com
*2020-12-22T20:52:32Z*

Created attachment 9194465
Bug 1645696 - suppress issue that gets worse with full shutdown. r?decoder



Depends on D100268

---

## Comment 10 by pulsebot@bmo.tld
*2021-01-08T20:13:02Z*

Pushed by abeingessner@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/9fa81031443b
suppress issue that gets worse with full shutdown. r=decoder

---

## Comment 11 by btara@mozilla.com
*2021-01-09T09:27:43Z*

https://hg.mozilla.org/mozilla-central/rev/9fa81031443b

---

## Comment 12 by kwright@mozilla.com
*2021-01-11T16:32:23Z*

Created attachment 9196402
Bug 1645696 - Make nsHttpHandler prefs that are accessed offthread atomic

It appears two values are accessed offthread in `nsHttpConnection`. While it is unlikely that `UpdateMirror` and `nsHttpConnection::Activate` would ever overlap, the possibility is nonzero and could potentially lead to a race.

---

## Comment 13 by kwright@mozilla.com
*2021-01-11T16:35:54Z*

Created attachment 9196403
Bug 1645696 - Remove suppressions for issue.

---

## Comment 14 by kwright@mozilla.com
*2021-01-19T18:21:52Z*

I'm going to go ahead and land this, and continue to leave the bug open until I remove the suppression.

---

## Comment 15 by pulsebot@bmo.tld
*2021-01-19T18:23:11Z*

Pushed by kwright@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/b9e5e92b6ea9
Make nsHttpHandler prefs that are accessed offthread atomic r=necko-reviewers,dragana

---

## Comment 16 by nbeleuzu@mozilla.com
*2021-01-19T21:47:59Z*

https://hg.mozilla.org/mozilla-central/rev/b9e5e92b6ea9

---

## Comment 17 by pulsebot@bmo.tld
*2021-01-21T16:48:31Z*

Pushed by kwright@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/2790e5a95539
Remove suppressions for issue. r=decoder

---

## Comment 18 by btara@mozilla.com
*2021-01-21T21:37:43Z*

https://hg.mozilla.org/mozilla-central/rev/2790e5a95539

---
