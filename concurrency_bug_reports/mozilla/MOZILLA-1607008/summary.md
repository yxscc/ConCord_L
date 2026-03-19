# MOZILLA-1607008 Bug Report

## Summary
ThreadSanitizer: lock-order-inversion (potential deadlock) [@ mozilla::detail::MutexImpl::lock] through [@ ensureRegisteredWithProfiler]

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: critical
- **Created**: 2020-01-04T13:22:25Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607008