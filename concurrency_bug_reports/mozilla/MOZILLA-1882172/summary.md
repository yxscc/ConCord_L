# MOZILLA-1882172 Bug Report

## Summary
ThreadSanitizer: data race [@ NS_NewNamedThread] vs. [@ mozilla::ThreadedDriver::Shutdown]

- **Product**: Core
- **Component**: WebRTC: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: assertion, csectype-race, pernosco-wanted, regression, sec-low, testcase-wanted
- **Severity**: S3
- **Created**: 2024-02-26T21:24:52Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1882172