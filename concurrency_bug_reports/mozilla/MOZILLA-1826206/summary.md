# MOZILLA-1826206 Bug Report

## Summary
ThreadSanitizer: data race [@ Close] vs. [@ nsBufferedInputStream::Fill]

- **Product**: Core
- **Component**: Networking
- **Status**: VERIFIED (FIXED)
- **Keywords**: csectype-race, regression, sec-moderate, testcase
- **Severity**: S3
- **Created**: 2023-04-03T19:38:51Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1826206
- https://bugzilla.mozilla.org/show_bug.cgi?id=1818357