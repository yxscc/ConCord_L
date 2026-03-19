# MOZILLA-1157323 Bug Report

## Summary
TSan: data races in xpcom/threads/nsTimerImpl.cpp InitCommon / GetGeneration / ReleaseTimerInternal / IsRepeatingPrecisely

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2015-04-22T16:42:40Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1157323
- https://bugzilla.mozilla.org/show_bug.cgi?id=1307350