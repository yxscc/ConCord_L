# MOZILLA-1627572 Bug Report

## Summary
Intermittent tsan: ThreadSanitizer: data race /builds/worker/checkouts/gecko/xpcom/io/FilePreferences.cpp:272:7 in mozilla::FilePreferences::IsAllowedPath(nsTSubstring<char> const&)

- **Product**: Core
- **Component**: XPCOM
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: normal
- **Created**: 2020-04-06T00:49:26Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1627572