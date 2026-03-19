# MOZILLA-1607134 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::net::ProxyAutoConfig::SetThreadLocalIndex] vs. [@ GetRunning] on mozilla::net::sRunningIndex

- **Product**: Core
- **Component**: Networking
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2020-01-06T08:14:39Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607134