# Patch Context: SYZBOT-cb1fdea540b46f0c

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6f861765464f43a71462d52026fbddfc858239a5

### Commit Message
```
[PATCH] fs: Block writes to mounted block devices

Ask block layer to block writes to block devices mounted by filesystems.

Signed-off-by: Jan Kara <jack@suse.cz>
Link: https://lore.kernel.org/r/20231101174325.10596-5-jack@suse.cz
Reviewed-by: Christian Brauner <brauner@kernel.org>
Reviewed-by: Jens Axboe <axboe@kernel.dk>
Signed-off-by: Christian Brauner <brauner@kernel.org>
---
 include/linux/blkdev.h | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `include/linux/blkdev.h`

**Changed lines:**
```diff
-	(BLK_OPEN_READ | (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
+	(BLK_OPEN_READ | BLK_OPEN_RESTRICT_WRITES | \
+	 (((flags) & SB_RDONLY) ? 0 : BLK_OPEN_WRITE))
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=dfa449a58323de195773cf928d99db4130702bf7

### Commit Message
```
[PATCH] Add linux-next specific files for 20230915

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  368 ++++
 Next/Trees        |  370 ++++
 Next/merge.log    | 4547 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5286 insertions(+)
 create mode 100644 Next/SHA1s
 create mode 100644 Next/Trees
 create mode 100644 Next/merge.log
 create mode 100644 localversion-next
```

### File: `Next/SHA1s`

**Changed lines:**
```diff
+Name		SHA1
+----		----
+origin		9fdfb15a3dbf818e06be514f4abbfc071004cbe7
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	63f29827e9c267360170c9464f6e91bb06c640dc
+kbuild-current	552c5013f2bc648611395ea80df6250aa4fe28f6
+arc-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+arm-current	6995e2de6891c724bfeb2db33d7b87775f913ad1
+arm64-fixes	8bd795fedb8450ecbef18eeadbd23ed8fc7630f5
+arm-soc-fixes	3c78dbf251350fdf3a9dab3b9c3391fb89df208d
+davinci-current	06c2afb862f9da8dc5efa4b6076a0e48c3fbaaa5
+drivers-memory-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	010d358b9087748f403fd33c4cf34c27584871bf
+powerpc-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+s390-fixes	e5b7ca09e9aa4d483ab84c5f2ba88f0cc7c66540
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		9fdfb15a3dbf818e06be514f4abbfc071004cbe7
+bpf		6bd5bcb18f9467a655cf99c03ba5eeb64d896e41
+ipsec		3e4bc23926b83c3c67e5f61ae8571602754131a6
+netfilter	7153a404fb70d21097af3169354e1e5fda3fbb02
+ipvs		931abcdcad1024df0cdcd9d7d114c4d3a28bc09c
+wireless	6e48ebffc2db5419b3a51cfc509bde442252b356
+wpan		9a43827e876c9a071826cc81783aa2222b020f1d
+rdma-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+sound-current	72ca56664e483de991ae4afa623e54570f81ebde
+sound-asoc-fixes	fac58baf8fcfcd7481e8f6d60206ce2a47c1476c
+regmap-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+regulator-fixes	6223e073db78458f8846c380ccd224a7a73a3867
+spi-fixes	9855d60cfc720ff32355484c119acafd3c4dc806
+pci-current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+driver-core.current	fd6f7ad2fd4d53fa14f4fd190f9b05d043973892
+tty.current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+usb.current	f26a679ed799deef9e2934a6b60b8f38bdbf4921
+usb-serial-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+phy		0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+staging.current	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+iio-fixes	00be24c416e4844b7c2967ff1aadb57d9c85e50f
+counter-current	df8fdd01c98b99d04915c04f3a5ce73f55456b7c
+char-misc.current	98a15816636044f25be4644db2a3e09fad68aaf7
+soundwire-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+thunderbolt-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
+input-current	1ac731c529cd4d6adbce134754b51ff7d822b145
+crypto-current	ba22e81872c1232ea4ba421251d8109a5ed68c52
+vfio-fixes	4752354af71043e6fd72ef5490ed6da39e6cab4a
+kselftest-fixes	7e021da80f48582171029714f8a487347f29dddb
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	0bb80ecc33a8fb5a682236443c1e740d5c917d1d
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	Url
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+sparc		git	git://git.kernel.org/pub/scm/linux/kernel/git/davem/sparc.git#master
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#main
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/netfilter/nf.git#main
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#main
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+wpan		git	git://git.kernel.org/pub/scm/linux/kernel/git/wpan/wpan.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/pci/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 15 Sep 2023 08:15:24 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at aed8aee11130 Merge tag 'pmdomain-v6.6-rc1' of git://git.kernel.org/pub/scm/linux/kernel/git/ulfh/linux-pm
+Merging origin/master (9fdfb15a3dbf Merge tag 'net-6.6-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating aed8aee11130..9fdfb15a3dbf
+Fast-forward (no commit created; -m option ignored)
+ drivers/net/dsa/sja1105/sja1105.h                  |  2 +
+ drivers/net/dsa/sja1105/sja1105_dynamic_config.c   | 91 ++++++++++------------
+ drivers/net/dsa/sja1105/sja1105_main.c             | 69 +++++++++++-----
+ drivers/net/ethernet/adi/adin1110.c                |  2 +-
+ drivers/net/ethernet/broadcom/asp2/bcmasp.c        | 10 ++-
+ drivers/net/ethernet/broadcom/asp2/bcmasp.h        |  4 +-
+ .../net/ethernet/broadcom/asp2/bcmasp_ethtool.c    |  2 +-
+ drivers/net/ethernet/cadence/macb_main.c           |  5 +-
+ drivers/net/ethernet/intel/igb/igb_main.c          |  5 +-
+ drivers/net/ethernet/intel/ixgbe/ixgbe_ptp.c       | 28 +++----
+ drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c    |  5 ++
+ drivers/net/ethernet/marvell/octeontx2/nic/cn10k.c |  6 +-
+ drivers/net/ethernet/marvell/octeontx2/nic/cn10k.h |  2 +-
+ .../ethernet/marvell/octeontx2/nic/otx2_common.c   | 43 ++--------
+ .../ethernet/marvell/octeontx2/nic/otx2_common.h   |  3 +-
+ .../net/ethernet/marvell/octeontx2/nic/otx2_pf.c   |  7 +-
+ .../net/ethernet/marvell/octeontx2/nic/otx2_txrx.c | 30 +++++--
+ .../net/ethernet/marvell/octeontx2/nic/otx2_txrx.h |  4 +-
+ drivers/net/ethernet/mediatek/mtk_eth_soc.c        |  8 +-
+ drivers/net/ethernet/mediatek/mtk_ppe_offload.c    |  6 +-
+ drivers/net/ethernet/microchip/vcap/vcap_api.c     | 18 ++++-
+ drivers/net/ethernet/renesas/rswitch.c             | 20 ++++-
+ drivers/net/ethernet/renesas/rswitch.h             |  2 +
+ drivers/net/ethernet/stmicro/stmmac/stmmac_main.c  | 10 ++-
+ drivers/net/usb/r8152.c                            |  3 +
+ drivers/net/veth.c                                 |  2 +
+ include/net/ipv6.h                                 |  7 +-
+ net/hsr/hsr_forward.c                              |  1 +
+ net/ipv4/devinet.c                                 | 10 +--
+ net/ipv4/inet_hashtables.c                         | 52 +++++++------
+ net/kcm/kcmsock.c                                  | 13 ++--
+ net/smc/smc_core.c                                 |  2 +
+ net/smc/smc_stats.h                                |  3 +-
+ net/tls/tls_sw.c                                   |  4 +-
+ tools/testing/selftests/net/bind_bhash.sh          | 26 ++++---
+ tools/testing/selftests/net/bind_wildcard.c        | 68 +++++++++++++---
+ 36 files changed, 359 insertions(+), 214 deletions(-)
+Merging fixes/fixes (2dde18cd1d8f Linux 6.5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20230915
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3669558bdf354cd352be955ef2764cde6a9bf5ec

### Commit Message
```
[PATCH 01/10] btrfs: fix race between finishing block group creation
 and its item update

Commit 675dfe1223a6 ("btrfs: fix block group item corruption after
inserting new block group") fixed one race that resulted in not persisting
a block group's item when its "used" bytes field decreases to zero.
However there's another race that can happen in a much shorter time window
that results in the same problem. The following sequence of steps explains
how it can happen:

1) Task A creates a metadata block group X, its "used" and "commit_used"
   fields are initialized to 0;

2) Two extents are allocated from block group X, so its "used" field is
   updated to 32K, and its "commit_used" field remains as 0;

3) Transaction commit starts, by some task B, and it enters
   btrfs_start_dirty_block_groups(). There it tries to update the block
   group item for block group X, which currently has its "used" field with
   a value of 32K and its "commit_used" field with a value of 0. However
   that fails since the block group item was not yet inserted, so at
   update_block_group_item(), the btrfs_search_slot() call returns 1, and
   then we set 'ret' to -ENOENT. Before jumping to the label 'fail'...

