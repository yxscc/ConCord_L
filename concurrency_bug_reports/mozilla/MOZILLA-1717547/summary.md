# MOZILLA-1717547 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: lock-order-inversion (potential deadlock) /builds/worker/checkouts/gecko/mozglue/misc/Mutex_posix.cpp:96:3 in mutexLock

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure, regression
- **Severity**: S4
- **Created**: 2021-06-21T23:22:19Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1717547
- https://bugzilla.mozilla.org/show_bug.cgi?id=1713148