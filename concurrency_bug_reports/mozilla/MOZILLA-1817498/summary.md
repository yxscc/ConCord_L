# MOZILLA-1817498 Bug Report

## Summary
Deadlock from BackgroundHangThread::NotifyActivity() creating a timer while holding mGraphMutex

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, regression
- **Severity**: S3
- **Created**: 2023-02-17T20:32:17Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1817498
- https://bugzilla.mozilla.org/show_bug.cgi?id=1814718
- https://bugzilla.mozilla.org/show_bug.cgi?id=1818758