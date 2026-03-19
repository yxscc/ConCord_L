# MOZILLA-1647378 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::scache::StartupCache::MaybeWriteOffMainThread] vs. [@ malloc]

- **Product**: Toolkit
- **Component**: Startup and Profile System
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, regression
- **Severity**: critical
- **Created**: 2020-06-22T17:39:05Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1647378