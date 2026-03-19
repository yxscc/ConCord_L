# SYZBOT-bf285fcc0a048e02 - Syzbot Bug Report

## Title
KCSAN: data-race in next_expiry_recalc / update_process_times (2)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=bf285fcc0a048e028118
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=79f8b28e85f83563c86f528b91eff19c0c4d1177 (timers: Annotate possible non critical data race of next_expiry)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1967 (kernel/time/timer.c:1967)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2414 (kernel/time/timer.c:2414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2428 (kernel/time/timer.c:2428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2180 (kernel/time/timer.c:2180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer_migration.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n930 (kernel/time/timer_migration.c:930)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer_migration.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1021 (kernel/time/timer_migration.c:1021)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer_migration.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n533 (kernel/time/timer_migration.c:533)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer_migration.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1080 (kernel/time/timer_migration.c:1080)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2451 (kernel/time/timer.c:2451)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n554 (kernel/softirq.c:554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n588 (kernel/softirq.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n428 (kernel/softirq.c:428)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n637 (kernel/softirq.c:637)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n649 (kernel/softirq.c:649)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1043 (arch/x86/kernel/apic/apic.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1043 (arch/x86/kernel/apic/apic.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n702 (arch/x86/include/asm/idtentry.h:702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n165 (include/linux/entry-common.h:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/entry-common.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n198 (include/linux/entry-common.h:198)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n79 (arch/x86/entry/common.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2466 (kernel/time/timer.c:2466)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/timer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n2484 (kernel/time/timer.c:2484)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/tick-sched.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n276 (kernel/time/tick-sched.c:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/tick-sched.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n297 (kernel/time/tick-sched.c:297)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1689 (kernel/time/hrtimer.c:1689)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1753 (kernel/time/hrtimer.c:1753)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/time/hrtimer.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1815 (kernel/time/hrtimer.c:1815)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1032 (arch/x86/kernel/apic/apic.c:1032)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1049 (arch/x86/kernel/apic/apic.c:1049)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1043 (arch/x86/kernel/apic/apic.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/apic/apic.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1043 (arch/x86/kernel/apic/apic.c:1043)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n702 (arch/x86/include/asm/idtentry.h:702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/irqflags.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n48 (arch/x86/include/asm/irqflags.h:48)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/irqflags.h?id=86987d84b968b69a610fd00ab9006c13db193b4e#n106 (arch/x86/include/asm/irqflags.h:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/acpi/processor_idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n111 (drivers/acpi/processor_idle.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/acpi/processor_idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n568 (drivers/acpi/processor_idle.c:568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/acpi/processor_idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n702 (drivers/acpi/processor_idle.c:702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/cpuidle/cpuidle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n267 (drivers/cpuidle/cpuidle.c:267)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/cpuidle/cpuidle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n388 (drivers/cpuidle/cpuidle.c:388)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n155 (kernel/sched/idle.c:155)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n230 (kernel/sched/idle.c:230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n326 (kernel/sched/idle.c:326)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/sched/idle.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n424 (kernel/sched/idle.c:424)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n747 (init/main.c:747)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/init/main.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n1103 (init/main.c:1103)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/head64.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n507 (arch/x86/kernel/head64.c:507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/head64.c?id=86987d84b968b69a610fd00ab9006c13db193b4e#n488 (arch/x86/kernel/head64.c:488)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=86987d84b968b69a610fd00ab9006c13db193b4e (86987d84b968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6b4aa469f04999c3f244515fa7491b4d093c5167 (6b4aa469f049)