# MOZILLA-1744900 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/netwerk/dns/nsHostRecord.cpp:109:8 in nsHostRecord::SetExpiration(mozilla::TimeStamp const&, unsigned int, unsigned int)

- **Product**: Core
- **Component**: Networking: DNS
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, regression, sec-moderate
- **Severity**: S4
- **Created**: 2021-12-08T05:07:20Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1744900