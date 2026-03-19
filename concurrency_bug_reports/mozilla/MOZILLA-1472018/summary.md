# MOZILLA-1472018 Bug Report

## Summary
Crash in shutdownhang | RtlpWaitCouldDeadlock | mozilla::detail::MutexImpl::lock | mozilla::dom::WebCryptoThreadPool::DispatchInternal

- **Product**: Core
- **Component**: DOM: Security
- **Status**: VERIFIED (FIXED)
- **Keywords**: crash, regression
- **Severity**: critical
- **Created**: 2018-06-28T21:47:04Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1472018
- https://bugzilla.mozilla.org/show_bug.cgi?id=1469603