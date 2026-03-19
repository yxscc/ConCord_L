# Comments for MOZILLA-1531798

## Comment 0 by florian@mozilla.com
*2019-03-01T16:16:59Z*

When attempting to use startup profiling in a browser chrome mochitest to put in place a regression test catching new startup main thread I/O, I encountered a deadlock on Windows when attempting to collect the profile.

The log of the failure is at https://taskcluster-artifacts.net/H_YRgR-GQaiCuN2doyu8kw/0/public/logs/live_backing.log

```
###!!! Deadlock may happen NOW!
: 'Error', file z:/build/build/src/xpcom/threads/BlockingResourceBase.cpp, line 280
#01: profiler_get_backtrace() [tools/profiler/core/platform.cpp:3694]
#02: mozilla::ProfilerIOInterposeObserver::Observe(mozilla::IOInterposeObserver::Observation &) [tools/profiler/gecko/ProfilerIOInterposeObserver.cpp:19]
#03: mozilla::IOInterposer::Report(mozilla::IOInterposeObserver::Observation &) [xpcom/build/IOInterposer.cpp:465]
#04: mozilla::IOInterposeObserver::Observation::Report() [xpcom/build/IOInterposer.cpp:381]
#05: static long `anonymous namespace'::InterposedNtCreateFile(void * *, unsigned long, struct _OBJECT_ATTRIBUTES *, struct _IO_STATUS_BLOCK *, union _LARGE_INTEGER *, unsigned long, unsigned long, unsigned long, unsigned long, void *, unsigned long) [xpcom/build/PoisonIOInterposerWin.cpp:213]
#06: ntdll.dll + 0x25a93
#07: ntdll.dll + 0x26c5e
#08: ntdll.dll + 0x2d2ce
#09: ntdll.dll + 0x4fa81
#10: ntdll.dll + 0x4f41b
#11: KERNELBASE.dll + 0x1bf7b
#12: KERNELBASE.dll + 0x1b561
#13: SharedLibraryInfo::GetInfoForSelf() [tools/profiler/core/shared-libraries-win32.cc:195]
#14: AppendSharedLibraries(mozilla::JSONWriter &) [tools/profiler/core/platform.cpp:1690]
#15: static void locked_profiler_stream_json_for_this_process(const class mozilla::BaseAutoLock<PSMutex &> & const, class SpliceableJSONWriter & const, double, bool) [tools/profiler/core/platform.cpp:1990]
#16: profiler_stream_json_for_this_process(SpliceableJSONWriter &,double,bool) [tools/profiler/core/platform.cpp:2095]
#17: static bool WriteProfileToJSONWriter(class SpliceableChunkedJSONWriter & const, double, bool) [tools/profiler/core/platform.cpp:2913]
#18: profiler_get_profile(double,bool) [tools/profiler/core/platform.cpp:2938]
#19: nsProfiler::GetProfileData(double,JSContext *,JS::MutableHandle<JS::Value>) [tools/profiler/gecko/nsProfiler.cpp:213]
```

This happens because SharedLibraryInfo::GetInfoForSelf() triggers main thread I/O while we attempt to collect the profile.

It's similar to bug 1526357, but in bug 1526357 the problem was writing the shutdown profile file to disk.

---

## Comment 1 by florian@mozilla.com
*2019-03-01T16:19:50Z*

Created attachment 9047729
Bug 1531798 - Avoid deadlock when dumping a profile while the IOInterposer is active, r=gerald,mstange.

---

## Comment 2 by florian@mozilla.com
*2019-03-05T11:53:20Z*

Created attachment 9048450
Bug 1531798 - Avoid deadlock when dumping a profile while the IOInterposer is active, r=gerald,mstange.

---

## Comment 3 by pulsebot@bmo.tld
*2019-03-05T12:02:56Z*

Pushed by fqueze@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/ae40216d31b3
Avoid deadlock when dumping a profile while the IOInterposer is active, r=gerald,mstange.

---

## Comment 4 by shindli@mozilla.com
*2019-03-05T21:44:21Z*

https://hg.mozilla.org/mozilla-central/rev/ae40216d31b3

---
