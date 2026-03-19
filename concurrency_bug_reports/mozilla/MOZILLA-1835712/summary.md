# MOZILLA-1835712 Bug Report

## Summary
Fix a race condition that non-preventDefaulted info from the parent process reaches to APZ first in cases where 0-difference touchmove events

- **Product**: Core
- **Component**: Panning and Zooming
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S3
- **Created**: 2023-05-29T21:37:26Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1835712
- https://bugzilla.mozilla.org/show_bug.cgi?id=1719855