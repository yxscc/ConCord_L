# MOZILLA-1461262 Bug Report

## Summary
Re-factor JS-exposed TelemetryHistogram:: internal_JSKeyedHistogram_Clear to avoid both races and deadlocks

- **Product**: Toolkit
- **Component**: Telemetry
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2018-05-14T07:28:42Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1461262