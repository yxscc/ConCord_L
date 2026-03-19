# SYZBOT-6182afad5045e670 - Syzbot Bug Report

## Title
KCSAN: data-race in rxrpc_peer_keepalive_worker / rxrpc_send_data_packet

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=6182afad5045e6703b3d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5d5fe8bcd331f1e34e0943ec7c18432edfcf0e8b (rxrpc: Fix data-race warning and potential load/store tearing)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/output.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n714 (net/rxrpc/output.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n255 (net/rxrpc/call_event.c:255)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n277 (net/rxrpc/call_event.c:277)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/call_event.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n401 (net/rxrpc/call_event.c:401)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/io_thread.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n550 (net/rxrpc/io_thread.c:550)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n463 (kernel/kthread.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n158 (arch/x86/kernel/process.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/peer_event.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n268 (net/rxrpc/peer_event.c:268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/rxrpc/peer_event.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n341 (net/rxrpc/peer_event.c:341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n3263 (kernel/workqueue.c:3263)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n3346 (kernel/workqueue.c:3346)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n3427 (kernel/workqueue.c:3427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n463 (kernel/kthread.c:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n158 (arch/x86/kernel/process.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=30f09200cc4aefbd8385b01e41bde2e4565a6f0e (30f09200cc4a)