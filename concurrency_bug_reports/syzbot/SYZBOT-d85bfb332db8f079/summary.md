# SYZBOT-d85bfb332db8f079 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in __bpf_prog_put

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d85bfb332db8f0794212
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bbeb6e4323dad9b5e0ee9f60c223dd532e2403b1 (bpf, array: fix overflow in max_entries and undefined behavior in index_mask)