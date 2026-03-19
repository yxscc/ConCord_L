# MOZILLA-1637977 Bug Report

## Summary
ThreadSanitizer: data race [@ emplace<>] vs. [@ isNothing] with memory corruption

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: assertion, crash, csectype-race, csectype-uaf, regression, sec-high, testcase
- **Severity**: critical
- **Created**: 2020-05-14T14:18:52Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1637977