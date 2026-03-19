# SYZBOT-c611b5beb8dec04f - Syzbot Bug Report

## Title
KCSAN: data-race in __se_sys_perf_event_open / find_get_context

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=c611b5beb8dec04ff9b2
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6c605f8371159432ec61cbb1488dcf7ad24ad19a (perf: Fix data race between pin_count increment/decrement)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n4612 (kernel/events/core.c:4612)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n12085 (kernel/events/core.c:12085)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n11921 (kernel/events/core.c:11921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n11921 (kernel/events/core.c:11921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n1520 (kernel/events/core.c:1520)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n12316 (kernel/events/core.c:12316)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n11921 (kernel/events/core.c:11921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/events/core.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n11921 (kernel/events/core.c:11921)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=614124bea77e452aa6df7a8714e8bc820b489922#n47 (arch/x86/entry/common.c:47)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=614124bea77e452aa6df7a8714e8bc820b489922 (614124bea77e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c4681547bcce777daf576925a966ffa824edd09d (c4681547bcce)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=45af60e7ced07ae3def41368c3d260dbf496fbce (45af60e7ced0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c3d0e3fd41b7f0f5d5d5b6022ab7e813f04ea727 (c3d0e3fd41b7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=bd3c9cdb21a2674dd0db70199df884828e37abd4 (bd3c9cdb21a2)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd860052c99b1e088352bdd4fb7aef46f8d2ef47 (dd860052c99b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d72cd4ad4174cfd2257c426ad51e4f53bcfde9c9 (d72cd4ad4174)