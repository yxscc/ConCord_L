# MOZILLA-1608462 Bug Report

## Summary
ThreadSanitizer: lock-order-inversion (potential deadlock) [@ mozilla::detail::MutexImpl::lock] through [@ mozilla::ScriptPreloader::OffThreadDecodeCallback]

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-01-10T15:36:08Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1608462
- https://bugzilla.mozilla.org/show_bug.cgi?id=1615265
- https://bugzilla.mozilla.org/show_bug.cgi?id=1710990