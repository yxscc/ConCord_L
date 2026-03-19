# MOZILLA-1542581 Bug Report

## Summary
Race condition in google_breakpad::CrashGenerationServer::AddClient leading to UAF write in broker (Sandbox escape / LPE)

- **Product**: Toolkit
- **Component**: Crash Reporting
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, csectype-sandbox-escape, regression, reporter-external, sec-high
- **Severity**: critical
- **Created**: 2019-04-07T06:16:21Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1542581