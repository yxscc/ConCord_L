# SYZBOT-5f47a8cea6a12b77 - Syzbot Bug Report

## Title
BUG: sleeping function called from invalid context in __might_resched

- **Crash Type**: BUG
- **Subsystem**: 
- **Reproducer**: 5
- **Bisect**: C
- **Crash Count**: inconclusive

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=5f47a8cea6a12b77a876
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1ee33b1ca2b8dabfcc17198ffd049a6b55674a86 (tty: n_hdlc: make n_hdlc_tty_wakeup() asynchronous)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8ab774587903771821b59471cc723bba6d893942 (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8ab774587903771821b59471cc723bba6d893942 (git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git --)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=[unknown] (git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git ---)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8ab774587903771821b59471cc723bba6d893942 (git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git --)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/printk/printk.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n2525 (kernel/printk/printk.c:2525)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_ldisc.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n252 (drivers/tty/tty_ldisc.c:252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/spinlock.h?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n379 (include/linux/spinlock.h:379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n877 (drivers/tty/tty_ioctl.c:877)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_ldisc.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n273 (drivers/tty/tty_ldisc.c:273)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/spinlock_api_smp.h?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n151 (include/linux/spinlock_api_smp.h:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/spinlock.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n194 (kernel/locking/spinlock.c:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/spinlock_api_smp.h?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n117 (include/linux/spinlock_api_smp.h:117)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/locking/spinlock.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n170 (kernel/locking/spinlock.c:170)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kernel/fpu/core.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n601 (arch/x86/kernel/fpu/core.c:601)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kernel/fpu/core.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n647 (arch/x86/kernel/fpu/core.c:647)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kernel/fpu/core.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n452 (arch/x86/kernel/fpu/core.c:452)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/kernel/fpu/core.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n646 (arch/x86/kernel/fpu/core.c:646)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n88 (lib/dump_stack.c:88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n106 (lib/dump_stack.c:106)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/sched/core.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n9554 (kernel/sched/core.c:9554)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/printk/printk.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n2525 (kernel/printk/printk.c:2525)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/vt/vt.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n2908 (drivers/tty/vt/vt.c:2908)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/vt/vt.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n3295 (drivers/tty/vt/vt.c:3295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/n_hdlc.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n290 (drivers/tty/n_hdlc.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_io.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n534 (drivers/tty/tty_io.c:534)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_io.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n806 (drivers/tty/tty_io.c:806)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_io.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n799 (drivers/tty/tty_io.c:799)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n880 (drivers/tty/tty_ioctl.c:880)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/n_hdlc.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n633 (drivers/tty/n_hdlc.c:633)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/drivers/tty/tty_io.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n2814 (drivers/tty/tty_io.c:2814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n51 (fs/ioctl.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n874 (fs/ioctl.c:874)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n860 (fs/ioctl.c:860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/fs/ioctl.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n860 (fs/ioctl.c:860)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019 (f2e19fd15bd7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=debe436e77c72fcee804fb867f275e6d31aa999c (debe436e77c7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=881007522c8fcc3785c75432dbb149ca1b78e106 (881007522c8f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=cb690f5238d71f543f4ce874aa59237cf53a877c (cb690f5238d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e851dfae4371d3c751f1e18e8eb5eba993de1467 (e851dfae4371)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=512b7931ad0561ffe14265f9ff554a3c081b476b (512b7931ad05)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=debe436e77c72fcee804fb867f275e6d31aa999c (debe436e77c7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f2e19fd15bd7cba347ce50be71955f5cd28a6019 (f2e19fd15bd7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6a37ebbe07bf72cd5fd791d67a664f37c8f17a13 (6a37ebbe07bf)