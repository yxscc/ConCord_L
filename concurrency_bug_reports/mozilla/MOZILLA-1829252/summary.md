# MOZILLA-1829252 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::nsAvailableMemoryWatcherBase::OnUnloadAttemptCompleted] vs. [@ mozilla::CreateAvailableMemoryWatcher]

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-low
- **Severity**: S2
- **Created**: 2023-04-20T23:38:19Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1829252