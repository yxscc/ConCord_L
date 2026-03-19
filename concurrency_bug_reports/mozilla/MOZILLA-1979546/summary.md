# MOZILLA-1979546 Bug Report

## Summary
Subprocess call can deadlock on Windows when WaitForMultipleObjects receives 64+ events (=16+ concurrent programs)

- **Product**: Toolkit
- **Component**: Async Tooling
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S3
- **Created**: 2025-07-27T00:55:39Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1979546
- https://mozilla-hub.atlassian.net/browse/WEBEXT-2387
- https://bugzilla.mozilla.org/show_bug.cgi?id=1979728
- https://bugzilla.mozilla.org/show_bug.cgi?id=1982170