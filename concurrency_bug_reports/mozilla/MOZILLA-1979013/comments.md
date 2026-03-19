# Comments for MOZILLA-1979013

## Comment 0 by florian@mozilla.com
*2025-07-24T08:08:06Z*

STR:
`MOZ_PROFILER_STARTUP_FILTERS="GeckoMain,Compositor,Renderer,DOM Worker,Timer" MOZ_PROFILER_STARTUP=1 MOZ_PROFILER_SHUTDOWN=$(pwd)/reftest.json ./mach test layout/reftests/selection --headless; samply load reftest.json`

on a recent (mozilla-central of yesterday) local build.

The last lines in my terminal before the tests stop progressing are:
```
 0:08.40 TEST_START: layout/reftests/selection/non-themed-widget.html == layout/reftests/selection/non-themed-widget-ref.html
 0:08.40 GECKO(637486) REFTEST TEST-LOAD | file:///home/florian/buildhg/mozilla/layout/reftests/selection/non-themed-widget.html | 27 / 56 (48%)
 0:08.43 GECKO(637486) REFTEST TEST-LOAD | file:///home/florian/buildhg/mozilla/layout/reftests/selection/non-themed-widget-ref.html | 27 / 56 (48%)
```
If I remove the Timer thread from the list of profiled threads, I can profile the entire folder of reftests successfully.

Here's a profile of the deadlock, captured using signal profiling: https://share.firefox.dev/4kT1ecE

---

## Comment 1 by florian@mozilla.com
*2025-07-24T08:08:20Z*

Created attachment 9502643
Stack

---

## Comment 2 by jstutte@mozilla.com
*2025-07-24T09:26:28Z*

