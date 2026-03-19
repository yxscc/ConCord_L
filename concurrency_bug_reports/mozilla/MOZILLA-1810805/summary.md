# MOZILLA-1810805 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::dom::FetchDriver::FetchDriverAbortActions] vs. [@ mozilla::dom::FetchDriver::OnDataAvailable]

- **Product**: Core
- **Component**: DOM: Networking
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, csectype-uaf, sec-moderate, testcase
- **Severity**: S3
- **Created**: 2023-01-17T17:32:19Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1810805