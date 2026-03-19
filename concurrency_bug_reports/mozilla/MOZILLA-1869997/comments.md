# Comments for MOZILLA-1869997

## Comment 0 by yjuglaret@mozilla.com
*2023-12-14T09:56:41Z*

In https://treeherder.mozilla.org/logviewer?job_id=439976934&repo=try&lineNumber=58201 we are seeing a reentrancy in `EnsureDbgHelpInitialized` leading to a deadlock:

```
Thread 0 MainThread
 0  ntdll.dll!ZwWaitForAlertByThreadId + 0xc
 1  ntdll.dll!RtlSleepConditionVariableCS + 0x13c
 2  KERNELBASE.dll!SleepConditionVariableCS + 0x1f
 3  mozglue.dll!_Init_thread_wait(const unsigned long) [thread_safe_statics.cpp : 162 + 0x16]
 4  mozglue.dll!_Init_thread_header(int*) [thread_safe_statics.cpp : 210 + 0x6]
 5  mozglue.dll!EnsureDbgHelpInitialized() [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 186]
 6  mozglue.dll!DoMozStackWalkThread(void (*)(unsigned int, void*, void*, void*), void const*, unsigned int, void*, void*, _CONTEXT*) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 282 + 0x9]
 7  mozglue.dll!MozStackWalk(void (*)(unsigned int, void*, void*, void*), void const*, unsigned int, void*) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 438]
 8  mozglue.dll!MozWalkTheStack(_iobuf*, void const*, unsigned int) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 1056 + 0xf]
 9  mozglue.dll!MOZ_ReportAssertionFailure(char const*, char const*, int) [Assertions.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 120 + 0x12]
10  mozglue.dll!mozilla::baseprofiler::detail::BaseProfilerMutex::Lock() [BaseProfilerDetail.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 56 + 0x10]
11  mozglue.dll!mozilla::baseprofiler::detail::BaseProfilerMaybeMutex::Lock() [BaseProfilerDetail.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 156]
12  mozglue.dll!mozilla::baseprofiler::detail::BaseProfilerMaybeAutoLock::BaseProfilerMaybeAutoLock(mozilla::baseprofiler::detail::BaseProfilerMaybeMutex&) [BaseProfilerDetail.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 176]
13  mozglue.dll!mozilla::ProfileChunkedBuffer::IsInSession() const [ProfileChunkedBuffer.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 108 + 0xf]
14  mozglue.dll!mozilla::baseprofiler::AddMarker(mozilla::ProfilerStringView<char> const&, mozilla::MarkerCategory const&, mozilla::MarkerOptions&&, mozilla::baseprofiler::markers::TextMarker, mozilla::ProfilerStringView<char> const&) [BaseProfilerMarkers.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 100]
15  mozglue.dll!mozilla::glue::LoaderObserver::OnBeginDllLoad(void**, _UNICODE_STRING const*) [LoaderObserver.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 27 + 0xd]
16  firefox.exe!mozilla::freestanding::LoaderPrivateAPIImp::NotifyBeginDllLoad(void**, _UNICODE_STRING const*) [LoaderPrivateAPI.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 265]
17  firefox.exe!mozilla::freestanding::LoaderPrivateAPIImp::NotifyBeginDllLoad(mozilla::ModuleLoadInfo&, void**, _UNICODE_STRING const*) [LoaderPrivateAPI.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 271 + 0x2c]
18  firefox.exe!mozilla::freestanding::ModuleLoadFrame::ModuleLoadFrame(_UNICODE_STRING const*) [ModuleLoadFrame.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 23 + 0x1d]
19  firefox.exe!mozilla::freestanding::patched_LdrLoadDll(wchar_t*, unsigned long*, _UNICODE_STRING*, void**) [DllBlocklist.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 397 + 0x3b]
20  KERNELBASE.dll!LoadLibraryExW + 0x152
21  KERNELBASE.dll!LoadLibraryW + 0x10
22  mozglue.dll!EnsureDbgHelpInitialized::<lambda_0>::operator()() const [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 190 + 0xa]
23  mozglue.dll!EnsureDbgHelpInitialized() [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 186]
24  mozglue.dll!DoMozStackWalkThread(void (*)(unsigned int, void*, void*, void*), void const*, unsigned int, void*, void*, _CONTEXT*) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 282 + 0x1e]
25  mozglue.dll!MozStackWalk(void (*)(unsigned int, void*, void*, void*), void const*, unsigned int, void*) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 438]
26  mozglue.dll!MozWalkTheStack(_iobuf*, void const*, unsigned int) [StackWalk.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 1056 + 0xf]
27  xul.dll!MOZ_ReportAssertionFailure(char const*, char const*, int) [Assertions.h:836e6910ec4e47e830c989b4767e39cf198cb353 : 120 + 0x13]
28  xul.dll!ProfileBuffer::StreamCountersToJSON::<lambda_10>::operator()(mozilla::ProfileChunkedBuffer::Reader*) const [ProfileBufferEntry.cpp:836e6910ec4e47e830c989b4767e39cf198cb353 : 1940 + 0x13]
```

`EnsureDbgHelpInitialized` uses a function-local static variable initialization, which is thread-safe but not reentrancy-safe.  Any assertion failure there will reach `MOZ_ReportAssertionFailure` and cause reentrancy, leading to a deadlock. This includes any `MOZ_ASSERT` in profiler code like in the stack above, but also the `MOZ_ASSERT` found in  `EnsureDbgHelpInitialized` itself. `EnsureDbgHelpInitialized` should be rewritten to be protected against reentrancy so that `MOZ_ASSERT` failures reached from `EnsureDbgHelpInitialized` lead to a crash rather than a deadlock.

This only impacts debug builds.

---

## Comment 1 by release-mgmt-account-bot@mozilla.tld
*2023-12-14T10:42:45Z*

Set release status flags based on info from the regressing bug 1843354

---

## Comment 2 by yjuglaret@mozilla.com
*2023-12-14T12:55:19Z*

Created attachment 9368644
Bug 1869997 - Protect DbgHelp initialization helpers against reentrancy. r=glandium


EnsureDbgHelpInitialized() and EnsureSymInitialized() can currently
cause deadlocks through reentrancy, especially in DEBUG builds through
MOZ_ASSERT. This patch fixes this issue.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2023-12-19T14:44:48Z*

Set release status flags based on info from the regressing bug 1843354

---

## Comment 4 by pulsebot@bmo.tld
*2023-12-21T10:49:25Z*

Pushed by yjuglaret@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/96d2c0ba92fc
Protect DbgHelp initialization helpers against reentrancy. r=glandium

---

## Comment 5 by nfay@mozilla.com
*2023-12-21T17:04:31Z*

https://hg.mozilla.org/mozilla-central/rev/96d2c0ba92fc

---

## Comment 6 by release-mgmt-account-bot@mozilla.tld
*2023-12-22T12:04:51Z*

The patch landed in nightly and beta is affected.
:yannis, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
- If no, please set `status-firefox122` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---

## Comment 7 by yjuglaret@mozilla.com
*2023-12-22T12:22:21Z*

This only affects DEBUG builds.

---
