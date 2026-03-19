# MOZILLA-1517452 Bug Report

## Summary
TSAN detects data race when background ion compilation reads flag written by foreground wasm module instantiation

- **Product**: Core
- **Component**: JavaScript Engine: JIT
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: normal
- **Created**: 2019-01-03T11:39:22Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1517452
- https://bugzilla.mozilla.org/show_bug.cgi?id=1623542