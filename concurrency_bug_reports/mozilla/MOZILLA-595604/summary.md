# MOZILLA-595604 Bug Report

## Summary
Crash on peacekeeper benchmark [@ js_GetPropertyHelper(JSContext*, JSObject*, int, unsigned int, js::Value*) ] or [@ js::mjit::ic::GetProp(js::VMFrame&, unsigned long) ] or [@ WillDeadlock ]

- **Product**: Core
- **Component**: JavaScript Engine
- **Status**: RESOLVED (FIXED)
- **Keywords**: crash, regression
- **Severity**: critical
- **Created**: 2010-09-12T08:09:26Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=595604