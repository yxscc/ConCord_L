# MOZILLA-807012 Bug Report

## Summary
WebRTC possible data race with CSF::CallControlManagerImpl::notifyDeviceEventObservers vs. sipcc::PeerConnectionCtx::Initialize

- **Product**: Core
- **Component**: WebRTC: Signaling
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: major
- **Created**: 2012-10-30T17:36:22Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=807012