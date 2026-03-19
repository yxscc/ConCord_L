# MOZILLA-836493 Bug Report

## Summary
fix race condition with ServiceMainThreadInitializer in mozStorageService.cpp by enforcing consumers to first get a service handle on main-thread.

- **Product**: Core
- **Component**: SQLite and Embedded Database Bindings
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2013-01-30T21:59:46Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=836493