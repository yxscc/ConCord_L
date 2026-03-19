# MOZILLA-1087245 Bug Report

## Summary
LogAlloc deadlocks because PoisonIOInterposer's WriteFile replacement ends up allocating memory

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2014-10-22T10:08:15Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1087245