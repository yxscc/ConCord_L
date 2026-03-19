# MOZILLA-1604851 Bug Report

## Summary
Assertion failure: IsIdle(oldState), at xpcom/ds/PLDHashTable.h:142 with concurrent hashtable access from [@ mozilla::net::nsHttpHandler::BlacklistSpdy]

- **Product**: Core
- **Component**: Networking
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, csectype-race, sec-high
- **Severity**: normal
- **Created**: 2019-12-18T17:28:55Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1604851