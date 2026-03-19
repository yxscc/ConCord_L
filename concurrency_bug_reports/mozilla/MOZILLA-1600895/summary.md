# MOZILLA-1600895 Bug Report

## Summary
ThreadSanitizer: data race [@ updateEdge<js::BaseShape>] vs. [@ isForwarded]

- **Product**: Core
- **Component**: JavaScript: GC
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure, regression
- **Severity**: critical
- **Created**: 2019-12-03T10:25:55Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1600895
- https://bugzilla.mozilla.org/show_bug.cgi?id=1617287