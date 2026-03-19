# SYZBOT-0b272670f47bbf00 - Syzbot Bug Report

## Title
KCSAN: data-race in fib_alias_hw_flags_set / fib_alias_hw_flags_set

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=0b272670f47bbf00cb4532d724b4149c99c54836
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9fcf986cc4bc6a3a39f23fbcbbc3a9e52d3c24fd (ipv4: fix data races in fib_alias_hw_flags_set)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n1050 (net/ipv4/fib_trie.c:1050)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n350 (drivers/net/netdevsim/fib.c:350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n367 (drivers/net/netdevsim/fib.c:367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n429 (drivers/net/netdevsim/fib.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n461 (drivers/net/netdevsim/fib.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n881 (drivers/net/netdevsim/fib.c:881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n1477 (drivers/net/netdevsim/fib.c:1477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2370 (kernel/workqueue.c:2370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2456 (kernel/workqueue.c:2456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n377 (kernel/kthread.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/fib_trie.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n1054 (net/ipv4/fib_trie.c:1054)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n350 (drivers/net/netdevsim/fib.c:350)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n367 (drivers/net/netdevsim/fib.c:367)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n429 (drivers/net/netdevsim/fib.c:429)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n461 (drivers/net/netdevsim/fib.c:461)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n881 (drivers/net/netdevsim/fib.c:881)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/netdevsim/fib.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n1477 (drivers/net/netdevsim/fib.c:1477)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2307 (kernel/workqueue.c:2307)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2370 (kernel/workqueue.c:2370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/workqueue.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n2456 (kernel/workqueue.c:2456)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9#n377 (kernel/kthread.c:377)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1d41d2e82623b40ee27811fe9ea38bafe2e722e9 (1d41d2e82623)