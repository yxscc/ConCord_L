# MOZILLA-1711234 Bug Report

## Summary
Intermittent valgrind-test | Conditional jump or move depends on uninitialised value(s) at DoFramePointerStackWalk / mozilla::FramePointerStackWalk / DoFramePointerBacktrace / profiler_suspend_and_sample_thread

- **Product**: Core
- **Component**: mozglue
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: S4
- **Created**: 2021-05-14T14:28:33Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1711234