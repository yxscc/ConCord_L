# MOZILLA-1656697 Bug Report

## Summary
ThreadSanitizer: data race [@ CharAt] vs. [@ nsTSubstring<char>::StartBulkWriteImpl] with use-after-free

- **Product**: Core
- **Component**: Networking: HTTP
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, csectype-uaf, sec-high, testcase
- **Severity**: S3
- **Created**: 2020-08-01T16:46:11Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1656697