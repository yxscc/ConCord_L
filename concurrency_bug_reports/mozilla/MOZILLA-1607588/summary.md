# MOZILLA-1607588 Bug Report

## Summary
ThreadSanitizer: data race [@ nssSlot_GetToken] vs. [@ nssToken_Destroy] with potential use-after-free during shutdown

- **Product**: Core
- **Component**: Security: PSM
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-01-07T21:47:09Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607588