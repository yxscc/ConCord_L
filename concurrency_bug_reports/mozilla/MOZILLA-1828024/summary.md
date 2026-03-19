# MOZILLA-1828024 Bug Report

## Summary
ThreadSanitizer: data race [@ js::gc::GCRuntime::updateHelperThreadCount] vs. [@ js::gc::GCRuntime::updateMarkersVector]

- **Product**: Core
- **Component**: JavaScript: GC
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate, testcase-wanted
- **Severity**: S4
- **Created**: 2023-04-14T00:25:44Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1828024