# MOZILLA-905370 Bug Report

## Summary
Data race on js::SelfHostedClass::head (in JSRuntime::finishSelfHosting())

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, regression, sec-critical
- **Severity**: normal
- **Created**: 2013-08-14T20:45:58Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=905370