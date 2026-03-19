# MOZILLA-549435 Bug Report

## Summary
TEST-UNEXPECTED-FAIL | "deadlock" test failing because of "WARNING: XPCOM objects created/destroyed from static ctor/dtor: 'gActivityTLS != BAD_TLS_INDEX && NS_PTR_TO_INT32(PR_GetThreadPrivate(gActivityTLS)) == 0"

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2010-03-01T21:54:11Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=549435