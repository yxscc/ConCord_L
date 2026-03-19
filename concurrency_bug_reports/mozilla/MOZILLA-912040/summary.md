# MOZILLA-912040 Bug Report

## Summary
TextureClient can race with the deallocation of its shared data if RemoveTextureClient is invoked manually

- **Product**: Core
- **Component**: Graphics: Layers
- **Status**: RESOLVED (FIXED)
- **Keywords**: 
- **Severity**: normal
- **Created**: 2013-09-03T14:25:13Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=912040