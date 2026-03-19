# MOZILLA-1607309 Bug Report

## Summary
..application crashed [@ mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::InTransitiveClosure(mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry const*, mozilla::DeadlockDetector<mozilla::BlockingResourceBase>::OrderingEntry]

- **Product**: Core
- **Component**: Audio/Video: MediaStreamGraph
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, csectype-uaf, sec-high
- **Severity**: normal
- **Created**: 2020-01-06T20:04:32Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607309
- https://bugzilla.mozilla.org/show_bug.cgi?id=1424865