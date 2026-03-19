# MOZILLA-1750044 Bug Report

## Summary
Permafail SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/ipc/glue/GeckoChildProcessHost.cpp:867:23 in SetAlreadyDead

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, regression, sec-moderate
- **Severity**: S4
- **Created**: 2022-01-13T17:23:06Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1750044
- https://bugzilla.mozilla.org/show_bug.cgi?id=1658474
- https://bugzilla.mozilla.org/show_bug.cgi?id=1658072