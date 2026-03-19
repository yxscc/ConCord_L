# MOZILLA-1601632 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::ScriptPreloader::MaybeFinishOffThreadDecode] vs. [@ mozilla::ScriptPreloader::OffThreadDecodeCallback] on mToken

- **Product**: Core
- **Component**: XPConnect
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: critical
- **Created**: 2019-12-05T14:12:27Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1601632
- https://bugzilla.mozilla.org/show_bug.cgi?id=1677913