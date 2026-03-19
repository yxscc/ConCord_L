# MOZILLA-844755 Bug Report

## Summary
TSan: Thread data race in js::gc::ChunkBitmap::isMarked(js::gc::Cell const*, unsigned int) vs. js::gc::ChunkBitmap::getMarkWordAndMask

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: N/A
- **Created**: 2013-02-25T10:56:11Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=844755