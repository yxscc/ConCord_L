# SYZBOT-a4387f5b6b799f6b - Syzbot Bug Report

## Title
KASAN: use-after-free Read in v4l2_release

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=a4387f5b6b799f6becbf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c666355e60ddb4748ead3bdd983e3f7f2224aaf0 (media: radio-raremono: change devm_k*alloc to k*alloc)
- Fix: https://github.com/google/kasan/commit/69bbe8c72e6f78d30efd42abefc2b49e0dfa2ac9 (https://github.com/google/kasan.git usb-fuzzer)
- Fix: https://github.com/google/kasan/commit/69bbe8c72e6f78d30efd42abefc2b49e0dfa2ac9 (https://github.com/google/kasan.git usb-fuzzer)