OK, the profile shows a bad foot-gun, indeed. [TimerThread::AddTimer](https://searchfox.org/mozilla-central/rev/86878e73a24fe32ea09dbae5b55362efaf7485c8/xpcom/threads/TimerThread.cpp#1003-1007) calls `GetName` while we hold the lock, but that [can apparently run script synchronously](https://searchfox.org/mozilla-central/rev/86878e73a24fe32ea09dbae5b55362efaf7485c8/xpcom/threads/nsTimerImpl.cpp#824-844) while we hold our lock, which then may run whatever (like GC/CC) and may try to cancel ~~our very same~~ some timer, trying to lock the timer thread's mutex. I think we need to audit our uses of `GetName` while profiling.

Edit: It is worth noting that in the profile the `Cancel` seems to happen on a different timer than the one added by the test in `SetFailureTimeout`, and we block on the common timer thread mutex, not the single timer's one.

Technically I think this is a regression from bug 1728228, which is probably old enough to not matter for tracking reasons... 

I think [GetName(nsACString& aName, const mozilla::MutexAutoLock& aProofOfLock)](https://searchfox.org/mozilla-central/rev/86878e73a24fe32ea09dbae5b55362efaf7485c8/xpcom/threads/nsTimerImpl.h#132-133) should better not exist at all. We probably want to make a copy of the name (in case of profiling) early enough before locking the mutex and pass that along instead of the proof of lock? Or even on construction, to avoid any possible situations like this?

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2025-08-07T12:10:24Z*

The severity field is not set for this bug.
:nika, could you have a look please?

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#workflow.2Fno_severity_ni.py).

---

## Comment 4 by jstutte@mozilla.com
*2025-08-07T12:52:46Z*

:florian, looking at bug 1728228 you might actually be the right person to look into this?

---

## Comment 5 by release-mgmt-account-bot@mozilla.tld
*2025-08-07T13:42:42Z*

Set release status flags based on info from the regressing bug 1728228

---

## Comment 6 by nika@thelayzells.com
*2025-08-07T19:45:44Z*

It'd be lovely if we could simplify the internals of `nsITimer` a lot by simplifying the entire `Callback` variant to just being something like:

```c++
std::function<void(nsITimer*)> mCallback;
nsCString mName;
```

This is simple enough, as the other callback types can be converted into a `std::function<void(nsITimer*)>` fairly easily:

```c++
/* nsITimerCallback */
[callback = nsCOMPtr{aCallback}](nsITimer* aTimer) { callback->Notify(aTimer); }

/* nsIObserver */
[obs = nsCOMPtr{aObs}](nsITimer* aTimer) { obs->Observe(aTimer, NS_TIMER_CALLBACK_TOPIC, nullptr); }

/* function pointer */
[func, closure](nsITimer* aTimer) { func(aTimer, closure); }
```

The reason why I didn't do that instead added all of these variants in bug 1711090 is because of these two methods on `nsITimer`: https://searchfox.org/mozilla-central/rev/fcb776c1d580000af961677f6df3aeef67168a6f/xpcom/threads/nsITimer.idl#226-234

```
  [noscript] readonly attribute voidPtr closure;
  readonly attribute nsITimerCallback callback;
```

Both of these require introspecting the type of the callback to implement, so I couldn't fully abstract that information away. Fortunately, it appears that the first is never called (so can presumably be removed), and the second is only called once from C++ code: https://searchfox.org/mozilla-central/rev/fcb776c1d580000af961677f6df3aeef67168a6f/docshell/base/nsDocShell.cpp#5500 (it's probably possible to change this caller to not need it).

Assuming no JS callers exist which depend on `nsITimer.callback` (which is tricky to verify), we could remove both and be able to take that simplification of collapsing all callback types to `std::function` under the hood, which would also move checking things like `nsINamed.name` to before we take the TimerThread mutex.

---

## Comment 7 by nika@thelayzells.com
*2025-08-13T19:54:10Z*

Created attachment 9506984
Bug 1979013 - Part 1: Eagerly fetch name for timer callbacks, r=#xpcom-reviewers!


This avoids risks which can be caused by reading the name for things
such as the profiler. By fetching the name from the callback when the
nsITimer is initialized, we avoid potential race conditions, and also
avoid the potential for re-entrancy when reading the name from a timer.

As part of this change, timer names are now always stored as a
`nsCString` (as they may be dynamic due to JS or custom nsINamed
implementations). The `const char*` arguments passed to function and closure
based constructors are assumed to be string literals, and passed to
`AssignLiteral`.

---

## Comment 8 by nika@thelayzells.com
*2025-08-13T19:54:19Z*

Created attachment 9506985
Bug 1979013 - Part 2: Require nsITimer API callers to provide a nsACString, r=#xpcom-reviewers!


This avoids the small overhead and potential for bugs from the previous
approach of assuming all `const char*` arguments passed to `nsITimer`
initializers are string literals, by instead requiring the argument to be a
`const nsACString&`. This involves changing all callsites to pass a `""_ns`
string literal down instead of a bare string literal.

It appears that while there were currently no buggy callers which
would've provided a dynamic string, there was at least one piece of code
(nsRepeatService::Start) which did pass down a raw char* which may be
dynamically allocated (all callers pass down `nsLiteralCString` so we're
actually OK here right now, but this was a footgun).

---

## Comment 9 by pulsebot@bmo.tld
*2025-08-27T22:06:59Z*

Pushed by nlayzell@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/9f8e73c1633f
https://hg.mozilla.org/integration/autoland/rev/003548bacd21
Part 1: Eagerly fetch name for timer callbacks, r=xpcom-reviewers,mccr8
https://github.com/mozilla-firefox/firefox/commit/e01c0a6a32ac
https://hg.mozilla.org/integration/autoland/rev/fcf15081b516
Part 2: Require nsITimer API callers to provide a nsACString, r=xpcom-reviewers,media-playback-reviewers,webrtc-reviewers,profiler-reviewers,dom-storage-reviewers,toolkit-telemetry-reviewers,firefox-style-system-reviewers,mstange,emz,bwc,janv,emilio,padenot
https://github.com/mozilla-firefox/firefox/commit/8c929cc018e8
https://hg.mozilla.org/integration/autoland/rev/71e14ddf77da
apply code formatting via Lando

---

## Comment 10 by pulsebot@bmo.tld
*2025-08-27T23:01:13Z*

Pushed by imoraru@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/f5d684931799
https://hg.mozilla.org/integration/autoland/rev/bfda2dbe7e4e
Revert "Bug 1979013: apply code formatting via Lando" for causing windows build bustages on MFTEncoder.cpp.

---

## Comment 11 by imoraru@mozilla.com
*2025-08-27T23:03:07Z*

Revert for causing windows build bustages on MFTEncoder.cpp. and also xpcshell crashes(later found out)

- [Push with failures](https://treeherder.mozilla.org/jobs?repo=autoland&group_state=expanded&selectedTaskRun=bHLjm7PMTRiWiZdv9gnLCA.0&resultStatus=testfailed%2Cbusted%2Cexception%2Crunnable&revision=71e14ddf77dae6d6986cbce7f04cf439cce9a80a)

- [Failure log for build bustages](https://treeherder.mozilla.org/logviewer?job_id=524501385&repo=autoland&task=bHLjm7PMTRiWiZdv9gnLCA.0&lineNumber=71971)
- [Failure log for xpcshell crashes](https://treeherder.mozilla.org/logviewer?job_id=524503705&repo=autoland&task=QNwalH0eRMm2iyMLeIbddQ.0&lineNumber=1954)

- [Backout link](https://hg-edge.mozilla.org/integration/autoland/rev/bfda2dbe7e4eb7adc1575d70c7b45d9953c7af8e)

---

## Comment 12 by pulsebot@bmo.tld
*2025-08-29T16:19:51Z*

Pushed by nlayzell@mozilla.com:
https://github.com/mozilla-firefox/firefox/commit/f8cc60a090f1
https://hg.mozilla.org/integration/autoland/rev/69293e93e3d1
Part 1: Eagerly fetch name for timer callbacks, r=xpcom-reviewers,mccr8,necko-reviewers,valentin
https://github.com/mozilla-firefox/firefox/commit/7d39c30b5bcb
https://hg.mozilla.org/integration/autoland/rev/c7108a8e580e
Part 2: Require nsITimer API callers to provide a nsACString, r=xpcom-reviewers,media-playback-reviewers,webrtc-reviewers,profiler-reviewers,dom-storage-reviewers,toolkit-telemetry-reviewers,firefox-style-system-reviewers,mstange,emz,bwc,janv,emilio,padenot
https://github.com/mozilla-firefox/firefox/commit/369657129adb
https://hg.mozilla.org/integration/autoland/rev/b875f23c0afc
apply code formatting via Lando

---

## Comment 13 by nfay@mozilla.com
*2025-08-29T21:22:20Z*

https://hg.mozilla.org/mozilla-central/rev/69293e93e3d1
https://hg.mozilla.org/mozilla-central/rev/c7108a8e580e
https://hg.mozilla.org/mozilla-central/rev/b875f23c0afc

---
