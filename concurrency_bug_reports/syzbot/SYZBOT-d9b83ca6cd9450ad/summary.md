# SYZBOT-d9b83ca6cd9450ad - Syzbot Bug Report

## Title
KASAN: use-after-free Read in map_lookup_elem

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d9b83ca6cd9450add704
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bbeb6e4323dad9b5e0ee9f60c223dd532e2403b1 (bpf, array: fix overflow in max_entries and undefined behavior in index_mask)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e (8418f8876404)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1545dec46db3858bbce84c2065b579e2925706ab (1545dec46db3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=79d891c1bbb6573cef31dbc2030fba61cfa1df6d (79d891c1bbb6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=79d891c1bbb6573cef31dbc2030fba61cfa1df6d (79d891c1bbb6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8418f88764046d0e8ca6a3c04a69a0e57189aa1e (8418f8876404)