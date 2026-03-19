# MOZILLA-1600312 Bug Report

## Summary
ThreadSanitizer: data race [@ free] vs. [@ __tsan_atomic64_fetch_sub] involving pointer race [@ mozilla::gfx::SourceSurfaceCapture::~SourceSurfaceCapture]

- **Product**: Core
- **Component**: MFBT
- **Status**: RESOLVED (FIXED)
- **Keywords**: testcase
- **Severity**: critical
- **Created**: 2019-11-29T14:34:24Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1600312