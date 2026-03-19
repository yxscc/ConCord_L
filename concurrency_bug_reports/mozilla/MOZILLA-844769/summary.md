# MOZILLA-844769 Bug Report

## Summary
TSan: Thread data race in AutoTraceSession::AutoTraceSession(JSRuntime *rt, js::HeapState heapState) vs. JSRuntime::isHeapBusy()

- **Product**: Core
- **Component**: JavaScript: GC
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2013-02-25T11:35:10Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=844769
- https://bugzilla.mozilla.org/show_bug.cgi?id=1237058