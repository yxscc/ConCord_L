# MOZILLA-1723176 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/gfx/layers/apz/src/AsyncPanZoomController.cpp:6112:10 in mozilla::layers::AsyncPanZoomController::GetZoomAnimationId() const

- **Product**: Core
- **Component**: Panning and Zooming
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, sec-moderate
- **Severity**: S4
- **Created**: 2021-07-30T16:41:55Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1723176
- https://bugzilla.mozilla.org/show_bug.cgi?id=1723170