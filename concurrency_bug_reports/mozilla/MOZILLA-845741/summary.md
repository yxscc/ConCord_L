# MOZILLA-845741 Bug Report

## Summary
TSan: Thread data race in mozilla::MediaStreamGraphImpl::ExtractPendingInput() vs. mozilla::SourceMediaStream::FinishWithLockHeld()

- **Product**: Core
- **Component**: WebRTC
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-want
- **Severity**: critical
- **Created**: 2013-02-27T09:33:54Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=845741