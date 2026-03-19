# MOZILLA-1984952 Bug Report

## Summary
ThreadSanitizer: CHECK failed: sanitizer_deadlock_detector1.cpp:166 "((!dd.isHeld(&lt->dd, m->id))) != (0)" (0x0, 0x0) (tid=<random>)

- **Product**: Core
- **Component**: Sanitizers
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: --
- **Created**: 2025-08-25T06:52:52Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1984952