# MOZILLA-1839235 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::layers::VideoBridgeChild::ActorDestroy] vs. [@ mozilla::KnowsCompositorVideo::GetTextureForwarder] on mCanSend

- **Product**: Core
- **Component**: Graphics
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-oom, csectype-race, sec-high, testcase
- **Severity**: S2
- **Created**: 2023-06-19T20:18:19Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1839235