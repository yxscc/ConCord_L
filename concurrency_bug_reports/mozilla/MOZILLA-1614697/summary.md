# MOZILLA-1614697 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::net::nsHttpChannel::OnCacheEntryCheck] vs. [@ ~AutoCacheWaitFlags]

- **Product**: Core
- **Component**: Networking: Cache
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-02-11T16:28:31Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1614697
- https://bugzilla.mozilla.org/show_bug.cgi?id=1654841