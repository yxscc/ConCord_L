# SYZBOT-999bca54de2ee169 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in tick_sched_handle (3)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=999bca54de2ee169c021
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bc6e019b6ee65ff4ebf3ca272f774cf6c67db669 (fou: Prevent unbounded recursion in GUE error handler also with UDP-Lite)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=bc6e019b6ee65ff4ebf3ca272f774cf6c67db669 (fou: Prevent unbounded recursion in GUE error handler also with UDP-Lite)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/tick-sched.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n161 (kernel/time/tick-sched.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n187 (mm/kasan/report.c:187)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n317 (mm/kasan/report.c:317)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic_report.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n135 (mm/kasan/generic_report.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/tick-sched.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n161 (kernel/time/tick-sched.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/tick-sched.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1271 (kernel/time/tick-sched.c:1271)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1389 (kernel/time/hrtimer.c:1389)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1451 (kernel/time/hrtimer.c:1451)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1509 (kernel/time/hrtimer.c:1509)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1035 (arch/x86/kernel/apic/apic.c:1035)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n1060 (arch/x86/kernel/apic/apic.c:1060)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8#n807 (arch/x86/entry/entry_64.S:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1c7fc5cbc33980acd13d668f1c8f0313d6ae9fd8 (1c7fc5cbc339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6b529fb0a3eabf9c4cc3e94c11477250379ce6d8 (6b529fb0a3ea)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6b529fb0a3eabf9c4cc3e94c11477250379ce6d8 (6b529fb0a3ea)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=9c46ae0ea1ee84012737c3da3af2930b494d56f7 (9c46ae0ea1ee)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=2882b06ddaa5fbfaf1e65c1beaed8819fb7a0440 (2882b06ddaa5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=bae4e109837b419b93fbddcb414c86673b1c90a5 (bae4e109837b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6648e120dd1a7a1d6eedea1b7dbe21108a189947 (6648e120dd1a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b71acb0e372160167bf6d5500b88b30b52ccef6e (b71acb0e3721)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=96d4f267e40f9509e8a66e2b39e8b95655617693 (96d4f267e40f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=c151acc6e9ffa08972aa20d8bc07a66081922c1e (c151acc6e9ff)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=e1a76515b0c20c3477200c1345c477cc0e68c4ad (e1a76515b0c2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=2ad0d52699700a91660a406a4046017a2d7f246a (2ad0d5269970)