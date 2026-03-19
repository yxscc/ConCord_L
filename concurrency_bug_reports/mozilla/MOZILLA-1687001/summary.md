# MOZILLA-1687001 Bug Report

## Summary
ThreadSanitizer: data race [@ TransactionBase::CommitOp::CommitOrRollbackAutoIncrementCounts ] vs. [@ FullDatabaseMetadata::Duplicate]

- **Product**: Core
- **Component**: Storage: IndexedDB
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S3
- **Created**: 2021-01-15T18:05:18Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1687001