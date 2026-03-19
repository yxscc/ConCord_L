# MOZILLA-1677913 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/js/xpconnect/loader/ScriptPreloader.cpp:962:32 in mozilla::ScriptPreloader::OffThreadDecodeCallback(JS::OffThreadToken*, void*)

- **Product**: Core
- **Component**: XPConnect
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: S4
- **Created**: 2020-11-18T02:41:48Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1677913
- https://bugzilla.mozilla.org/show_bug.cgi?id=1615265
- https://bugzilla.mozilla.org/show_bug.cgi?id=1601632