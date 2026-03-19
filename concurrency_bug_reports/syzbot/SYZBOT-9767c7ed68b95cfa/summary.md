# SYZBOT-9767c7ed68b95cfa - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in corrupted (3)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=9767c7ed68b95cfa69e6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7f12c33850482521c961c5c15a50ebe9b9a88d1e (net, bpf: Fix RCU usage in task_cls_state() for BPF programs)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=ee971630f20fd421fffcdc4543731ebcb54ed6d0 (bpf: Allow some trace helpers for all prog types)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=7f12c33850482521c961c5c15a50ebe9b9a88d1e (net, bpf: Fix RCU usage in task_cls_state() for BPF programs)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=e41079f53e8792c99cc8888f545c31bc341ea9ac (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=079e5c56a5c41d285068939ff7b0041ab10386fa (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=079e5c56a5c41d285068939ff7b0041ab10386fa (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/commit/?id=079e5c56a5c41d285068939ff7b0041ab10386fa (bpf-next)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/tree/net/core/netclassid_cgroup.c?id=079e5c56a5c41d285068939ff7b0041ab10386fa#n24 (net/core/netclassid_cgroup.c:24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf-next.git/log/?id=079e5c56a5c41d285068939ff7b0041ab10386fa (079e5c56a5c4)