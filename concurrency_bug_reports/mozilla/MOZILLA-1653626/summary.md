# MOZILLA-1653626 Bug Report

## Summary
ThreadSanitizer: data race in webrtc.org [@ webrtc::RTCPReceiver::HandleSenderReport] vs [@ webrtc::RTCPReceiver::RemoteRTCPSenderInfo]

- **Product**: Core
- **Component**: WebRTC: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S2
- **Created**: 2020-07-17T16:44:12Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1653626