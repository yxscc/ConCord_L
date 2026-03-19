# MOZILLA-1627683 Bug Report

## Summary
Intermittent GECKO(3580) | SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/js/src/gc/Cell.h:736:19 in unsafeSetPtr

- **Product**: Core
- **Component**: JavaScript: GC
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure, regression
- **Severity**: normal
- **Created**: 2020-04-06T13:55:49Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1627683
- https://bugzilla.mozilla.org/show_bug.cgi?id=1626631
- https://bugzilla.mozilla.org/show_bug.cgi?id=1645710