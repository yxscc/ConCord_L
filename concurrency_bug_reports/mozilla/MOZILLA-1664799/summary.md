# MOZILLA-1664799 Bug Report

## Summary
ThreadSanitizer: lock-order-inversion (potential deadlock) [@ mozilla::detail::MutexImpl::lock] through [@ TelemetryScalar::Add] vs. [@ TelemetryHistogram::Accumulate]

- **Product**: Toolkit
- **Component**: Telemetry
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: S4
- **Created**: 2020-09-14T13:12:20Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1664799