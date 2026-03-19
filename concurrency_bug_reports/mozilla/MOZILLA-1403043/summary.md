# MOZILLA-1403043 Bug Report

## Summary
AudioStream reenters libcubeb from within data_callback, resulting in potential deadlocks

- **Product**: Core
- **Component**: Audio/Video: Playback
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2017-09-26T02:27:40Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1403043