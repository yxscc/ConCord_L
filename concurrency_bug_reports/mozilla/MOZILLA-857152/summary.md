# MOZILLA-857152 Bug Report

## Summary
Race conditions around ContentParent::GetAll (and similar methods) and sending messages to processes causes crashes in debug builds, perhaps other problems

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2013-04-02T16:42:25Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=857152