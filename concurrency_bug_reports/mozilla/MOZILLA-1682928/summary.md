# MOZILLA-1682928 Bug Report

## Summary
ThreadSanitizer: data race [@ EventSource::UpdateDontKeepAlive] vs. [@  EventSource::ReadyState]

- **Product**: Core
- **Component**: DOM: Workers
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-high
- **Severity**: S2
- **Created**: 2020-12-16T19:25:11Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1682928