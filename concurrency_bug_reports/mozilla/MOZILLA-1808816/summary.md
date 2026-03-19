# MOZILLA-1808816 Bug Report

## Summary
Intermittent headless-spi SUMMARY: ThreadSanitizer: data race /builds/worker/checkouts/gecko/security/nss/lib/pki/pki3hack.c:750:15 in fill_CERTCertificateFields

- **Product**: Core
- **Component**: Security: PSM
- **Status**: RESOLVED (FIXED)
- **Keywords**: csectype-race, intermittent-failure
- **Severity**: --
- **Created**: 2023-01-06T00:24:07Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1808816
- https://bugzilla.mozilla.org/show_bug.cgi?id=1808236
- https://bugzilla.mozilla.org/show_bug.cgi?id=1815998