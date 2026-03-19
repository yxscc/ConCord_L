# MOZILLA-1618444 Bug Report

## Summary
Crash in EnsureNextIteration() from SourceMediaTrack::AppendData() due to race with MediaTrackGraphShutDownRunnable

- **Product**: Core
- **Component**: Audio/Video: MediaStreamGraph
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: normal
- **Created**: 2020-02-27T04:49:46Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1618444
- https://bugzilla.mozilla.org/show_bug.cgi?id=1633493