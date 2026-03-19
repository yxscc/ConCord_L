# MOZILLA-1856072 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::dom::quota::RemoteQuotaObject::ClearActor] vs. [@ mozilla::dom::quota::RemoteQuotaObject::Close]

- **Product**: Core
- **Component**: DOM: File
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, regression, sec-high
- **Severity**: S2
- **Created**: 2023-09-29T21:24:39Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1856072