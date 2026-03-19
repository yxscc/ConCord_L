# MOZILLA-1646302 Bug Report

## Summary
[warp] Crash [@ js::jit::CacheIRWriter::copyStubData] or Crash [@ void js::TenuringTracer::traverse] or Assertion failure: isObject(), at js/Value.h:745

- **Product**: Core
- **Component**: JavaScript Engine: JIT
- **Status**: VERIFIED (FIXED)
- **Keywords**: assertion, crash, regression, testcase
- **Severity**: S3
- **Created**: 2020-06-17T09:15:44Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1646302