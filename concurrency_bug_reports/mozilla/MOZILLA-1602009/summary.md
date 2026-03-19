# MOZILLA-1602009 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::net::TLSServerConnectionInfo::HandshakeCallback] vs. [@ mozilla::net::TLSServerConnectionInfo::SetSecurityObserver] on mSecurityObserver

- **Product**: Core
- **Component**: Networking: HTTP
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2019-12-06T16:25:00Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1602009