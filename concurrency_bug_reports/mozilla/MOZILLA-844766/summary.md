# MOZILLA-844766 Bug Report

## Summary
TSan: Thread data race in js::MaybeGC(JSContext*) vs. js::gc::Chunk::releaseArena

- **Product**: Core
- **Component**: General
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-want
- **Severity**: critical
- **Created**: 2013-02-25T11:26:55Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=844766