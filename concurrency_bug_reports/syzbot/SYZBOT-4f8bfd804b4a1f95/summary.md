# SYZBOT-4f8bfd804b4a1f95 - Syzbot Bug Report

## Title
KCSAN: data-race in sbitmap_queue_clear / sbitmap_queue_clear (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=4f8bfd804b4a1f95b8f6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9f8b93a7df4d8e1e8715fb2a45a893cffad9da0b (sbitmap: silence data race warning)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/sbitmap.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n606 (lib/sbitmap.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n507 (block/blk-mq.c:507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n541 (block/blk-mq.c:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n565 (block/blk-mq.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n574 (block/blk-mq.c:574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n541 (drivers/block/loop.c:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n584 (block/blk-mq.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n589 (block/blk-mq.c:589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n558 (kernel/softirq.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n920 (kernel/softirq.c:920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/smpboot.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n164 (kernel/smpboot.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n319 (kernel/kthread.c:319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/sbitmap.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n606 (lib/sbitmap.c:606)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n507 (block/blk-mq.c:507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n541 (block/blk-mq.c:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n565 (block/blk-mq.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n574 (block/blk-mq.c:574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/block/loop.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n541 (drivers/block/loop.c:541)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n584 (block/blk-mq.c:584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/block/blk-mq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n589 (block/blk-mq.c:589)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n558 (kernel/softirq.c:558)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/softirq.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n920 (kernel/softirq.c:920)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/smpboot.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n164 (kernel/smpboot.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=180eca540ae06246d594bdd8d8213426a259cc8c#n319 (kernel/kthread.c:319)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=180eca540ae06246d594bdd8d8213426a259cc8c (180eca540ae0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1fc596a56b334f4d593a2b49e5ff55af6aaa0816 (1fc596a56b33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d25f27432f80a800a3592db128254c8140bd71bf (d25f27432f80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2f111a6fd5b5297b4e92f53798ca086f7c7d33a4 (2f111a6fd5b5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d9abdee5fd5abffd0e763e52fbfa3116de167822 (d9abdee5fd5a)