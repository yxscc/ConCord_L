# MOZILLA-1599005 Bug Report

## Summary
Race condition in firefox!sandbox::SharedMemIPCServer::Init leading to relative out-of-bounds read/write in the broker process (Sandbox escape / LPE)

- **Product**: Core
- **Component**: Security: Process Sandboxing
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-priv-escalation, csectype-sandbox-escape, reporter-external, sec-high
- **Severity**: normal
- **Created**: 2019-11-25T07:16:27Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1599005