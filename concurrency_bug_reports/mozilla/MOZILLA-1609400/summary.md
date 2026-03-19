# MOZILLA-1609400 Bug Report

## Summary
ThreadSanitizer: data race [@ get] vs. [@ assign_assuming_AddRef] ([@ CurrentDriver] vs. [@ mozilla::MediaTrackGraphImpl::SetCurrentDriver])

- **Product**: Core
- **Component**: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: normal
- **Created**: 2020-01-15T11:45:44Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1609400