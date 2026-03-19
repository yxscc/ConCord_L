# MOZILLA-1607153 Bug Report

## Summary
ThreadSanitizer: data race [@ IPC::Channel::ChannelImpl::ProcessIncomingMessages] vs. [@ GetClientFileDescriptorMapping]

- **Product**: Core
- **Component**: IPC
- **Status**: RESOLVED (FIXED)
- **Keywords**: regression
- **Severity**: critical
- **Created**: 2020-01-06T09:55:02Z

## References
- https://bugzilla.mozilla.org/show_bug.cgi?id=1607153
- https://bugzilla.mozilla.org/show_bug.cgi?id=1608603