# MOZILLA-1869997 Bug Report

## Summary
MOZ_ASSERT failures in EnsureDbgHelpInitialized lead to deadlock in debug builds due to reentrancy

- **Product**: Core
- **Component**: mozglue
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: S3
- **Created**: 2023-12-14T09:56:41Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1869997