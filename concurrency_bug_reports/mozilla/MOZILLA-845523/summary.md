# MOZILLA-845523 Bug Report

## Summary
TSan: Thread data race in sipcc::PeerConnectionCtx::onDeviceEvent() vs. sipcc::PeerConnectionCtx::ChangeSipccState()

- **Product**: Core
- **Component**: WebRTC
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-want
- **Severity**: critical
- **Created**: 2013-02-26T21:24:40Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=845523
- https://bugzilla.mozilla.org/show_bug.cgi?id=806825