# MOZILLA-1478036 Bug Report

## Summary
kernel32 VirtualAlloc hook jumps to invalid (not mapped) address. Race condition

- **Product**: Core
- **Component**: mozglue
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: normal
- **Created**: 2018-07-24T15:21:40Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1478036