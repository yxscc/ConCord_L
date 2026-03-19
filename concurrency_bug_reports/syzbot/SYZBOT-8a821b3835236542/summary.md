# SYZBOT-8a821b3835236542 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in corrupted (3)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: syz
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=8a821b383523654227bf
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=95fa145479fbc0a0c1fd3274ceb42ec03c042a4a (bpf: sockmap/tls, close can race with map free)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=e9db4ef6bf4ca9894bb324c76e01b8f1a16b2650 (bpf: sockhash fix omitted bucket lock in sock_close)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/vsprintf.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2503 (lib/vsprintf.c:2503)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n71 (mm/kasan/common.c:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n79 (mm/kasan/common.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n489 (mm/kasan/common.c:489)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n462 (mm/kasan/common.c:462)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/kasan/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n497 (mm/kasan/common.c:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.h?id=045df37e743c7448931131988e99e8fe0cc92a54#n437 (mm/slab.h:437)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n3326 (mm/slab.c:3326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/slab.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n3488 (mm/slab.c:3488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n343 (kernel/fork.c:343)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n528 (kernel/fork.c:528)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n1341 (kernel/fork.c:1341)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n1397 (kernel/fork.c:1397)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2032 (kernel/fork.c:2032)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n1800 (kernel/fork.c:1800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2369 (kernel/fork.c:2369)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2476 (kernel/fork.c:2476)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2470 (kernel/fork.c:2470)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/fork.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n2470 (kernel/fork.c:2470)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n301 (arch/x86/entry/common.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/usercopy.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n74 (mm/usercopy.c:74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/mm/usercopy.c?id=045df37e743c7448931131988e99e8fe0cc92a54#n74 (mm/usercopy.c:74)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=045df37e743c7448931131988e99e8fe0cc92a54 (045df37e743c)