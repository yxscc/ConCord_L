# SYZBOT-b7aeb9318541a1c7 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in corrupted

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=b7aeb9318541a1c709f1
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7bc40aedf24d31d8bea80e1161e996ef4299fb10 (mac80211: free sta in sta_info_insert_finish() on errors)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=dcd479e10a0510522a5d88b29b8f79ea3467d501 (mac80211: always wind down STA state)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/mac80211/sta_info.c?id=585e5b17b92dead8a3aca4e3c9876fbca5f7e0ba#n1962 (net/mac80211/sta_info.c:1962)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=585e5b17b92dead8a3aca4e3c9876fbca5f7e0ba (585e5b17b92d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=eccc876724927ff3b9ff91f36f7b6b159e948f0c (eccc87672492)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e2f0c565ec70eb9e4d3b98deb5892af62de8b98d (e2f0c565ec70)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bf3e76289cd28b87f679cd53e26d67fd708d718a (bf3e76289cd2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=52755b66ddcef2e897778fac5656df18817b59ab (52755b66ddce)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=bf3e76289cd28b87f679cd53e26d67fd708d718a (bf3e76289cd2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=97306be45fbe7a02461c3c2a57e666cf662b1aaf (97306be45fbe)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=97306be45fbe7a02461c3c2a57e666cf662b1aaf (97306be45fbe)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=df54228515593d1dc1df538786a94beb690f8cff (df5422851559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=df54228515593d1dc1df538786a94beb690f8cff (df5422851559)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=830382e4ccb5e5d9164fcd28854238ef5f5a1751 (830382e4ccb5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=1c26ac6ab3ce47ee2e6342373681dedbb97e21a3 (1c26ac6ab3ce)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=d055126180564a57fe533728a4e93d0cb53d49b3 (d05512618056)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=2d38c5802f4626e85d280b68481c3f3ca4853ecb (2d38c5802f46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=2d38c5802f4626e85d280b68481c3f3ca4853ecb (2d38c5802f46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=774626fa440e4c01bcbe5213cd5220dea545c9f7 (774626fa440e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=92edc4aef86780a8ad01b092c6d6630bb3cb423d (92edc4aef867)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6dd65e60af981e77a6bc142d82138c26fb18c3e9 (6dd65e60af98)