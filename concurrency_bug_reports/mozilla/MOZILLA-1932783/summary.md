# MOZILLA-1932783 Bug Report

## Summary
ThreadSanitizer: data race [@ nsDNSRecord::GetCanonicalName] vs. [@ nsHostResolver::ResolveHost]

- **Product**: Core
- **Component**: Networking: DNS
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S3
- **Created**: 2024-11-21T23:07:01Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1932783