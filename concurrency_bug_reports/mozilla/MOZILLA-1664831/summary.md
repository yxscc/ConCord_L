# MOZILLA-1664831 Bug Report

## Summary
ThreadSanitizer: data race [@ assign_assuming_AddRef] vs. [@ get] ([@ mozilla::layers::ImageClientSingle::UpdateImage] vs [@ operator=<mozilla::layers::SyncObjectClient>]

- **Product**: Core
- **Component**: Graphics
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-high
- **Severity**: --
- **Created**: 2020-09-14T15:14:06Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1664831