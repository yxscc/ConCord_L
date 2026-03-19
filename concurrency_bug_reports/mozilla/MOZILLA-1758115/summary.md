# MOZILLA-1758115 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: lock-order-inversion (potential deadlock) /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:96:3 in mutexLock

- **Product**: Core
- **Component**: DOM: Navigation
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure, regression
- **Severity**: S4
- **Created**: 2022-03-04T13:53:03Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1758115
- https://bugzilla.mozilla.org/show_bug.cgi?id=1758379