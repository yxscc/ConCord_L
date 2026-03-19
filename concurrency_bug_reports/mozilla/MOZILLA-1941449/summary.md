# MOZILLA-1941449 Bug Report

## Summary
Perma or frequent (depends on push) Linux tsan SUMMARY: ThreadSanitizer: lock-order-inversion (potential deadlock) /builds/worker/checkouts/gecko/xpcom/threads/RecursiveMutex.cpp:71:3 in mozilla::RecursiveMutex::LockInternal()

- **Product**: Core
- **Component**: Graphics: Text
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure, regression
- **Severity**: --
- **Created**: 2025-01-13T23:58:01Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1941449