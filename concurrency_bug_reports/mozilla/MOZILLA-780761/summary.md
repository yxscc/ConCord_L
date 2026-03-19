# MOZILLA-780761 Bug Report

## Summary
Race condition in initializing message manager for window.opened <iframe mozbrowser>s causes test_browserElement_oop_OpenNamed.html (from bug 780546) to fail intermittently

- **Product**: Core
- **Component**: DOM: Core & HTML
- **Status**: RESOLVED (FIXED)
- **Keywords**: intermittent-failure
- **Severity**: normal
- **Created**: 2012-08-06T23:01:18Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=780761