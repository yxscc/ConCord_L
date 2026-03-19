# MOZILLA-1092915 Bug Report

## Summary
race conditions in TrackBuffer::RemoveDecoder() may lead to null deref

- **Product**: Core
- **Component**: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-dos, sec-low
- **Severity**: normal
- **Created**: 2014-11-03T04:53:31Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1092915
- https://bugzilla.mozilla.org/show_bug.cgi?id=1123492