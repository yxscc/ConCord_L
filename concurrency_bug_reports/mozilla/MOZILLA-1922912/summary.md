# MOZILLA-1922912 Bug Report

## Summary
Intermittent SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/dom/media/mediasink/AudioSink.cpp:138:35 in mozilla::AudioSink::InitializeAudioStream(mozilla::AudioSink::PlaybackParams const&, RefPtr<AudioDeviceInfo> const&, mozilla::Audio

- **Product**: Core
- **Component**: Audio/Video
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure, sec-low
- **Severity**: S3
- **Created**: 2024-10-05T22:14:09Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1922912