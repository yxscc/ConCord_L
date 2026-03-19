# MOZILLA-1681950 Bug Report

## Summary
ThreadSanitizer: data race [@ __xstat64] vs. [@ __xstat64] via [@ mozilla::PreferencesWriter::Write]

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-12-11T13:56:33Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1681950
- https://bugzilla.mozilla.org/show_bug.cgi?id=1682571