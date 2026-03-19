# MOZILLA-1682938 Bug Report

## Summary
ThreadSanitizer: data race [@ ReverbInputBuffer::writeIndex] vs. [@  ReverbInputBuffer::write]

- **Product**: Core
- **Component**: Web Audio
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-high
- **Severity**: S3
- **Created**: 2020-12-16T19:50:22Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1682938
- https://bugs.chromium.org/p/chromium/issues/detail?id=732918