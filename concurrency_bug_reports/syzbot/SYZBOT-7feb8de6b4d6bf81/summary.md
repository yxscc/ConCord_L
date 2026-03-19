# SYZBOT-7feb8de6b4d6bf81 - Syzbot Bug Report

## Title
possible deadlock in snd_seq_deliver_event

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=7feb8de6b4d6bf810cf098bef942cc387e79d0ad
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=1f20f9ff57ca23b9f5502fca85ce3977e8496cb1 (ALSA: seq: Fix nested rwsem annotation for lockdep splat)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n666 (sound/core/seq/seq_clientmgr.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n807 (sound/core/seq/seq_clientmgr.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n666 (sound/core/seq/seq_clientmgr.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n807 (sound/core/seq/seq_clientmgr.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n152 (sound/core/seq/oss/seq_oss.c:152)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n666 (sound/core/seq/seq_clientmgr.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n807 (sound/core/seq/seq_clientmgr.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n16 (lib/dump_stack.c:16)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/dump_stack.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n52 (lib/dump_stack.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n1797 (kernel/locking/lockdep.c:1797)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n1844 (kernel/locking/lockdep.c:1844)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n2453 (kernel/locking/lockdep.c:2453)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n3498 (kernel/locking/lockdep.c:3498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/lockdep.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n4002 (kernel/locking/lockdep.c:4002)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/locking/rwsem.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n23 (kernel/locking/rwsem.c:23)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n666 (sound/core/seq/seq_clientmgr.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n807 (sound/core/seq/seq_clientmgr.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n2309 (sound/core/seq/seq_clientmgr.c:2309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_dummy.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n104 (sound/core/seq/seq_dummy.c:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n621 (sound/core/seq/seq_clientmgr.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n676 (sound/core/seq/seq_clientmgr.c:676)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n807 (sound/core/seq/seq_clientmgr.c:807)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n2309 (sound/core/seq/seq_clientmgr.c:2309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_dummy.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n104 (sound/core/seq/seq_dummy.c:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n621 (sound/core/seq/seq_clientmgr.c:621)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n818 (sound/core/seq/seq_clientmgr.c:818)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/seq_clientmgr.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n2309 (sound/core/seq/seq_clientmgr.c:2309)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss_device.h?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n150 (sound/core/seq/oss/seq_oss_device.h:150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss_midi.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n481 (sound/core/seq/oss/seq_oss_midi.c:481)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss_synth.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n416 (sound/core/seq/oss/seq_oss_synth.c:416)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss_init.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n448 (sound/core/seq/oss/seq_oss_init.c:448)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss_init.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n425 (sound/core/seq/oss/seq_oss_init.c:425)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/sound/core/seq/oss/seq_oss.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n153 (sound/core/seq/oss/seq_oss.c:153)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n210 (fs/file_table.c:210)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/fs/file_table.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n244 (fs/file_table.c:244)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/task_work.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n112 (kernel/task_work.c:112)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/task_work.h?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n21 (include/linux/task_work.h:21)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n865 (kernel/exit.c:865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n968 (kernel/exit.c:968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n979 (kernel/exit.c:979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/exit.c?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e#n977 (kernel/exit.c:977)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=2bd6bf03f4c1c59381d62c61d03f6cc3fe71f66e (2bd6bf03f4c1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f183459b5144384e2669a3f757d36bacab108cf (1f183459b514)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=1f183459b5144384e2669a3f757d36bacab108cf (1f183459b514)