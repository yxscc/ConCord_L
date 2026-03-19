# MOZILLA-1878199 Bug Report

## Summary
ThreadSanitizer: data race [@ AddFontFaceSet] vs. [@ mozilla::dom::FontFaceImpl::Entry::GetUserFontSets]

- **Product**: Core
- **Component**: Layout: Text and Fonts
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, sec-moderate
- **Severity**: S3
- **Created**: 2024-02-02T01:24:32Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1878199