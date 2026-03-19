# SYZBOT-726dc8c62c353643 - Syzbot Bug Report

## Title
KCSAN: data-race in random_recv_done / virtio_read (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=726dc8c62c3536431ceb
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ac52578d6e8d300dd50f790f29a24169b1edd26c (hwrng: virtio - Fix race on data_avail and actual data)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/hw_random/virtio-rng.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n70 (drivers/char/hw_random/virtio-rng.c:70)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/hw_random/virtio-rng.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n92 (drivers/char/hw_random/virtio-rng.c:92)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/hw_random/core.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n197 (drivers/char/hw_random/core.c:197)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/hw_random/core.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n234 (drivers/char/hw_random/core.c:234)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n468 (fs/read_write.c:468)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n613 (fs/read_write.c:613)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n623 (fs/read_write.c:623)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n621 (fs/read_write.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/read_write.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n621 (fs/read_write.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/char/hw_random/virtio-rng.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n45 (drivers/char/hw_random/virtio-rng.c:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/virtio/virtio_ring.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n2501 (drivers/virtio/virtio_ring.c:2501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/irq/handle.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n158 (kernel/irq/handle.c:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/irq/handle.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n193 (kernel/irq/handle.c:193)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/irq/handle.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n210 (kernel/irq/handle.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/irq/chip.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n819 (kernel/irq/chip.c:819)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/irqdesc.h?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n158 (include/linux/irqdesc.h:158)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/irq.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n231 (arch/x86/kernel/irq.c:231)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/irq.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n250 (arch/x86/kernel/irq.c:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/irq.c?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n240 (arch/x86/kernel/irq.c:240)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/include/asm/idtentry.h?id=a92b7d26c743b9dc06d520f863d624e94978a1d9#n636 (arch/x86/include/asm/idtentry.h:636)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a92b7d26c743b9dc06d520f863d624e94978a1d9 (a92b7d26c743)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7877cb91f1081754a1487c144d85dc0d2e2e7fc4 (7877cb91f108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=27e462c8fad4bf04ec4f81f8539ce6fa947ead3a (27e462c8fad4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=44c026a73be8038f03dbdeef028b642880cf1511 (44c026a73be8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2faac9a98f010cf5b342fa89ac489c4586364e6e (2faac9a98f01)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=925cf0457d7e62ce08878ffb789189ac08ca8677 (925cf0457d7e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4ec5183ec48656cec489c49f989c508b68b518e3 (4ec5183ec486)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7bf70dbb18820b37406fdfa2aaf14c2f5c71a11a (7bf70dbb1882)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e4cf7c25bae5c3b5089a3c23a897f450149caef2 (e4cf7c25bae5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9b93f5069fd95cea7915aab321fd74d2548ba75c (9b93f5069fd9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0d1409e4ff08aa4a9a254d3f723410db32aa7552 (0d1409e4ff08)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=0ba09b1733878afe838fe35c310715fda3d46428 (0ba09b173387)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=08ad43d554bacb9769c6a69d5f771f02f5ba411c (08ad43d554ba)