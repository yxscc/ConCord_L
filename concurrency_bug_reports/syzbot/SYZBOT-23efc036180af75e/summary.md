# SYZBOT-23efc036180af75e - Syzbot Bug Report

## Title
KMSAN: use-after-free in rxrpc_put_peer

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=23efc036180af75ea01792178cdccb83c49724b2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=91fcfbe8852edb929ff8702534525031a15d0aa6 (rxrpc: Fix call crypto state cleanup)