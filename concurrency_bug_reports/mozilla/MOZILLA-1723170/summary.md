# MOZILLA-1723170 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race gecko/gfx/layers/apz/src/AsyncPanZoomController.cpp:736:43 in mozilla::layers::AsyncPanZoomController::AsyncPanZoomController(mozilla::layers::LayersId, mozilla::layers::APZCTreeManager*, RefPtr<mozilla:

- **Product**: Core
- **Component**: Panning and Zooming
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, sec-moderate
- **Severity**: S4
- **Created**: 2021-07-30T16:14:37Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1723170
- https://bugzilla.mozilla.org/show_bug.cgi?id=1722726
- https://bugzilla.mozilla.org/show_bug.cgi?id=1723176