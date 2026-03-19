# SYZBOT-8a3140afa87af908 - Syzbot Bug Report

## Title
KMSAN: use-after-free in rdma_listen

- **Crash Type**: KMSAN
- **Subsystem**: 
- **Reproducer**: 18
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=8a3140afa87af908de127c524f9b31a364ec633b
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5fc01fb846bce8fa6d5f95e2625b8ce0f8e86810 (RDMA/cma: Rollback source IP address if failing to acquire device)