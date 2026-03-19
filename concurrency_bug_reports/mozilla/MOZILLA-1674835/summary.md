# MOZILLA-1674835 Bug Report

## Summary
ThreadSanitizer: data race [@ nsHttpTransaction::ReadSegments] vs. [@ nsHttpChannel::OnStartRequest]

- **Product**: Core
- **Component**: Networking: HTTP
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S3
- **Created**: 2020-11-02T17:53:07Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1674835
- https://bugzilla.mozilla.org/show_bug.cgi?id=1643792