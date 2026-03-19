# MOZILLA-1874317 Bug Report

## Summary
Data race in RevocableStore.count_ when Runnables from task factories are run on a different thread

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: S3
- **Created**: 2024-01-11T23:26:15Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1874317
- https://bugzilla.mozilla.org/show_bug.cgi?id=1861445