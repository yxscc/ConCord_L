# MOZILLA-1682544 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/cache2/CacheEntry.cpp:1310:12 in mozilla::net::CacheEntry::OpenOutputStreamInternal(long, nsIOutputStream**)

- **Product**: Core
- **Component**: Networking: Cache
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: --
- **Created**: 2020-12-15T13:38:08Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1682544
- https://bugzilla.mozilla.org/show_bug.cgi?id=1682948