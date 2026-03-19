# MOZILLA-844768 Bug Report

## Summary
TSan: Thread data race in js::MaybeGC(JSContext*) vs. js::gc::Chunk::addArenaToFreeList(JSRuntime*, js::gc::ArenaHeader*)

- **Product**: Core
- **Component**: General
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-want
- **Severity**: critical
- **Created**: 2013-02-25T11:30:13Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=844768