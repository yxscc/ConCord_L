# SYZBOT-9cbc6bed3a22f1d3 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage (5)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9cbc6bed3a22f1d37395
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f4e61f0c9add3b00bd5f2df3c814d688849b8707 (x86/kvm: Fix broken irq restoration in kvm_wait)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=c2ff53d8049f30098153cd2d1299a44d7b124c57 (net: Add priv_flags for allow tx skb without linear)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=a5b00f5b78b7adb9f6f37381da2a54db6d37cd11 (a5b00f5b78b7)