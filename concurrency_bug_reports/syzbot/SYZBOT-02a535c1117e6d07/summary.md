# SYZBOT-02a535c1117e6d07 - Syzbot Bug Report

## Title
KCSAN: data-race in vm_area_dup / vma_interval_tree_remove (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=02a535c1117e6d07b966
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=cda099b37d7165fc73a63961739acf026444cde2 (fork: Annotate a data race in vm_area_dup())