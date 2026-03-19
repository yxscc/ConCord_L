# MOZILLA-1672230 Bug Report

## Summary
ThreadSanitizer: data race [@ bool DoCallback<js::BaseScript>] vs. [@ operator bool] through [@ mozilla::ScriptPreloader::WriteCache]

- **Product**: Core
- **Component**: XPConnect
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2020-10-20T17:01:23Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1672230
- https://bugzilla.mozilla.org/show_bug.cgi?id=1640445