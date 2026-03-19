# MOZILLA-1837550 Bug Report

## Summary
Permanent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/ipc/chromium/src/base/condition_variable_posix.cc:55:12 in ConditionVariable::~ConditionVariable() in PortsTest.Basic1

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S2
- **Created**: 2023-06-09T00:52:28Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1837550
- https://bugzilla.mozilla.org/show_bug.cgi?id=1392831
- https://bugzilla.mozilla.org/show_bug.cgi?id=1524072