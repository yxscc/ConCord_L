# MOZILLA-1671923 Bug Report

## Summary
ThreadSanitizer: data race on secondary_sinks_ [@RtpVideoStreamReceiver::RemoveSecondarySink] vs [@RtpVideoStreamReceiver::OnRtpPacket]

- **Product**: Core
- **Component**: WebRTC: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-high
- **Severity**: S2
- **Created**: 2020-10-19T12:45:41Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1671923