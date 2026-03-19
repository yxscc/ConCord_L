# MOZILLA-1403041 Bug Report

## Summary
MSG reenters libcubeb from within data_callback, resulting in potential deadlocks

- **Product**: Core
- **Component**: Audio/Video: MediaStreamGraph
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2017-09-26T02:23:41Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1403041