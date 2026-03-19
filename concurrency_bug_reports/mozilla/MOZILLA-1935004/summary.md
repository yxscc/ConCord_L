# MOZILLA-1935004 Bug Report

## Summary
ThreadSanitizer: data race [@ nsThreadPool::Run] vs. [@ mozilla::net::ResolveHTTPSRecord] on Ubuntu 18.04

- **Product**: Core
- **Component**: Networking: DNS
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S3
- **Created**: 2024-12-03T20:18:52Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1935004
- https://bugzilla.mozilla.org/show_bug.cgi?id=1950136