# MOZILLA-1615265 Bug Report

## Summary
Perma ThreadSanitizer: data race /builds/worker/workspace/build/src/js/xpconnect/loader/ScriptPreloader.cpp:930:17 in mozilla::ScriptPreloader::OffThreadDecodeCallback(JS::OffThreadToken*, void*) when Gecko 75 merges to Beta on 2020-03-09

- **Product**: Core
- **Component**: XPConnect
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: normal
- **Created**: 2020-02-13T13:17:40Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1615265
- https://bugzilla.mozilla.org/show_bug.cgi?id=1608462
- https://bugzilla.mozilla.org/show_bug.cgi?id=1677913