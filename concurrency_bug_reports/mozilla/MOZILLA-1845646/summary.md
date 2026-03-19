# MOZILLA-1845646 Bug Report

## Summary
Fix a race condition where we don't properly handle scroll position updates until we received the proper layersId from the parent process painting

- **Product**: Core
- **Component**: Panning and Zooming
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S3
- **Created**: 2023-07-27T03:33:08Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1845646
- https://bugzilla.mozilla.org/show_bug.cgi?id=1841305
- https://github.com/web-platform-tests/wpt/pull/41200