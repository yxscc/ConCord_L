# SYZBOT-f7c41a878676b72c - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in bch2_snapshot_tree_oldest_subvol

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=f7c41a878676b72c16a6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=39c3aad43f6f9bcddd660f5874dcd760e8c04a94 (bcachefs: Hold read lock in bch2_snapshot_tree_oldest_subvol())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4a39ac5b7d62679c07a3e3d12b0f6982377d8a7d (upstream)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n45 (fs/bcachefs/snapshot.h:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/super.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n1006 (fs/bcachefs/super.c:1006)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/srcu.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n151 (include/linux/srcu.h:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/srcu.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n250 (include/linux/srcu.h:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/btree_iter.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n3200 (fs/bcachefs/btree_iter.c:3200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/srcu.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n151 (include/linux/srcu.h:151)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/srcu.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n250 (include/linux/srcu.h:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/btree_iter.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n3200 (fs/bcachefs/btree_iter.c:3200)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n93 (lib/dump_stack.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n119 (lib/dump_stack.c:119)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/locking/lockdep.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n6724 (kernel/locking/lockdep.c:6724)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.h?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n45 (fs/bcachefs/snapshot.h:45)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n473 (fs/bcachefs/snapshot.c:473)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n714 (fs/bcachefs/snapshot.c:714)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n836 (fs/bcachefs/snapshot.c:836)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/snapshot.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n889 (fs/bcachefs/snapshot.c:889)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/recovery_passes.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n183 (fs/bcachefs/recovery_passes.c:183)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/recovery_passes.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n230 (fs/bcachefs/recovery_passes.c:230)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/recovery.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n859 (fs/bcachefs/recovery.c:859)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/super.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n1036 (fs/bcachefs/super.c:1036)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/fs.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n1956 (fs/bcachefs/fs.c:1956)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/super.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n1800 (fs/super.c:1800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n3507 (fs/namespace.c:3507)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n3847 (fs/namespace.c:3847)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n4055 (fs/namespace.c:4055)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/namespace.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n4032 (fs/namespace.c:4032)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n52 (arch/x86/entry/common.c:52)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=a430d95c5efa2b545d26a094eb5f624e36732af0#n83 (arch/x86/entry/common.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a430d95c5efa2b545d26a094eb5f624e36732af0 (a430d95c5efa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9 (3efc57369a0c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9 (3efc57369a0c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=3efc57369a0ce8f76bf0804f7e673982384e4ac9 (3efc57369a0c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ad46e8f95e931e113cb98253daf6d443ac244cde (ad46e8f95e93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ad46e8f95e931e113cb98253daf6d443ac244cde (ad46e8f95e93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=11a299a7933e03c83818b431e6a1c53ad387423d (11a299a7933e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=11a299a7933e03c83818b431e6a1c53ad387423d (11a299a7933e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=684a64bf32b6e488004e0ad7f0d7e922798f65b6 (684a64bf32b6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=684a64bf32b6e488004e0ad7f0d7e922798f65b6 (684a64bf32b6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=684a64bf32b6e488004e0ad7f0d7e922798f65b6 (684a64bf32b6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=18ba6034468e7949a9e2c2cf28e2e123b4fe7a50 (18ba6034468e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=de5cb0dcb74c294ec527eddfe5094acfdb21ff21 (de5cb0dcb74c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=de5cb0dcb74c294ec527eddfe5094acfdb21ff21 (de5cb0dcb74c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88264981f2082248e892a706b2c5004650faac54 (88264981f208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=88264981f2082248e892a706b2c5004650faac54 (88264981f208)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2004cef11ea072838f99bd95cefa5c8e45df0847 (2004cef11ea0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2004cef11ea072838f99bd95cefa5c8e45df0847 (2004cef11ea0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=a430d95c5efa2b545d26a094eb5f624e36732af0 (a430d95c5efa)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=196145c606d0f816fd3926483cb1ff87e09c2c0b (196145c606d0)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=196145c606d0f816fd3926483cb1ff87e09c2c0b (196145c606d0)