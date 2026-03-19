# MOZILLA-1652300 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::net::CacheEntry::InvokeAvailableCallback] vs. [@ mozilla::net::CacheEntry::OnHandleClosed]

- **Product**: Core
- **Component**: Networking: Cache
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-07-12T07:28:57Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1652300