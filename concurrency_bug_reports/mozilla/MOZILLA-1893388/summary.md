# MOZILLA-1893388 Bug Report

## Summary
ThreadSanitizer: data race [@ mozilla::BitWriter::WriteBits] vs. [@ mozilla::VideoInfo::operator==]

- **Product**: Core
- **Component**: Audio/Video: Playback
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-high
- **Severity**: S2
- **Created**: 2024-04-25T07:29:21Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1893388