# MOZILLA-979293 Bug Report

## Summary
TSan: Off-thread parsing races the main thread accessing the atom table (data race js/HashTable.h:715 isFree)

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2014-03-04T14:53:01Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=979293