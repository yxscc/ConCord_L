# MOZILLA-1924988 Bug Report

## Summary
Intermittent ThreadSanitizer: data race /builds/worker/checkouts/gecko/toolkit/components/remote/nsRemoteService.cpp:107:7 in nsRemoteService::AsyncLockStartup(double)

- **Product**: Toolkit
- **Component**: Startup and Profile System
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, regression, sec-moderate, test-verify-fail
- **Severity**: --
- **Created**: 2024-10-16T11:54:50Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1924988