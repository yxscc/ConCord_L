# Comments for MOZILLA-1851803

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2023-09-06T11:49:32Z*

**Filed by:** smolnar [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=428117688&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/Iw9E_2DRSJGmhcsNpvKz4w/runs/0/artifacts/public/logs/live_backing.log

---
```
TEST-START | browser/base/content/test/webrtc/browser_global_mute_toggles.js
[task 2023-09-06T11:06:28.649Z] 11:06:28     INFO - GECKO(3905) | TEST DEVICES: Using media devices:
[task 2023-09-06T11:06:28.650Z] 11:06:28     INFO - GECKO(3905) | audio:
[task 2023-09-06T11:06:28.650Z] 11:06:28     INFO - GECKO(3905) | video:
[task 2023-09-06T11:06:30.154Z] 11:06:30     INFO - GECKO(3905) | JavaScript error: resource:///actors/WebRTCChild.sys.mjs, line 502: InvalidStateError: JSWindowActorChild.sendAsyncMessage: JSWindowActorChild cannot send at the moment
[task 2023-09-06T11:06:30.596Z] 11:06:30     INFO - GECKO(3905) | TEST DEVICES: Using media devices:
[task 2023-09-06T11:06:30.596Z] 11:06:30     INFO - GECKO(3905) | audio:
[task 2023-09-06T11:06:30.596Z] 11:06:30     INFO - GECKO(3905) | video:
[task 2023-09-06T11:06:32.748Z] 11:06:32     INFO - GECKO(3905) | TEST DEVICES: Using media devices:
[task 2023-09-06T11:06:32.748Z] 11:06:32     INFO - GECKO(3905) | audio:
[task 2023-09-06T11:06:32.748Z] 11:06:32     INFO - GECKO(3905) | video:
[task 2023-09-06T11:06:35.025Z] 11:06:35     INFO - GECKO(3905) | TEST DEVICES: Using media devices:
[task 2023-09-06T11:06:35.026Z] 11:06:35     INFO - GECKO(3905) | audio:
[task 2023-09-06T11:06:35.027Z] 11:06:35     INFO - GECKO(3905) | video:
[task 2023-09-06T11:06:36.902Z] 11:06:36     INFO - GECKO(3905) | ==================
[task 2023-09-06T11:06:36.903Z] 11:06:36     INFO - GECKO(3905) | WARNING: ThreadSanitizer: data race (pid=5680)
[task 2023-09-06T11:06:36.903Z] 11:06:36     INFO - GECKO(3905) |   Read of size 4 at 0x7b3800010b40 by thread T22 (mutexes: write M0):
[task 2023-09-06T11:06:36.906Z] 11:06:36     INFO - GECKO(3905) |     #0 ApplyTrackDisabling /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2534:7 (libxul.so+0x7281000) (BuildId: aae31bb572c22f6aa66ee2385764143c7a55f690)
<...>
#41 main /builds/worker/checkouts/gecko/browser/app/nsBrowserApp.cpp:375:18 (firefox-bin+0x134b01)
[task 2023-09-06T11:06:37.189Z] 11:06:37     INFO - GECKO(3905) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2534:7 in ApplyTrackDisabling
[task 2023-09-06T11:06:37.189Z] 11:06:37     INFO - GECKO(3905) | ==================
[task 2023-09-06T11:06:37.190Z] 11:06:37     INFO - GECKO(3905) | console.error:
[task 2023-09-06T11:06:37.191Z] 11:06:37     INFO - GECKO(3905) |   remote browser crashed while on
[task 2023-09-06T11:06:37.191Z] 11:06:37     INFO - GECKO(3905) |   https://example.com/browser/browser/base/content/test/webrtc/get_user_media.html
[task 2023-09-06T11:06:37.192Z] 11:06:37     INFO - TEST-INFO | started process screentopng
[task 2023-09-06T11:06:37.217Z] 11:06:37     INFO - TEST-INFO | screentopng: exit 0
[task 2023-09-06T11:06:37.217Z] 11:06:37     INFO - <snipped 10 output lines - if you need more context, please use SimpleTest.requestCompleteLog() in your test>
[task 2023-09-06T11:06:37.217Z] 11:06:37     INFO - Buffered messages logged at 11:06:29
[task 2023-09-06T11:06:37.217Z] 11:06:37     INFO - TEST-PASS | browser/base/content/test/webrtc/browser_global_mute_toggles.js | Camera selector label should not be hidden. - 
```

---

## Comment 1 by continuation@gmail.com
*2023-09-06T13:42:52Z*

Created attachment 9351789
full TSan report

---

## Comment 2 by continuation@gmail.com
*2023-09-06T13:46:25Z*

Here's a few frames from the TSan report:
```
Read of size 4 at 0x7b3800010b40 by thread T22 (mutexes: write M0):
#0 ApplyTrackDisabling /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2534:7
#1 mozilla::SourceMediaTrack::ApplyTrackDisabling(mozilla::MediaSegment*, mozilla::MediaSegment*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.h:664:17
#2 mozilla::SourceMediaTrack::AppendData(mozilla::MediaSegment*, mozilla::MediaSegment*) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2869:3
#3 mozilla::MediaEngineFakeVideoSource::GenerateFrame() /builds/worker/checkouts/gecko/dom/media/webrtc/MediaEngineFake.cpp:410:11

Previous write of size 4 at 0x7b3800010b40 by thread T25 (mutexes: write M1):
#0 SetDisabledTrackModeImpl /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2511:17
#1 mozilla::SourceMediaTrack::SetDisabledTrackModeImpl(mozilla::DisabledTrackMode) /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:3029:15
#2 mozilla::MediaTrack::SetDisabledTrackMode(mozilla::DisabledTrackMode)::Message::Run() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:2522:15
#3 mozilla::MediaTrackGraphImpl::RunMessagesInQueue() /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:1292:20
```

---

## Comment 3 by continuation@gmail.com
*2023-09-06T13:48:48Z*

It looks like this is a race on MediaTrack::mDisabledMode. This doesn't seem super dangerous so I'll mark it sec-moderate.

---

## Comment 4 by apehrson@mozilla.com
*2023-09-06T14:12:52Z*

Ah, thanks, well that is a trivial fix.

---

## Comment 5 by apehrson@mozilla.com
*2023-09-06T14:22:29Z*

This is [an old regression](https://hg.mozilla.org/mozilla-central/rev/41f21e3f7cbde78769c7cbc9cd17f1cba8e150ff). I can't find a motivation for it in the bug, unfortunately. But a quick audit at least doesn't render any path that would deadlock -- there are some callbacks that would be called under the SourceMediaTrack mutex.

---

## Comment 6 by apehrson@mozilla.com
*2023-09-06T14:24:10Z*

Created attachment 9351796
Bug 1851803 - Introduce SourceMediaTrack::mDirectDisabledMode. r?karlt!

---

## Comment 7 by release-mgmt-account-bot@mozilla.tld
*2023-09-06T14:42:40Z*

Set release status flags based on info from the regressing bug 1266644

---

## Comment 8 by karlt@mozbugz.karlt.net
*2023-09-07T04:20:39Z*

See the duplicate bug 1701452 comment 3 for analysis.

---

## Comment 9 by pulsebot@bmo.tld
*2023-09-13T10:15:30Z*

Pushed by pehrsons@gmail.com:
https://hg.mozilla.org/integration/autoland/rev/589b8056178b
Introduce SourceMediaTrack::mDirectDisabledMode. r=karlt

---

## Comment 10 by karlt@mozbugz.karlt.net
*2023-09-13T20:30:16Z*

*** Bug 1701452 has been marked as a duplicate of this bug. ***

---

## Comment 11 by aryx.bugmail@gmx-topmail.de
*2023-09-13T21:18:23Z*

https://hg.mozilla.org/mozilla-central/rev/589b8056178b

---

## Comment 12 by release-mgmt-account-bot@mozilla.tld
*2023-09-14T12:01:24Z*

The patch landed in nightly and beta is affected.
:pehrsons, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox118` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 13 by apehrson@mozilla.com
*2023-09-14T14:43:22Z*

This is pretty harmless.

---

## Comment 14 by dveditz@mozilla.com
*2024-04-29T06:35:29Z*

Bulk-unhiding security bugs fixed in Firefox 119-121 (Fall 2023). Use "moo-doctrine-subsidy" to filter

---

## Comment 15 by orangefactor@bots.tld
*2025-04-21T06:56:14Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-esr115: 1

## Table
| |**swr**|
|---|:-:|
|**linux1804-64-tsan-qr--/opt**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1851803&startday=2025-04-14&endday=2025-04-20&tree=all

---

## Comment 16 by orangefactor@bots.tld
*2025-06-09T07:14:36Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-esr115: 1

## Table
| |**swr**|
|---|:-:|
|**linux1804-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1851803&startday=2025-06-02&endday=2025-06-08&tree=all

---

## Comment 17 by orangefactor@bots.tld
*2025-09-29T06:24:20Z*

1 failures were associated with this bug in the last 7 days.

## Repository breakdown:
* mozilla-esr115: 1

## Table
| |**swr**|
|---|:-:|
|**linux1804-x86_64/tsan**|1|

## For more details, see:
https://treeherder.mozilla.org/intermittent-failures/bugdetails?bug=1851803&startday=2025-09-22&endday=2025-09-28&tree=all

---
