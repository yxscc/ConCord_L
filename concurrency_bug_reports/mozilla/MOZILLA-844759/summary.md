# MOZILLA-844759 Bug Report

## Summary
TSan: Thread data race in js::gc::ArenaLists::allocateFromArena(JSCompartment*, js::gc::AllocKind) vs. js::gc::ArenaLists::backgroundFinalize(js::FreeOp*, js::gc::ArenaHeader*, bool)

- **Product**: Core
- **Component**: General
- **Status**: RESOLVED (FIXED)
- **Keywords**: sec-want
- **Severity**: critical
- **Created**: 2013-02-25T11:05:51Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=844759