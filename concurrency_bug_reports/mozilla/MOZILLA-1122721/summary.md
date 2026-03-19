# MOZILLA-1122721 Bug Report

## Summary
Profiler deadlock with pthread_get_stackaddr_np (sampler thread) vs _pthread_find_thread (paused Compositor thread)

- **Product**: Core
- **Component**: Gecko Profiler
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2015-01-16T20:59:17Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1122721