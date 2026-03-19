# MOZILLA-1629128 Bug Report

## Summary
Intermittent tsan ThreadSanitizer: data race /builds/worker/checkouts/gecko/js/src/jsapi.cpp:3074:20 in PropertySpecNameToId(JSContext*, JSPropertySpec::Name, JS::MutableHandle<JS::PropertyKey>, js::PinningBehavior)

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: normal
- **Created**: 2020-04-10T18:12:30Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1629128
- https://bugzilla.mozilla.org/show_bug.cgi?id=1651723