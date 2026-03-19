# MOZILLA-1951554 Bug Report

## Summary
ThreadSanitizer: data race [@ GetConnInfo] vs. [@ mozilla::net::nsHttpTransaction::DisableHttp3]

- **Product**: Core
- **Component**: Networking: HTTP
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, regression, sec-high
- **Severity**: S3
- **Created**: 2025-03-03T23:50:26Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1951554