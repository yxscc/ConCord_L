# MOZILLA-1603504 Bug Report

## Summary
ThreadSanitizer: data race [@ NS_CopySegmentToBuffer] vs. [@ Pickle::WriteBytes] (memcpy race) through HttpChannelParent

- **Product**: Core
- **Component**: Networking: HTTP
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2019-12-12T17:54:38Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1603504