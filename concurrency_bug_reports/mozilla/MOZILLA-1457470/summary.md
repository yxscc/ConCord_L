# MOZILLA-1457470 Bug Report

## Summary
Avoid race condition where we sample APZ transforms concurrently with updating the hit-testing tree

- **Product**: Core
- **Component**: Graphics: WebRender
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2018-04-27T14:21:58Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1457470
- https://github.com/servo/webrender/pull/2703