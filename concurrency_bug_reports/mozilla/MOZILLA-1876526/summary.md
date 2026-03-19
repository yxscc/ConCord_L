# MOZILLA-1876526 Bug Report

## Summary
cubeb-related deadlocks due to cubeb_stream_destroy on main, and excessive locking in CubebUtils

- **Product**: Core
- **Component**: Audio/Video: MediaStreamGraph
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S2
- **Created**: 2024-01-25T13:48:51Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1876526
- https://bugzilla.mozilla.org/show_bug.cgi?id=1877103
- https://bugzilla.mozilla.org/show_bug.cgi?id=1887812