# MOZILLA-1607426 Bug Report

## Summary
ThreadSanitizer: data race [@ get] vs. [@ assign_assuming_AddRef] ([@ nsPACMan::ProcessPending] vs. [@ PACLoadComplete::Run])

- **Product**: Core
- **Component**: Networking
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-01-07T11:38:12Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607426