4) The block group item is inserted by task A, when for example
   btrfs_create_pending_block_groups() is called when releasing its
   transaction handle. This results in insert_block_group_item() inserting
   the block group item in the extent tree (or block group tree), with a
   "used" field having a value of 32K and setting "commit_used", in struct
   btrfs_block_group, to the same value (32K);

5) Task B jumps to the 'fail' label and then resets the "commit_used"
   field to 0. At btrfs_start_dirty_block_groups(), because -ENOENT was
   returned from update_block_group_item(), we add the block group again
   to the list of dirty block groups, so that we will try again in the
   critical section of the transaction commit when calling
   btrfs_write_dirty_block_groups();

6) Later
```

### File: `fs/btrfs/block-group.c`

**Changed lines:**
```diff
-	/* We didn't update the block group item, need to revert @commit_used. */
-	if (ret < 0) {
+	/*
+	 * We didn't update the block group item, need to revert commit_used
+	 * unless the block group item didn't exist yet - this is to prevent a
+	 * race with a concurrent insertion of the block group item, with
+	 * insert_block_group_item(), that happened just after we attempted to
+	 * update. In that case we would reset commit_used to 0 just after the
+	 * insertion set it to a value greater than 0 - if the block group later
+	 * becomes with 0 used bytes, we would incorrectly skip its update.
+	 */
+	if (ret < 0 && ret != -ENOENT) {
```

### File: `fs/btrfs/ioctl.c`

**Changed lines:**
```diff
+			/*
+			 * We don't need the path anymore, so release it and
+			 * avoid deadlocks and lockdep warnings in case
+			 * btrfs_iget() needs to lookup the inode from its root
+			 * btree and lock the same leaf.
+			 */
+			btrfs_release_path(path);
-			btrfs_release_path(path);
```

### File: `fs/btrfs/disk-io.c`

**Changed lines:**
```diff
-		    cur->state < TRANS_STATE_COMMIT_START &&
+		    cur->state < TRANS_STATE_COMMIT_PREP &&
-	btrfs_state_lockdep_init_map(fs_info, btrfs_trans_commit_start,
-				     BTRFS_LOCKDEP_TRANS_COMMIT_START);
+	btrfs_state_lockdep_init_map(fs_info, btrfs_trans_commit_prep,
+				     BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
-		if (t->state >= TRANS_STATE_COMMIT_START) {
+		if (t->state >= TRANS_STATE_COMMIT_PREP) {
```

### File: `fs/btrfs/locking.h`

**Changed lines:**
```diff
-	BTRFS_LOCKDEP_TRANS_COMMIT_START,
+	BTRFS_LOCKDEP_TRANS_COMMIT_PREP,
```

### File: `fs/btrfs/transaction.c`

**Changed lines:**
```diff
- * Transaction N [[TRANS_STATE_COMMIT_START]]
+ * Transaction N [[TRANS_STATE_COMMIT_PREP]]
+ * |
+ * | If there are simultaneous calls to btrfs_commit_transaction() one will win
+ * | the race and the rest will wait for the winner to commit the transaction.
+ * |
+ * | The winner will wait for previous running transaction to completely finish
+ * | if there is one.
- * | Will wait for previous running transaction to completely finish if there
- * | is one
+ * Transaction N [[TRANS_STATE_COMMIT_START]]
- * | Then one of the following happes:
+ * | Then one of the following happens:
+	[TRANS_STATE_COMMIT_PREP]	= 0U,
-	btrfs_might_wait_for_state(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_START);
+	btrfs_might_wait_for_state(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
-	ASSERT(cur_trans->state >= TRANS_STATE_COMMIT_START);
+	ASSERT(cur_trans->state >= TRANS_STATE_COMMIT_PREP);
-	btrfs_trans_state_lockdep_acquire(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_START);
+	btrfs_trans_state_lockdep_acquire(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
-	if (cur_trans->state >= TRANS_STATE_COMMIT_START) {
+	if (cur_trans->state >= TRANS_STATE_COMMIT_PREP) {
-						  BTRFS_LOCKDEP_TRANS_COMMIT_START);
+						  BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
-	cur_trans->state = TRANS_STATE_COMMIT_START;
+	cur_trans->state = TRANS_STATE_COMMIT_PREP;
-	btrfs_trans_state_lockdep_release(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_START);
+	btrfs_trans_state_lockdep_release(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
-		} else {
-			spin_unlock(&fs_info->trans_lock);
+			spin_lock(&fs_info->trans_lock);
-		spin_unlock(&fs_info->trans_lock);
+			spin_unlock(&fs_info->trans_lock);
+	cur_trans->state = TRANS_STATE_COMMIT_START;
+	wake_up(&fs_info->transaction_blocked_wait);
+	spin_unlock(&fs_info->trans_lock);
+
-	btrfs_trans_state_lockdep_release(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_START);
+	btrfs_trans_state_lockdep_release(fs_info, BTRFS_LOCKDEP_TRANS_COMMIT_PREP);
```

### File: `fs/btrfs/transaction.h`

**Changed lines:**
```diff
+	TRANS_STATE_COMMIT_PREP,
```

### File: `fs/btrfs/delayed-inode.c`

**Changed lines:**
```diff
-			btrfs_release_delayed_node(curr_node);
-			curr_node = NULL;
+		/*
+		 * See the comment below about releasing path before releasing
+		 * node. If the commit of delayed items was successful the path
+		 * should always be released, but in case of an error, it may
+		 * point to locked extent buffers (a leaf at the very least).
+		 */
+		ASSERT(path->nodes[0] == NULL);
+	/*
+	 * Release the path to avoid a potential deadlock and lockdep splat when
+	 * releasing the delayed node, as that requires taking the delayed node's
+	 * mutex. If another task starts running delayed items before we take
+	 * the mutex, it will first lock the mutex and then it may try to lock
+	 * the same btree path (leaf).
+	 */
+	btrfs_free_path(path);
+
-	btrfs_free_path(path);
```

### File: `fs/btrfs/ordered-data.c`

**Changed lines:**
```diff
-		ASSERT(trans);
+		ASSERT(trans || BTRFS_FS_ERROR(fs_info));
```

### File: `fs/btrfs/disk-io.c`

**Changed lines:**
```diff
+	struct btrfs_subpage_info *spi = fs_info->subpage_info;
+
+	ASSERT(spi);
-	ASSERT(subpage->dirty_bitmap);
-	while (cur_bit < BTRFS_SUBPAGE_BITMAP_SIZE) {
+	for (cur_bit = spi->dirty_offset;
+	     cur_bit < spi->dirty_offset + spi->bitmap_nr_bits;
+	     cur_bit++) {
-		u16 tmp = (1 << cur_bit);
-		if (!(tmp & subpage->dirty_bitmap)) {
+		if (!test_bit(cur_bit, subpage->bitmaps)) {
-			cur_bit++;
-		cur_bit += (fs_info->nodesize >> fs_info->sectorsize_bits);
+		cur_bit += (fs_info->nodesize >> fs_info->sectorsize_bits) - 1;
```

### File: `fs/btrfs/delayed-inode.c`

**Changed lines:**
```diff
-			  "err add delayed dir index item(name: %.*s) into the insertion tree of the delayed node(root id: %llu, inode id: %llu, errno: %d)",
-			  name_len, name, delayed_node->root->root_key.objectid,
-			  delayed_node->inode_id, ret);
+"error adding delayed dir index item, name: %.*s, index: %llu, root: %llu, dir: %llu, dir->index_cnt: %llu, delayed_node->index_cnt: %llu, error: %d",
+			  name_len, name, index, btrfs_root_id(delayed_node->root),
+			  delayed_node->inode_id, dir->index_cnt,
+			  delayed_node->index_cnt, ret);
```

### File: `fs/btrfs/delayed-inode.c`

**Changed lines:**
```diff
-/* Will return 0 or -ENOMEM */
+static void btrfs_release_dir_index_item_space(struct btrfs_trans_handle *trans)
+{
+	struct btrfs_fs_info *fs_info = trans->fs_info;
+	const u64 bytes = btrfs_calc_insert_metadata_size(fs_info, 1);
+
+	if (test_bit(BTRFS_FS_LOG_RECOVERING, &fs_info->flags))
+		return;
+
+	/*
+	 * Adding the new dir index item does not require touching another
+	 * leaf, so we can release 1 unit of metadata that was previously
+	 * reserved when starting the transaction. This applies only to
+	 * the case where we had a transaction start and excludes the
+	 * transaction join case (when replaying log trees).
+	 */
+	trace_btrfs_space_reservation(fs_info, "transaction",
+				      trans->transid, bytes, 0);
+	btrfs_block_rsv_release(fs_info, trans->block_rsv, bytes, NULL);
+	ASSERT(trans->bytes_reserved >= bytes);
+	trans->bytes_reserved -= bytes;
+}
+
+/* Will return 0, -ENOMEM or -EEXIST (index number collision, unexpected). */
+	/*
+	 * First attempt to insert the delayed item. This is to make the error
+	 * handling path simpler in case we fail (-EEXIST). There's no risk of
+	 * any other task coming in and running the delayed item before we do
+	 * the metadata space reservation below, because we are holding the
+	 * delayed node's mutex and that mutex must also be locked before the
+	 * node's delayed items can be run.
+	 */
+	ret = __btrfs_add_delayed_item(delayed_node, delayed_item);
+	if (unlikely(ret)) {
+		btrfs_err(trans->fs_info,
+"error adding delayed dir index item, name: %.*s, index: %llu, root: %llu, dir: %llu, dir->index_cnt: %llu, delayed_node->index_cnt: %llu, error: %d",
+			  name_len, name, index, btrfs_root_id(delayed_node->root),
+			  delayed_node->inode_id, dir->index_cnt,
+			  delayed_node->index_cnt, ret);
+		btrfs_release_delayed_item(delayed_item);
+		btrfs_release_dir_index_item_space(trans);
+		mutex_unlock(&delayed_node->mutex);
+		goto release_node;
+	}
+
-			mutex_unlock(&delayed_node->mutex);
+			mutex_unlock(&delayed_node->mutex);
-	} else if (!test_bit(BTRFS_FS_LOG_RECOVERING, &fs_info->flags)) {
-		const u64 bytes = btrfs_calc_insert_metadata_size(fs_info, 1);
-
... (truncated)
```

### File: `fs/btrfs/delayed-inode.c`

**Changed lines:**
```diff
+	struct btrfs_delayed_node *delayed_node = delayed_item->delayed_node;
-	delayed_root = delayed_item->delayed_node->root->fs_info->delayed_root;
+	/* If it's in a rbtree, then we need to have delayed node locked. */
+	lockdep_assert_held(&delayed_node->mutex);
+
+	delayed_root = delayed_node->root->fs_info->delayed_root;
-		root = &delayed_item->delayed_node->ins_root;
+		root = &delayed_node->ins_root;
-		root = &delayed_item->delayed_node->del_root;
+		root = &delayed_node->del_root;
-	delayed_item->delayed_node->count--;
+	delayed_node->count--;
```

### File: `Documentation/filesystems/btrfs.rst`

**Changed lines:**
```diff
-  https://btrfs.wiki.kernel.org
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-W:	https://btrfs.wiki.kernel.org/
```

### File: `fs/btrfs/Kconfig`

**Changed lines:**
```diff
-	  http://btrfs.wiki.kernel.org.
+	  https://btrfs.readthedocs.io
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9fdfb15a3dbf818e06be514f4abbfc071004cbe7

### Commit Message
```
[PATCH 01/37] net: ipv4: fix one memleak in __inet_del_ifa()

I got the below warning when do fuzzing test:
unregister_netdevice: waiting for bond0 to become free. Usage count = 2

It can be repoduced via:

ip link add bond0 type bond
sysctl -w net.ipv4.conf.bond0.promote_secondaries=1
ip addr add 4.117.174.103/0 scope 0x40 dev bond0
ip addr add 192.168.100.111/255.255.255.254 scope 0 dev bond0
ip addr add 0.0.0.4/0 scope 0x40 secondary dev bond0
ip addr del 4.117.174.103/0 scope 0x40 dev bond0
ip link delete bond0 type bond

In this reproduction test case, an incorrect 'last_prim' is found in
__inet_del_ifa(), as a result, the secondary address(0.0.0.4/0 scope 0x40)
is lost. The memory of the secondary address is leaked and the reference of
in_device and net_device is leaked.

Fix this problem:
Look for 'last_prim' starting at location of the deleted IP and inserting
the promoted IP into the location of 'last_prim'.

Fixes: 0ff60a45678e ("[IPV4]: Fix secondary IP addresses after promotion")
Signed-off-by: Liu Jian <liujian56@huawei.com>
Signed-off-by: Julian Anastasov <ja@ssi.bg>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/ipv4/devinet.c | 10 +++++-----
 1 file changed, 5 insertions(+), 5 deletions(-)
```

### File: `net/ipv4/devinet.c`

**Changed lines:**
```diff
-	struct in_ifaddr *last_prim;
+	struct in_ifaddr __rcu **last_prim;
-	last_prim = rtnl_dereference(in_dev->ifa_list);
+	last_prim = ifap;
-				last_prim = ifa;
+				last_prim = &ifa->ifa_next;
-			last_sec = rtnl_dereference(last_prim->ifa_next);
+			last_sec = rtnl_dereference(*last_prim);
-			rcu_assign_pointer(last_prim->ifa_next, promote);
+			rcu_assign_pointer(*last_prim, promote);
```

### File: `tools/testing/selftests/net/bind_bhash.sh`

**Changed lines:**
```diff
-SAVED_NR_FILES=$(ulimit -n)
+readonly NETNS="ns-$(mktemp -u XXXXXX)"
+    ip netns add "${NETNS}"
+    ip -netns "${NETNS}" link add veth0 type veth peer name veth1
+    ip -netns "${NETNS}" link set lo up
+    ip -netns "${NETNS}" link set veth0 up
+    ip -netns "${NETNS}" link set veth1 up
+
-	ip addr add $addr_v6 nodad dev eth0
+        ip -netns "${NETNS}" addr add $addr_v6 nodad dev veth0
-	ip addr add $addr_v4 dev lo
+        ip -netns "${NETNS}" addr add $addr_v4 dev lo
-	ulimit -n $NR_FILES
-    if [[ "$use_v6" == true ]]; then
-	ip addr del $addr_v6 dev eth0
-    else
-	ip addr del $addr_v4/32 dev lo
-    fi
-    ulimit -n $SAVED_NR_FILES
+    ip netns del "${NETNS}"
-    ./bind_bhash $port "ipv6" $addr_v6
+    ip netns exec "${NETNS}" sh -c \
+        "ulimit -n ${NR_FILES};./bind_bhash ${port} ipv6 ${addr_v6}"
-    ./bind_bhash $port "ipv4" $addr_v4
+    ip netns exec "${NETNS}" sh -c \
+        "ulimit -n ${NR_FILES};./bind_bhash ${port} ipv4 ${addr_v4}"
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.c`

**Changed lines:**
```diff
+			of_node_put(intf_node);
```

### File: `drivers/net/ethernet/microchip/vcap/vcap_api.c`

**Changed lines:**
```diff
-			return ERR_PTR(-ENOMEM);
+			goto err;
-			return ERR_PTR(-ENOMEM);
+			goto err;
+
+err:
+	list_for_each_entry_safe(ckf, newckf, &duprule->data.keyfields, ctrl.list) {
+		list_del(&ckf->ctrl.list);
+		kfree(ckf);
+	}
+
+	list_for_each_entry_safe(caf, newcaf, &duprule->data.actionfields, ctrl.list) {
+		list_del(&caf->ctrl.list);
+		kfree(caf);
+	}
+
+	kfree(duprule);
+	return ERR_PTR(-ENOMEM);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/cn10k.c`

**Changed lines:**
```diff
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+	int cnt = cq->pool_ptrs;
-	int num_ptrs = 1;
+	int num_ptrs = 1;
+	return cnt - cq->pool_ptrs;
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/cn10k.h`

**Changed lines:**
```diff
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.c`

**Changed lines:**
```diff
-	if (unlikely(__otx2_alloc_rbuf(pfvf, cq->rbpool, dma))) {
-		struct refill_work *work;
-		struct delayed_work *dwork;
-
-		work = &pfvf->refill_wrk[cq->cq_idx];
-		dwork = &work->pool_refill_work;
-		/* Schedule a task if no other task is running */
-		if (!cq->refill_task_sched) {
-			cq->refill_task_sched = true;
-			schedule_delayed_work(dwork,
-					      msecs_to_jiffies(100));
-		}
+	if (unlikely(__otx2_alloc_rbuf(pfvf, cq->rbpool, dma)))
-	}
-	struct otx2_pool *rbpool;
-	int qidx, free_ptrs = 0;
-	dma_addr_t bufptr;
+	int qidx;
-	rbpool = cq->rbpool;
-	free_ptrs = cq->pool_ptrs;
-	while (cq->pool_ptrs) {
-		if (otx2_alloc_rbuf(pfvf, rbpool, &bufptr)) {
-			/* Schedule a WQ if we fails to free atleast half of the
-			 * pointers else enable napi for this RQ.
-			 */
-			if (!((free_ptrs - cq->pool_ptrs) > free_ptrs / 2)) {
-				struct delayed_work *dwork;
-
-				dwork = &wrk->pool_refill_work;
-				schedule_delayed_work(dwork,
-						      msecs_to_jiffies(100));
-			} else {
-				cq->refill_task_sched = false;
-			}
-			return;
-		}
-		pfvf->hw_ops->aura_freeptr(pfvf, qidx, bufptr + OTX2_HEAD_ROOM);
-		cq->pool_ptrs--;
-	}
+
+	local_bh_disable();
+	napi_schedule(wrk->napi);
+	local_bh_enable();
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_common.h`

**Changed lines:**
```diff
+	struct napi_struct *napi;
-	void	(*refill_pool_ptrs)(void *dev, struct otx2_cq_queue *cq);
+	int	(*refill_pool_ptrs)(void *dev, struct otx2_cq_queue *cq);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_pf.c`

**Changed lines:**
```diff
+	for (wrk = 0; wrk < pf->qset.cq_cnt; wrk++)
+		cancel_delayed_work_sync(&pf->refill_wrk[wrk].pool_refill_work);
+	devm_kfree(pf->dev, pf->refill_wrk);
+
-	for (wrk = 0; wrk < pf->qset.cq_cnt; wrk++)
-		cancel_delayed_work_sync(&pf->refill_wrk[wrk].pool_refill_work);
-	devm_kfree(pf->dev, pf->refill_wrk);
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_txrx.c`

**Changed lines:**
```diff
-void otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+int otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq)
+	int cnt = cq->pool_ptrs;
+
+	return cnt - cq->pool_ptrs;
+	int filled_cnt = -1;
-		pfvf->hw_ops->refill_pool_ptrs(pfvf, rx_cq);
+		filled_cnt = pfvf->hw_ops->refill_pool_ptrs(pfvf, rx_cq);
-		/* Re-enable interrupts */
-		otx2_write64(pfvf, NIX_LF_CINTX_ENA_W1S(cq_poll->cint_idx),
-			     BIT_ULL(0));
+		if (unlikely(!filled_cnt)) {
+			struct refill_work *work;
+			struct delayed_work *dwork;
+
+			work = &pfvf->refill_wrk[cq->cq_idx];
+			dwork = &work->pool_refill_work;
+			/* Schedule a task if no other task is running */
+			if (!cq->refill_task_sched) {
+				work->napi = napi;
+				cq->refill_task_sched = true;
+				schedule_delayed_work(dwork,
+						      msecs_to_jiffies(100));
+			}
+		} else {
+			/* Re-enable interrupts */
+			otx2_write64(pfvf,
+				     NIX_LF_CINTX_ENA_W1S(cq_poll->cint_idx),
+				     BIT_ULL(0));
+		}
```

### File: `drivers/net/ethernet/marvell/octeontx2/nic/otx2_txrx.h`

**Changed lines:**
```diff
-void otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
-void cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int otx2_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
+int cn10k_refill_pool_ptrs(void *dev, struct otx2_cq_queue *cq);
```

### File: `net/smc/smc_stats.h`

**Changed lines:**
```diff
-	bool is_v2 = (i->smcd_version & SMC_V2); \
+	u8 version = is_smcd ? i->smcd_version : i->smcr_version; \
+	bool is_v2 = (version & SMC_V2); \
```

### File: `net/smc/smc_core.c`

**Changed lines:**
```diff
+	spin_lock_bh(&smc_lgr_list.lock);
+	spin_unlock_bh(&smc_lgr_list.lock);
```

### File: `drivers/net/ethernet/stmicro/stmmac/stmmac_main.c`

**Changed lines:**
```diff
-		hrtimer_start(&tx_q->txtimer,
-			      STMMAC_COAL_TIMER(priv->tx_coal_timer[queue]),
-			      HRTIMER_MODE_REL);
+		stmmac_tx_timer_arm(priv, queue);
+	u32 tx_coal_timer = priv->tx_coal_timer[queue];
+
+	if (!tx_coal_timer)
+		return;
-		      STMMAC_COAL_TIMER(priv->tx_coal_timer[queue]),
+		      STMMAC_COAL_TIMER(tx_coal_timer),
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.c`

**Changed lines:**
```diff
-void bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
-				   u32 *rule_cnt)
+int bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
+				  u32 *rule_cnt)
+		if (j == *rule_cnt)
+			return -EMSGSIZE;
+
+
+	return 0;
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp.h`

**Changed lines:**
```diff
-void bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
-				   u32 *rule_cnt);
+int bcmasp_netfilt_get_all_active(struct bcmasp_intf *intf, u32 *rule_locs,
+				  u32 *rule_cnt);
```

### File: `drivers/net/ethernet/broadcom/asp2/bcmasp_ethtool.c`

**Changed lines:**
```diff
-		bcmasp_netfilt_get_all_active(intf, rule_locs, &cmd->rule_cnt);
+		err = bcmasp_netfilt_get_all_active(intf, rule_locs, &cmd->rule_cnt);
```

### File: `drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c`

**Changed lines:**
```diff
+			if (loc == info->rule_cnt) {
+				ret = -EMSGSIZE;
+				break;
+			}
+
```

### File: `drivers/net/ethernet/mediatek/mtk_eth_soc.c`

**Changed lines:**
```diff
+		if (cnt == cmd->rule_cnt)
+			return -EMSGSIZE;
+
```

### File: `net/hsr/hsr_forward.c`

**Changed lines:**
```diff
+		return -EINVAL;
```

### File: `drivers/net/ethernet/adi/adin1110.c`

**Changed lines:**
```diff
-	port_rules = adin1110_port_rules(port_priv, false, true);
+	port_rules = adin1110_port_rules(other_port, false, true);
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
-		/* We need to hide the FDB entry for unknown multicast */
-		if (l2_lookup.macaddr == SJA1105_UNKNOWN_MULTICAST &&
-		    l2_lookup.mask_macaddr == SJA1105_UNKNOWN_MULTICAST)
-			continue;
-
+		/* Hardware FDB is shared for fdb and mdb, "bridge fdb show"
+		 * only wants to see unicast
+		 */
+		if (is_multicast_ether_addr(macaddr))
+			continue;
+
-ETIMEDOUT, because it just looks at the read_poll_timeout() return code.
```

### File: `drivers/net/dsa/sja1105/sja1105_dynamic_config.c`

**Changed lines:**
```diff
-	int rc;
-
-	return read_poll_timeout(sja1105_dynamic_config_poll_valid,
-				 rc, rc != -EAGAIN,
-				 SJA1105_DYNAMIC_CONFIG_SLEEP_US,
-				 SJA1105_DYNAMIC_CONFIG_TIMEOUT_US,
-				 false, priv, cmd, ops);
+	int err, rc;
+
+	err = read_poll_timeout(sja1105_dynamic_config_poll_valid,
+				rc, rc != -EAGAIN,
+				SJA1105_DYNAMIC_CONFIG_SLEEP_US,
+				SJA1105_DYNAMIC_CONFIG_TIMEOUT_US,
+				false, priv, cmd, ops);
+	return err < 0 ? err : rc;
```

### File: `drivers/net/dsa/sja1105/sja1105_dynamic_config.c`

**Changed lines:**
```diff
-				  struct sja1105_dyn_cmd *cmd,
-				  const struct sja1105_dynamic_table_ops *ops)
+				  const struct sja1105_dynamic_table_ops *ops,
+				  void *entry, bool check_valident,
+				  bool check_errors)
+	struct sja1105_dyn_cmd cmd = {};
-	/* We don't _need_ to read the full entry, just the command area which
-	 * is a fixed SJA1105_SIZE_DYN_CMD. But our cmd_packing() API expects a
-	 * buffer that contains the full entry too. Additionally, our API
-	 * doesn't really know how many bytes into the buffer does the command
-	 * area really begin. So just read back the whole entry.
-	 */
+	/* Read back the whole entry + command structure. */
-	memset(cmd, 0, sizeof(*cmd));
-	ops->cmd_packing(packed_buf, cmd, UNPACK);
+	ops->cmd_packing(packed_buf, &cmd, UNPACK);
-	return cmd->valid ? -EAGAIN : 0;
+	if (cmd.valid)
+		return -EAGAIN;
+
+	if (check_valident && !cmd.valident && !(ops->access & OP_VALID_ANYWAY))
+		return -ENOENT;
+
+	if (check_errors && cmd.errors)
+		return -EINVAL;
+
+	/* Don't dereference possibly NULL pointer - maybe caller
+	 * only wanted to see whether the entry existed or not.
+	 */
+	if (entry)
+		ops->entry_packing(packed_buf, entry, UNPACK);
+
+	return 0;
-				     struct sja1105_dyn_cmd *cmd,
-				     const struct sja1105_dynamic_table_ops *ops)
+				     const struct sja1105_dynamic_table_ops *ops,
+				     void *entry, bool check_valident,
+				     bool check_errors)
-				false, priv, cmd, ops);
+				false, priv, ops, entry, check_valident,
+				check_errors);
-	if (rc < 0) {
-		mutex_unlock(&priv->dynamic_config_lock);
-		return rc;
-	}
-
-	rc = sja1105_dynamic_config_wait_complete(priv, &cmd, ops);
-	mutex_unlock(&priv->dynamic_config_lock);
-		return rc;
+		goto out;
... (truncated)
```

### File: `drivers/net/dsa/sja1105/sja1105.h`

**Changed lines:**
```diff
+	/* Serializes accesses to the FDB */
+	struct mutex fdb_lock;
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
+	int rc;
-	return priv->info->fdb_add_cmd(ds, port, addr, vid);
+	mutex_lock(&priv->fdb_lock);
+	rc = priv->info->fdb_add_cmd(ds, port, addr, vid);
+	mutex_unlock(&priv->fdb_lock);
+
+	return rc;
-static int sja1105_fdb_del(struct dsa_switch *ds, int port,
-			   const unsigned char *addr, u16 vid,
-			   struct dsa_db db)
+static int __sja1105_fdb_del(struct dsa_switch *ds, int port,
+			     const unsigned char *addr, u16 vid,
+			     struct dsa_db db)
+static int sja1105_fdb_del(struct dsa_switch *ds, int port,
+			   const unsigned char *addr, u16 vid,
+			   struct dsa_db db)
+{
+	struct sja1105_private *priv = ds->priv;
+	int rc;
+
+	mutex_lock(&priv->fdb_lock);
+	rc = __sja1105_fdb_del(ds, port, addr, vid, db);
+	mutex_unlock(&priv->fdb_lock);
+
+	return rc;
+}
+
+	mutex_lock(&priv->fdb_lock);
+
-			return;
+			break;
-		rc = sja1105_fdb_del(ds, port, macaddr, l2_lookup.vlanid, db);
+		rc = __sja1105_fdb_del(ds, port, macaddr, l2_lookup.vlanid, db);
-			return;
+			break;
+
+	mutex_unlock(&priv->fdb_lock);
-	int match;
+	int match, rc;
+
+	mutex_lock(&priv->fdb_lock);
-		return -ENOSPC;
+		rc = -ENOSPC;
+		goto out;
-	return sja1105_dynamic_config_write(priv, BLK_IDX_L2_LOOKUP,
-					    l2_lookup[match].index,
-					    &l2_lookup[match],
-					    true);
+	rc = sja1105_dynamic_config_write(priv, BLK_IDX_L2_LOOKUP,
+					  l2_lookup[match].index,
... (truncated)
```

### File: `drivers/net/dsa/sja1105/sja1105_main.c`

**Changed lines:**
```diff
+	mutex_lock(&priv->fdb_lock);
+	mutex_unlock(&priv->fdb_lock);
```

### File: `drivers/net/usb/r8152.c`

**Changed lines:**
```diff
+	if (!budget)
+		return 0;
+
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
+	else if (copied)
+		kcm_tx_msg(head)->last_skb = skb;
```

### File: `drivers/net/ethernet/mediatek/mtk_eth_soc.c`

**Changed lines:**
```diff
+	dma_addr_t dma_addr = DMA_MAPPING_ERROR;
-		dma_addr_t dma_addr;
-		if (MTK_HAS_CAPS(eth->soc->caps, MTK_36BIT_DMA))
+		if (MTK_HAS_CAPS(eth->soc->caps, MTK_36BIT_DMA) &&
+		    likely(dma_addr != DMA_MAPPING_ERROR))
```

### File: `drivers/net/ethernet/mediatek/mtk_ppe_offload.c`

**Changed lines:**
```diff
-		pse_port = 1;
+		pse_port = PSE_GDM1_PORT;
-		pse_port = 2;
+		pse_port = PSE_GDM2_PORT;
+	else if (dev == eth->netdev[2])
+		pse_port = PSE_GDM3_PORT;
-EINPROGRESS and sk->sk_err is set to EBADMSG due to rec_seq overflow,
```

### File: `net/tls/tls_sw.c`

**Changed lines:**
```diff
-		if (err && sk->sk_err == EBADMSG) {
+		if (err && err != -EINPROGRESS && sk->sk_err == EBADMSG) {
-		if (err && sk->sk_err == EBADMSG) {
+		if (err && err != -EINPROGRESS && sk->sk_err == EBADMSG) {
```

### File: `drivers/net/ethernet/cadence/macb_main.c`

**Changed lines:**
```diff
-		macb_set_tx_clk(bp, speed);
-
+	if (!(bp->caps & MACB_CAPS_MACB_IS_EMAC))
+		macb_set_tx_clk(bp, speed);
+
```

### File: `drivers/net/veth.c`

**Changed lines:**
```diff
+	veth_set_xdp_features(dev);
+
```

### File: `include/net/ipv6.h`

**Changed lines:**
```diff
-static inline int ip6_sock_set_addr_preferences(struct sock *sk, bool val)
+static inline int ip6_sock_set_addr_preferences(struct sock *sk, int val)
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
+	if (!net_eq(ib2_net(tb), net) || tb->port != port ||
+	    tb->l3mdev != l3mdev)
+		return false;
+
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev &&
-			ipv6_addr_equal(&tb->v6_rcv_saddr, &sk->sk_v6_rcv_saddr);
-	else
+		return ipv6_addr_equal(&tb->v6_rcv_saddr, &sk->sk_v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev && tb->rcv_saddr == sk->sk_rcv_saddr;
+	return tb->rcv_saddr == sk->sk_rcv_saddr;
+	if (!net_eq(ib2_net(tb), net) || tb->port != port ||
+	    tb->l3mdev != l3mdev)
+		return false;
+
-			return net_eq(ib2_net(tb), net) && tb->port == port &&
-				tb->l3mdev == l3mdev &&
-				ipv6_addr_any(&tb->v6_rcv_saddr);
+			return ipv6_addr_any(&tb->v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev &&
-			ipv6_addr_any(&tb->v6_rcv_saddr);
-	else
+		return ipv6_addr_any(&tb->v6_rcv_saddr);
-		return net_eq(ib2_net(tb), net) && tb->port == port &&
-			tb->l3mdev == l3mdev && tb->rcv_saddr == 0;
+	return tb->rcv_saddr == 0;
```

### File: `include/net/ipv6.h`

**Changed lines:**
```diff
+static inline bool ipv6_addr_v4mapped_any(const struct in6_addr *a)
+{
+	return ipv6_addr_v4mapped(a) && ipv4_is_zeronet(a->s6_addr32[3]);
+}
+
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
-			return ipv6_addr_any(&tb->v6_rcv_saddr);
+			return ipv6_addr_any(&tb->v6_rcv_saddr) ||
+				ipv6_addr_v4mapped_any(&tb->v6_rcv_saddr);
```

### File: `net/ipv4/inet_hashtables.c`

**Changed lines:**
```diff
-	if (sk->sk_family != tb->family)
+	if (sk->sk_family != tb->family) {
+		if (sk->sk_family == AF_INET)
+			return ipv6_addr_v4mapped(&tb->v6_rcv_saddr) &&
+				tb->v6_rcv_saddr.s6_addr32[3] == sk->sk_rcv_saddr;
+
+	}
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
-		     (struct sockaddr *)&self->addr4, sizeof(self->addr6),
+		     (struct sockaddr *)&self->addr4, sizeof(self->addr4),
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
-	int expected_errno;
+	int expected_errno;
+	.expected_errno = EADDRINUSE,
+	.expected_errno = 0,
+	.expected_errno = EADDRINUSE,
+	.expected_errno = 0,
-
-	if (variant->addr6_const == &in6addr_any)
-		self->expected_errno = EADDRINUSE;
-	else
-		self->expected_errno = 0;
+		  int expected_errno,
-	if (self->expected_errno) {
+	if (expected_errno) {
-		ASSERT_EQ(errno, self->expected_errno);
+		ASSERT_EQ(errno, expected_errno);
-	bind_sockets(_metadata, self,
+	bind_sockets(_metadata, self, variant->expected_errno,
-	bind_sockets(_metadata, self,
+	bind_sockets(_metadata, self, variant->expected_errno,
```

### File: `tools/testing/selftests/net/bind_wildcard.c`

**Changed lines:**
```diff
+struct in6_addr in6addr_v4mapped_any = {
+	.s6_addr = {
+		0, 0, 0, 0,
+		0, 0, 0, 0,
+		0, 0, 255, 255,
+		0, 0, 0, 0
+	}
+};
+
+struct in6_addr in6addr_v4mapped_loopback = {
+	.s6_addr = {
+		0, 0, 0, 0,
+		0, 0, 0, 0,
+		0, 0, 255, 255,
+		127, 0, 0, 1
+	}
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_any_v6_v4mapped_any)
+{
+	.addr4_const = INADDR_ANY,
+	.addr6_const = &in6addr_v4mapped_any,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_any_v6_v4mapped_local)
+{
+	.addr4_const = INADDR_ANY,
+	.addr6_const = &in6addr_v4mapped_loopback,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_local_v6_v4mapped_any)
+{
+	.addr4_const = INADDR_LOOPBACK,
+	.addr6_const = &in6addr_v4mapped_any,
+	.expected_errno = EADDRINUSE,
+};
+
+FIXTURE_VARIANT_ADD(bind_wildcard, v4_local_v6_v4mapped_local)
+{
+	.addr4_const = INADDR_LOOPBACK,
+	.addr6_const = &in6addr_v4mapped_loopback,
+	.expected_errno = EADDRINUSE,
+};
+
```

### File: `drivers/net/ethernet/intel/ixgbe/ixgbe_ptp.c`

**Changed lines:**
```diff
+	u32 aflags = adapter->flags;
-		adapter->flags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
+		aflags |= (IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
+			   IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-			adapter->flags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
+			aflags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
-		adapter->flags &= ~(IXGBE_FLAG_RX_HWTSTAMP_ENABLED |
-				    IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER);
-		adapter->flags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
-		adapter->flags &= ~IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER;
+		aflags |= IXGBE_FLAG_RX_HWTSTAMP_ENABLED;
+		aflags &= ~IXGBE_FLAG_RX_HWTSTAMP_IN_REGISTER;
+	/* configure adapter flags only when HW is actually configured */
+	adapter->flags = aflags;
+
```

### File: `drivers/net/ethernet/intel/igb/igb_main.c`

**Changed lines:**
```diff
-	if (!old_vfs)
+	if (!old_vfs) {
+		if (err)
+			goto err_out;
+	}
```

### File: `drivers/net/ethernet/renesas/rswitch.c`

**Changed lines:**
```diff
-	napi_complete(napi);
-
-	rswitch_enadis_data_irq(priv, rdev->tx_queue->index, true);
-	rswitch_enadis_data_irq(priv, rdev->rx_queue->index, true);
+	if (napi_complete_done(napi, budget - quota)) {
+		rswitch_enadis_data_irq(priv, rdev->tx_queue->index, true);
+		rswitch_enadis_data_irq(priv, rdev->rx_queue->index, true);
+	}
```

### File: `drivers/net/ethernet/renesas/rswitch.c`

**Changed lines:**
```diff
+	unsigned long flags;
+		spin_lock_irqsave(&priv->lock, flags);
+		spin_unlock_irqrestore(&priv->lock, flags);
+		spin_lock(&rdev->priv->lock);
+		spin_unlock(&rdev->priv->lock);
+	unsigned long flags;
+	spin_lock_irqsave(&rdev->priv->lock, flags);
+	spin_unlock_irqrestore(&rdev->priv->lock, flags);
+	unsigned long flags;
+	spin_lock_irqsave(&rdev->priv->lock, flags);
+	spin_unlock_irqrestore(&rdev->priv->lock, flags);
+	spin_lock_init(&priv->lock);
```

### File: `drivers/net/ethernet/renesas/rswitch.h`

**Changed lines:**
```diff
+	spinlock_t lock;	/* lock interrupt registers' control */
+
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
-	if (copied && sock->type == SOCK_SEQPACKET) {
+	if (sock->type == SOCK_SEQPACKET) {
-		goto partial_message;
-	}
-
-	if (head != kcm->seq_skb)
+		if (copied)
+			goto partial_message;
+		if (head != kcm->seq_skb)
+			kfree_skb(head);
+	} else {
-	else if (copied)
-		kcm_tx_msg(head)->last_skb = skb;
+		kcm->seq_skb = NULL;
+	}
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=2c3b09aac00d7835023bbc4473ee06696be64fa8

### Commit Message
```
[PATCH] Add linux-next specific files for 20240214

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  371 ++
 Next/Trees        |  373 ++
 Next/merge.log    | 9274 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10019 insertions(+)
 create mode 100644 Next/SHA1s
 create mode 100644 Next/Trees
 create mode 100644 Next/merge.log
 create mode 100644 localversion-next
```

### File: `Next/SHA1s`

**Changed lines:**
```diff
+Name		SHA1
+----		----
+origin		7e90b5c295ec1e47c8ad865429f046970c549a66
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	9180e3231cb6b0db9a9918ae85cc5314f3855bee
+kbuild-current	41b9fb381a486360b2daaec0c7480f8e3ff72bc7
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	50572064ec7109b00eef8880e905f55861c8b3de
+arm-soc-fixes	1b5af823d703ee183ffdde188aaf584ab93eea19
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sophgo-fixes	41bccc98fb7931d63d03f326a746ac4d429c1dd3
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	1c57b9f63ab34f01b8c73731cc0efacb5a9a2f16
+s390-fixes	124468af7e769a52d27c3290007ac6e2ba346ccd
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		1e41f11f08bcc38609d83a8b35fa15bf148f7144
+bpf		11f522256e9043b0fcd2f994278645d3e201d20c
+ipsec		983a73da1f996faee9997149eb05b12fa7bd8cbf
+netfilter	5a8cdf6fd860ac5e6d08d72edbcecee049a7fec4
+ipvs		5a8cdf6fd860ac5e6d08d72edbcecee049a7fec4
+wireless	b7198383ef2debe748118996f627452281cf27d7
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	fdfa083549de5d50ebf7f6811f33757781e838c0
+sound-current	24b6332c2d4ff08fb7601ac8f751a5ba51e0ebd3
+sound-asoc-fixes	9dbe95e28ff1473837a2838d621c75d365a13822
+regmap-fixes	2f0dbb24f78a333433a2b875c0b76bf55c119cd4
+regulator-fixes	46d5baf046abeffcb3754321fbc2551027fe7de9
+spi-fixes	269e31aecdd0b70f53a05def79480f15cbcc0fd6
+pci-current	41044d5360685e78a869d40a168491a70cdb7e73
+driver-core.current	3ca8fbabcceb8bfe44f7f50640092fd8f1de375c
+tty.current	7be50f2e8f20fc2299069b28dea59a28e3abe20a
+usb.current	7d708c145b2631941b8b0b4a740dc2990818c39c
+usb-serial-fixes	54be6c6c5ae8e0d93a6c4641cb7528eb0b6ba478
+phy		734550d60cdf634299f0eac7f7fe15763ed990bb
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	78367c32bebfe833cd30c855755d863a4ff3fdee
+counter-current	6613476e225e090cc9aad49be7fa504e290dd33d
+char-misc.current	51c161008e0429eb40f78eff703bc5b8bfd572db
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	ec4d82f855ce332de26fe080892483de98cc1a19
+input-current	4255447ad34c5c3785fcdcf76cfa0271d6e5ed39
+crypto-current	c0ec2a712daf133d9996a8a1b7ee2d4996080363
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b54761f6e9773350c0d1fb8e1e5aacaba7769d0f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	9ba17defd9edd87970b701085402bc8ecc3a11d4
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	Url
+----		----	---
+origin		git	git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		git	git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git#fixes
+mm-hotfixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+kbuild-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git#fixes
+arc-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git#for-curr
+arm-current	git	git://git.armlinux.org.uk/~rmk/linux-arm.git#fixes
+arm64-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux#for-next/fixes
+arm-soc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc.git#arm/fixes
+davinci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/brgl/linux.git#davinci/for-current
+drivers-memory-fixes	git	https://git.kernel.org/pub/scm/linux/kernel/git/krzk/linux-mem-ctrl.git#fixes
+sophgo-fixes	git	https://github.com/sophgo/linux.git#fixes
+tee-fixes	git	https://git.linaro.org/people/jens.wiklander/linux-tee.git#fixes
+m68k-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/geert/linux-m68k.git#for-linus
+powerpc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/powerpc/linux.git#fixes
+s390-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/s390/linux.git#fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#main
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/netfilter/nf.git#main
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#main
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+wpan		git	git://git.kernel.org/pub/scm/linux/kernel/git/wpan/wpan.git#master
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/pci/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-serial-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/johan/usb-serial.git#usb-linus
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+counter-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/wbg/counter.git#counter-current
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 14 Feb 2024 08:32:23 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  73% (4445/6045)
+HEAD is now at 716f4aaa7b48 Merge tag 'vfs-6.8-rc5.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs
+Merging origin/master (7e90b5c295ec Merge tag 'trace-tools-v6.8-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/trace/linux-trace)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 716f4aaa7b48..7e90b5c295ec
+Fast-forward (no commit created; -m option ignored)
+ Documentation/sphinx/kernel_feat.py    |  2 +-
+ tools/tracing/rtla/Makefile            |  7 ++++++-
+ tools/tracing/rtla/src/osnoise_hist.c  |  9 ++++++---
+ tools/tracing/rtla/src/osnoise_top.c   |  6 +++++-
+ tools/tracing/rtla/src/timerlat_hist.c |  9 ++++++---
+ tools/tracing/rtla/src/timerlat_top.c  |  6 +++++-
+ tools/tracing/rtla/src/utils.c         | 14 ++++----------
+ tools/tracing/rtla/src/utils.h         |  2 ++
+ tools/verification/rv/Makefile         |  7 ++++++-
+ tools/verification/rv/src/in_kernel.c  |  2 +-
+ 10 files changed, 42 insertions(+), 22 deletions(-)
+Merging fixes/fixes (2dde18cd1d8f Linux 6.5)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (9180e3231cb6 mm/memblock: add MEMBLOCK_RSRV_NOINIT into flagname[] array)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ include/linux/swap.h                         |  5 +++++
+ lib/Kconfig.debug                            |  1 +
+ mm/damon/core.c                              | 15 +++++++++++----
+ mm/memblock.c                                |  1 +
+ mm/memory.c                                  | 15 +++++++++++++++
+ mm/swap.h                                    |  5 +++++
+ mm/swap_state.c                              | 10 ++++++----
+ mm/swapfile.c                                | 13 +++++++++++++
+ mm/zswap.c                                   | 13 ++++++++-----
+ tools/testing/selftests/mm/uffd-unit-tests.c |  6 ++++++
+ 10 files changed, 71 insertions(+), 13 deletions(-)
+Merging kbuild-current/fixes (41b9fb381a48 Merge tag 'net-6.8-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (861deac3b092 Linux 6.7-rc7)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Already up to date.
+Merging arm-current/fixes (f54e8634d136 ARM: 9330/1: davinci: also select PINCTRL)
+$ git merge -m Merge branch 'fixes' of git://git.armlinux.org.uk/~rmk/linux-arm.git arm-current/fixes
+Already up to date.
+Merging arm64-fixes/for-next/fixes (50572064ec71 perf/arm-cmn: Workaround AmpereOneX errata AC04_MESH_1 (incorrect child count))
+$ git merge -m Merge branch 'for-next/fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux arm64-fixes/for-next/fixes
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240214
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=aed8aee11130a954356200afa3f1b8753e8a9482

### Commit Message
```
[PATCH] pmdomain: Rename the genpd subsystem to pmdomain

It has been pointed out that naming a subsystem "genpd" isn't very
self-explanatory and the acronym itself that means Generic PM Domain, is
known only by a limited group of people.

In a way to improve the situation, let's rename the subsystem to pmdomain,
which ideally should indicate that this is about so called Power Domains or
"PM domains" as we often also use within the Linux Kernel terminology.

Suggested-by: Rafael J. Wysocki <rafael@kernel.org>
Signed-off-by: Ulf Hansson <ulf.hansson@linaro.org>
Reviewed-by: Linus Walleij <linus.walleij@linaro.org>
Acked-by: Arnd Bergmann <arnd@arndb.de>
Acked-by: Heiko Stuebner <heiko@sntech.de>
Acked-by: Rafael J. Wysocki <rafael@kernel.org>
Acked-by: Geert Uytterhoeven <geert+renesas@glider.be>
Link: https://lore.kernel.org/r/20230912221127.487327-1-ulf.hansson@linaro.org
---
 MAINTAINERS                                   | 22 +++++++++----------
 drivers/Makefile                              |  2 +-
 drivers/{genpd => pmdomain}/Makefile          |  0
 drivers/{genpd => pmdomain}/actions/Makefile  |  0
 .../actions/owl-sps-helper.c                  |  0
 drivers/{genpd => pmdomain}/actions/owl-sps.c |  0
 drivers/{genpd => pmdomain}/amlogic/Makefile  |  0
 .../amlogic/meson-ee-pwrc.c                   |  0
 .../amlogic/meson-gx-pwrc-vpu.c               |  0
 .../amlogic/meson-secure-pwrc.c               |  0
 drivers/{genpd => pmdomain}/apple/Makefile    |  0
 .../{genpd => pmdomain}/apple/pmgr-pwrstate.c |  0
 drivers/{genpd => pmdomain}/bcm/Makefile      |  0
 drivers/{genpd => pmdomain}/bcm/bcm-pmb.c     |  0
 .../{genpd => pmdomain}/bcm/bcm2835-power.c   |  0
 .../{genpd => pmdomain}/bcm/bcm63xx-power.c   |  0
 .../bcm/raspberrypi-power.c                   |  0
 drivers/{genpd => pmdomain}/imx/Makefile      |  0
 drivers/{genpd => pmdomain}/imx/gpc.c         |  0
 drivers/{genpd => pmdomain}/imx/gpcv2.c       |  0
 .../{genpd => pmdomain}/imx/imx8m-blk-ctrl.c  
```

### File: `MAINTAINERS`

**Changed lines:**
```diff
-F:	drivers/genpd/amlogic/
+F:	drivers/pmdomain/amlogic/
-F:	drivers/genpd/apple/
+F:	drivers/pmdomain/apple/
-F:	drivers/genpd/st/ste-ux500-pm-domain.c
+F:	drivers/pmdomain/st/ste-ux500-pm-domain.c
-F:	drivers/genpd/renesas/
+F:	drivers/pmdomain/renesas/
-F:	drivers/genpd/bcm/bcm63xx-power.c
+F:	drivers/pmdomain/bcm/bcm63xx-power.c
-F:	drivers/genpd/bcm/bcm-pmb.c
+F:	drivers/pmdomain/bcm/bcm-pmb.c
-F:	drivers/genpd/
+F:	drivers/pmdomain/
-F:	drivers/genpd/qcom/cpr.c
+F:	drivers/pmdomain/qcom/cpr.c
-F:	drivers/genpd/starfive/jh71xx-pmu.c
+F:	drivers/pmdomain/starfive/jh71xx-pmu.c
-F:	drivers/genpd/ti/ti_sci_pm_domains.c
+F:	drivers/pmdomain/ti/ti_sci_pm_domains.c
-F:	drivers/genpd/ti/omap_prm.c
+F:	drivers/pmdomain/ti/omap_prm.c
```

### File: `drivers/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_PM_GENERIC_DOMAINS)	+= genpd/
+obj-$(CONFIG_PM_GENERIC_DOMAINS)	+= pmdomain/
```

### File: `drivers/pmdomain/Makefile`

### File: `drivers/pmdomain/actions/Makefile`

### File: `drivers/pmdomain/actions/owl-sps-helper.c`

### File: `drivers/pmdomain/actions/owl-sps.c`

### File: `drivers/pmdomain/amlogic/Makefile`

### File: `drivers/pmdomain/amlogic/meson-ee-pwrc.c`

### File: `drivers/pmdomain/amlogic/meson-gx-pwrc-vpu.c`

### File: `drivers/pmdomain/amlogic/meson-secure-pwrc.c`

### File: `drivers/pmdomain/apple/Makefile`

### File: `drivers/pmdomain/apple/pmgr-pwrstate.c`

### File: `drivers/pmdomain/bcm/Makefile`

### File: `drivers/pmdomain/bcm/bcm-pmb.c`

### File: `drivers/pmdomain/bcm/bcm2835-power.c`

### File: `drivers/pmdomain/bcm/bcm63xx-power.c`

### File: `drivers/pmdomain/bcm/raspberrypi-power.c`

### File: `drivers/pmdomain/imx/Makefile`

### File: `drivers/pmdomain/imx/gpc.c`

### File: `drivers/pmdomain/imx/gpcv2.c`

### File: `drivers/pmdomain/imx/imx8m-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx8mp-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx93-blk-ctrl.c`

### File: `drivers/pmdomain/imx/imx93-pd.c`

### File: `drivers/pmdomain/imx/scu-pd.c`

### File: `drivers/pmdomain/mediatek/Makefile`

### File: `drivers/pmdomain/mediatek/mt6795-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8167-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8173-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8183-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8186-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8188-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8192-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mt8195-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mtk-pm-domains.c`

### File: `drivers/pmdomain/mediatek/mtk-pm-domains.h`

### File: `drivers/pmdomain/mediatek/mtk-scpsys.c`

### File: `drivers/pmdomain/qcom/Makefile`

### File: `drivers/pmdomain/qcom/cpr.c`

### File: `drivers/pmdomain/qcom/rpmhpd.c`

### File: `drivers/pmdomain/qcom/rpmpd.c`

### File: `drivers/pmdomain/renesas/Makefile`

### File: `drivers/pmdomain/renesas/r8a7742-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7743-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7745-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77470-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774a1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774b1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774c0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a774e1-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7779-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7790-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7791-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7792-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7794-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7795-sysc.c`

### File: `drivers/pmdomain/renesas/r8a7796-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77965-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77970-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77980-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77990-sysc.c`

### File: `drivers/pmdomain/renesas/r8a77995-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779a0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779f0-sysc.c`

### File: `drivers/pmdomain/renesas/r8a779g0-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-gen4-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-gen4-sysc.h`

### File: `drivers/pmdomain/renesas/rcar-sysc.c`

### File: `drivers/pmdomain/renesas/rcar-sysc.h`

### File: `drivers/pmdomain/renesas/rmobile-sysc.c`

### File: `drivers/pmdomain/rockchip/Makefile`

### File: `drivers/pmdomain/rockchip/pm-domains.c`

### File: `drivers/pmdomain/samsung/Makefile`

### File: `drivers/pmdomain/samsung/exynos-pm-domains.c`

### File: `drivers/pmdomain/st/Makefile`

### File: `drivers/pmdomain/st/ste-ux500-pm-domain.c`

### File: `drivers/pmdomain/starfive/Makefile`

### File: `drivers/pmdomain/starfive/jh71xx-pmu.c`

### File: `drivers/pmdomain/sunxi/Makefile`

### File: `drivers/pmdomain/sunxi/sun20i-ppu.c`

### File: `drivers/pmdomain/tegra/Makefile`

### File: `drivers/pmdomain/tegra/powergate-bpmp.c`

### File: `drivers/pmdomain/ti/Makefile`

### File: `drivers/pmdomain/ti/omap_prm.c`

### File: `drivers/pmdomain/ti/ti_sci_pm_domains.c`

### File: `drivers/pmdomain/xilinx/Makefile`

### File: `drivers/pmdomain/xilinx/zynqmp-pm-domains.c`
