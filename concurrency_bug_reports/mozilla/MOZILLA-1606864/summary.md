# MOZILLA-1606864 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::net::nsSocketTransport::Close] vs. [@ mozilla::net::nsSocketTransport::OnSocketDetached]

- **Product**: Core
- **Component**: Networking
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: critical
- **Created**: 2020-01-03T17:35:42Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1606864
- https://bugzilla.mozilla.org/show_bug.cgi?id=1712671