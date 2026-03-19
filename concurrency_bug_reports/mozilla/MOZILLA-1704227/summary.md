# MOZILLA-1704227 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::layers::WebRenderBridgeParent::ClearResources] vs. [@ mozilla::layers::CompositorBridgeParent::GetCompositorBridgeParentFromWindowId]

- **Product**: Core
- **Component**: Graphics: WebRender
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S3
- **Created**: 2021-04-10T00:25:50Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1704227