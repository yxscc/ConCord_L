# MOZILLA-1656064 Bug Report

## Summary
SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/media/MediaTrackGraph.cpp:649:20 in mozilla::MediaTrackGraphImpl::OpenAudioInputImpl(void const*, mozilla::AudioDataListener*)

- **Product**: Core
- **Component**: WebRTC: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-low
- **Severity**: normal
- **Created**: 2020-07-29T20:03:56Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1656064
- https://bugzilla.mozilla.org/show_bug.cgi?id=1546865