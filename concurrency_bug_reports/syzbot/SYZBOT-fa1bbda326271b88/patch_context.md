# Patch Context: SYZBOT-fa1bbda326271b88

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=62913ae96de747091c4dacd06d158e7729c1a76d

### Commit Message
```
[PATCH] ext4, jbd2: add an optimized bmap for the journal inode

The generic bmap() function exported by the VFS takes locks and does
checks that are not necessary for the journal inode.  So allow the
file system to set a journal-optimized bmap function in
journal->j_bmap.

Reported-by: syzbot+9543479984ae9e576000@syzkaller.appspotmail.com
Link: https://syzkaller.appspot.com/bug?id=e4aaa78795e490421c79f76ec3679006c8ff4cf0
Signed-off-by: Theodore Ts'o <tytso@mit.edu>
---
 fs/ext4/super.c      | 23 +++++++++++++++++++++++
 fs/jbd2/journal.c    |  9 ++++++---
 include/linux/jbd2.h |  8 ++++++++
 3 files changed, 37 insertions(+), 3 deletions(-)
```

### File: `fs/ext4/super.c`

**Changed lines:**
```diff
+static int ext4_journal_bmap(journal_t *journal, sector_t *block)
+{
+	struct ext4_map_blocks map;
+	int ret;
+
+	if (journal->j_inode == NULL)
+		return 0;
+
+	map.m_lblk = *block;
+	map.m_len = 1;
+	ret = ext4_map_blocks(NULL, journal->j_inode, &map, 0);
+	if (ret <= 0) {
+		ext4_msg(journal->j_inode->i_sb, KERN_CRIT,
+			 "journal bmap failed: block %llu ret %d\n",
+			 *block, ret);
+		jbd2_journal_abort(journal, ret ? ret : -EIO);
+		return ret;
+	}
+	*block = map.m_pblk;
+	return 0;
+}
+
+	journal->j_bmap = ext4_journal_bmap;
```

### File: `fs/jbd2/journal.c`

**Changed lines:**
```diff
-	sector_t block = 0;
+	sector_t block = blocknr;
-	if (journal->j_inode) {
-		block = blocknr;
+	if (journal->j_bmap) {
+		err = journal->j_bmap(journal, &block);
+		if (err == 0)
+			*retp = block;
+	} else if (journal->j_inode) {
```

### File: `include/linux/jbd2.h`

**Changed lines:**
```diff
+
+	/**
+	 * @j_bmap:
+	 *
+	 * Bmap function that should be used instead of the generic
+	 * VFS bmap function.
+	 */
+	int (*j_bmap)(struct journal_s *journal, sector_t *block);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=15f3bff12cf6a888ec2ad39652828c60e6836b3d

### Commit Message
```
[PATCH] Add linux-next specific files for 20221116

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   368 ++
 Next/Trees        |   370 ++
 Next/merge.log    | 11702 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12441 insertions(+)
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
+origin		81e7cfa3a9eb4ba6993a9c71772fdab21bc5d870
+fixes		9c9155a3509a2ebdb06d77c7a621e9685c802eac
+mm-hotfixes	fb99dcaa36344b50846a53a45cecfdd6ff63ca22
+kbuild-current	f0c4d9fc9cc9462659728d168387191387e903cc
+arc-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+arm-current	340a982825f76f1cff0daa605970fe47321b5ee7
+arm64-fixes	2598ac6ec493566105f8a1029aa9de36ba6946ca
+arm-soc-fixes	6827df0911c3042a60eb0a462bf7a620f9e33879
+davinci-current	9abf2313adc1ca1b6180c508c25f22f9395cc780
+drivers-memory-fixes	9abf2313adc1ca1b6180c508c25f22f9395cc780
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	dc63a086daee92c63e392e4e7cd7ed61f3693026
+powerpc-fixes	02a771c9a68a9f08cce4ec5e324fb1bc4dce7202
+s390-fixes	30d17fac6aaedb40d111bb159f4b35525637ea78
+sparc		2d2b17d08bfc3d98cf93622e8c6543eaaf02dabe
+fscrypt-current	ccd30a476f8e864732de220bd50e6f372f5ebcab
+net		9d45921ee4cb364910097e7d1b7558559c2f9fd2
+bpf		47df8a2f78bc34ff170d147d05b121f84e252b85
+ipsec		7f57f8165cb6d2c206e2b9ada53b9e2d6d8af42f
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	91018bbcc664b6c9410ddccacd2239a4acadcfc9
+rdma-fixes	f0c4d9fc9cc9462659728d168387191387e903cc
+sound-current	1abfd71ee8f3ed99c5d0df5d9843a360541d6808
+sound-asoc-fixes	39bd801d6908900e9ab0cdc2655150f95ddd4f1a
+regmap-fixes	84498d1fb35de6ab71bdfdb6270a464fb4a0951b
+regulator-fixes	d246d88b8d9decd5b55d8890fba314e775cfb0d6
+spi-fixes	6c59b26fdeb41d475ee8b6ddb35187fc3e687bad
+pci-current	39a654f39efb035b961359db91f15a347e8d7fd8
+driver-core.current	1edfe4ea16ca2c9e91ec6cecd446b13636724e4f
+tty.current	3ec17cb325ac731c2211e13f7eaa4b812694e218
+usb.current	181135bb20dcb184edd89817831b888eb8132741
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	148f4b32b4504d8a32cf82049b7b9499a4b299ab
+phy		819b885cd886c193782891c4f51bbcab3de119a4
+staging.current	937ec9f7d5f2625d60077bb7824fee35dc447c6e
+iio-fixes	398e3479874f381cca8726ca5d8a31e1bf35a3cd
+counter-current	30a0b95b1335e12efef89dd78518ed3e4a71a763
+char-misc.current	65946690ed8d972fdb91a74ee75ac0f0f0d68321
+soundwire-fixes	49a467310dc4fae591a3547860ee04d8730780f4
+thunderbolt-fixes	094226ad94f471a9f19e8f8e7140a09c2625abaa
+input-current	26c263bf1847d4dadba016a0457c4c5f446407bf
+crypto-current	9f6035af06b526e678808d492fc0830aef6cfbd8
+vfio-fixes	e806e223621e4f5105170df69d7311dc3fb4bbb4
+kselftest-fixes	89c1017aac67ca81973b7c8eac5d021315811a93
+modules-fixes	77d6354bd422c8a451ef7d2235322dbf33e7427b
+dmaengine-fixes	c47e6403fa099f200868d6b106701cb42d181d2b
+backlight-fixes	6dfad94814c7e1926a316a8dac7c50b0c1177f4b
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Type	URL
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
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/fscrypt.git#for-stable
+net		git	git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git#master
+bpf		git	git://git.kernel.org/pub/scm/linux/kernel/git/bpf/bpf.git#master
+ipsec		git	git://git.kernel.org/pub/scm/linux/kernel/git/klassert/ipsec.git#master
+netfilter	git	git://git.kernel.org/pub/scm/linux/kernel/git/pablo/nf.git#master
+ipvs		git	git://git.kernel.org/pub/scm/linux/kernel/git/horms/ipvs.git#master
+wireless	git	git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#for-next
+rdma-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/rdma/rdma.git#for-rc
+sound-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/tiwai/sound.git#for-linus
+sound-asoc-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/sound.git#for-linus
+regmap-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regmap.git#for-linus
+regulator-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/regulator.git#for-linus
+spi-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/broonie/spi.git#for-linus
+pci-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/helgaas/pci.git#for-linus
+driver-core.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/driver-core.git#driver-core-linus
+tty.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/tty.git#tty-linus
+usb.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git#usb-linus
+usb-gadget-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/balbi/usb.git#fixes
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
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 16 Nov 2022 07:49:01 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  72% (5394/7396)
+HEAD is now at e01d50cbd6ee Merge tag 'vfio-v6.1-rc6' of https://github.com/awilliam/linux-vfio
+Merging origin/master (81e7cfa3a9eb Merge tag 'erofs-for-6.1-rc6-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating e01d50cbd6ee..81e7cfa3a9eb
+Fast-forward (no commit created; -m option ignored)
+ arch/x86/include/asm/msr-index.h       |  8 ++++---
+ arch/x86/kernel/cpu/amd.c              |  6 ++----
+ arch/x86/kernel/cpu/hygon.c            |  4 ++--
+ arch/x86/kvm/svm/svm.c                 | 10 ++++-----
+ arch/x86/kvm/x86.c                     |  2 +-
+ arch/x86/power/cpu.c                   |  1 +
+ fs/erofs/fscache.c                     | 35 ++++++++++++++++++------------
+ fs/erofs/internal.h                    |  6 ++++--
+ fs/erofs/super.c                       | 39 +++++++++++++++++++---------------
+ fs/erofs/sysfs.c                       |  8 +++----
+ fs/erofs/zdata.c                       |  3 +++
+ tools/arch/x86/include/asm/msr-index.h |  8 ++++---
+ 12 files changed, 75 insertions(+), 55 deletions(-)
+Merging fixes/fixes (9c9155a3509a Merge tag 'drm-next-2022-10-14' of git://anongit.freedesktop.org/drm/drm)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (fb99dcaa3634 hugetlb: don't delete vma_lock in hugetlb MADV_DONTNEED processing)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Auto-merging MAINTAINERS
+Merge made by the 'ort' strategy.
+ .mailmap            |  1 +
+ MAINTAINERS         |  2 +-
+ include/linux/gfp.h | 14 ++++++++++++--
+ include/linux/mm.h  | 29 +++++++++++++++++++++--------
+ ipc/shm.c           | 34 +++++++++++++++++++++++++---------
+ kernel/gcov/clang.c |  2 ++
+ mm/compaction.c     | 18 +++++-------------
+ mm/damon/sysfs.c    |  4 ++++
+ mm/hugetlb.c        | 27 ++++++++++++++++-----------
+ mm/khugepaged.c     | 32 ++++++++++++++------------------
+ mm/madvise.c        |  6 +++---
+ mm/memcontrol.c     |  2 +-
+ mm/memory.c         | 27 +++++++++++++--------------
+ mm/migrate.c        |  8 +++++++-
+ mm/mmap.c           |  2 +-
+ mm/mmu_gather.c     | 10 ----------
+ mm/page_ext.c       |  2 +-
+ mm/vmscan.c         | 10 ++++------
+ 18 files changed, 131 insertions(+), 99 deletions(-)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20221116
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=65aca32efdcb0965502d3db2f1fa33838c070952

### Commit Message
```
[PATCH 01/21] mm, vmalloc: fix high order __GFP_NOFAIL allocations

Gao Xiang has reported that the page allocator complains about high order
__GFP_NOFAIL request coming from the vmalloc core:

 __alloc_pages+0x1cb/0x5b0 mm/page_alloc.c:5549
 alloc_pages+0x1aa/0x270 mm/mempolicy.c:2286
 vm_area_alloc_pages mm/vmalloc.c:2989 [inline]
 __vmalloc_area_node mm/vmalloc.c:3057 [inline]
 __vmalloc_node_range+0x978/0x13c0 mm/vmalloc.c:3227
 kvmalloc_node+0x156/0x1a0 mm/util.c:606
 kvmalloc include/linux/slab.h:737 [inline]
 kvmalloc_array include/linux/slab.h:755 [inline]
 kvcalloc include/linux/slab.h:760 [inline]

it seems that I have completely missed high order allocation backing
vmalloc areas case when implementing __GFP_NOFAIL support.  This means
that [k]vmalloc at al.  can allocate higher order allocations with
__GFP_NOFAIL which can trigger OOM killer for non-costly orders easily or
cause a lot of reclaim/compaction activity if those requests cannot be
satisfied.

Fix the issue by falling back to zero order allocations for __GFP_NOFAIL
requests if the high order request fails.

Link: https://lkml.kernel.org/r/ZAXynvdNqcI0f6Us@dhcp22.suse.cz
Fixes: 9376130c390a ("mm/vmalloc: add support for __GFP_NOFAIL")
Reported-by: Gao Xiang <hsiangkao@linux.alibaba.com>
  Link: https://lkml.kernel.org/r/20230305053035.1911-1-hsiangkao@linux.alibaba.com
Signed-off-by: Michal Hocko <mhocko@suse.com>
Reviewed-by: Uladzislau Rezki (Sony) <urezki@gmail.com>
Acked-by: Vlastimil Babka <vbabka@suse.cz>
Cc: Baoquan He <bhe@redhat.com>
Cc: Christoph Hellwig <hch@lst.de>
Cc: Mel Gorman <mgorman@techsingularity.net>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 mm/vmalloc.c | 28 +++++++++++++++++++++++-----
 1 file changed, 23 insertions(+), 5 deletions(-)
```

### File: `mm/vmalloc.c`

**Changed lines:**
```diff
+	gfp_t alloc_gfp = gfp;
+	bool nofail = false;
+		/* bulk allocator doesn't support nofail req. officially */
+	} else if (gfp & __GFP_NOFAIL) {
+		/*
+		 * Higher order nofail allocations are really expensive and
+		 * potentially dangerous (pre-mature OOM, disruptive reclaim
+		 * and compaction etc.
+		 */
+		alloc_gfp &= ~__GFP_NOFAIL;
+		nofail = true;
-
-			page = alloc_pages(gfp, order);
+			page = alloc_pages(alloc_gfp, order);
-			page = alloc_pages_node(nid, gfp, order);
-		if (unlikely(!page))
-			break;
+			page = alloc_pages_node(nid, alloc_gfp, order);
+		if (unlikely(!page)) {
+			if (!nofail)
+				break;
+
+			/* fall back to the zero order allocations */
+			alloc_gfp |= __GFP_NOFAIL;
+			order = 0;
+			continue;
+		}
+
-EBUSY.
```

### File: `lib/maple_tree.c`

**Changed lines:**
```diff
-	unsigned char slot, slot_count;
-	unsigned long *pivots;
-	enum maple_type mt;
+	if (mas_is_err(mas))
+		return false;
-	mt = mte_node_type(mas->node);
-	slot_count = mt_slots[mt] - 1;
-			slot = mas->offset;
-			if (slot > slot_count) {
+			if (mas->offset >= mas_data_end(mas)) {
-			slot = mas->offset;
-			mt = mte_node_type(mas->node);
-			slot_count = mt_slots[mt] - 1;
-	} while (slot > slot_count);
-
-	mas->offset = ++slot;
-	pivots = ma_pivots(mas_mn(mas), mt);
-	if (slot > 0)
-		mas->min = pivots[slot - 1] + 1;
-
-	if (slot <= slot_count)
-		mas->max = pivots[slot];
+	} while (mas->offset >= mas_data_end(mas));
+	mas->offset++;
```

### File: `lib/test_maple_tree.c`

**Changed lines:**
```diff
+static noinline void check_empty_area_fill(struct maple_tree *mt)
+{
+	const unsigned long max = 0x25D78000;
+	unsigned long size;
+	int loop, shift;
+	MA_STATE(mas, mt, 0, 0);
+
+	mt_set_non_kernel(99999);
+	for (shift = 12; shift <= 16; shift++) {
+		loop = 5000;
+		size = 1 << shift;
+		while (loop--) {
+			mas_set(&mas, 0);
+			mas_lock(&mas);
+			MT_BUG_ON(mt, mas_empty_area(&mas, 0, max, size) != 0);
+			MT_BUG_ON(mt, mas.last != mas.index + size - 1);
+			mas_store_gfp(&mas, (void *)size, GFP_KERNEL);
+			mas_unlock(&mas);
+			mas_reset(&mas);
+		}
+	}
+
+	/* No space left. */
+	size = 0x1000;
+	rcu_read_lock();
+	MT_BUG_ON(mt, mas_empty_area(&mas, 0, max, size) != -EBUSY);
+	rcu_read_unlock();
+
+	/* Fill a depth 3 node to the maximum */
+	for (unsigned long i = 629440511; i <= 629440800; i += 6)
+		mtree_store_range(mt, i, i + 5, (void *)i, GFP_KERNEL);
+	/* Make space in the second-last depth 4 node */
+	mtree_erase(mt, 631668735);
+	/* Make space in the last depth 4 node */
+	mtree_erase(mt, 629506047);
+	mas_reset(&mas);
+	/* Search from just after the gap in the second-last depth 4 */
+	rcu_read_lock();
+	MT_BUG_ON(mt, mas_empty_area(&mas, 629506048, 690000000, 0x5000) != 0);
+	rcu_read_unlock();
+	mt_set_non_kernel(0);
+}
+
+	mt_init_flags(&tree, MT_FLAGS_ALLOC_RANGE);
+	check_empty_area_fill(&tree);
+	mtree_destroy(&tree);
+
+
```

### File: `fs/nilfs2/ioctl.c`

**Changed lines:**
```diff
-	buf = (void *)__get_free_pages(GFP_NOFS, 0);
+	buf = (void *)get_zeroed_page(GFP_NOFS);
```

### File: `scripts/checksyscalls.sh`

**Changed lines:**
```diff
-#define __IGNORE_fstat
+
+/* Newer ports are not required to provide fstat in favor of statx */
+#define __IGNORE_fstat
```

### File: `mm/mmap.c`

**Changed lines:**
```diff
-		if (file)
-			goto close_and_free_vma;
-		else if (vma->vm_file)
-			goto unmap_and_free_vma;
-		else
-			goto free_vma;
+		goto close_and_free_vma;
```

### File: `mm/mprotect.c`

**Changed lines:**
```diff
-			goto out;
+			break;
```

### File: `tools/testing/selftests/mm/mdwe_test.c`

**Changed lines:**
```diff
-	void *p, *p2;
+	void *p;
-	p2 = mmap(NULL, self->size, PROT_READ | PROT_EXEC, self->flags, 0, 0);
```

### File: `mm/ksm.c`

**Changed lines:**
```diff
+
+		/*
+		 * Exit right away if mm is exiting to avoid lockdep issue in
+		 * the maple tree
+		 */
+		if (ksm_test_exit(mm))
+			goto mm_exiting;
+
-			if (ksm_test_exit(mm))
-				break;
+mm_exiting:
```

### File: `arch/powerpc/include/asm/kasan.h`

**Changed lines:**
```diff
-#ifdef CONFIG_KASAN
+#if defined(CONFIG_KASAN) && !defined(CONFIG_CC_HAS_KASAN_MEMINTRINSIC_PREFIX)
```

### File: `arch/powerpc/include/asm/string.h`

**Changed lines:**
```diff
+#ifdef CONFIG_KASAN
+/* __mem variants are used by KASAN to implement instrumented meminstrinsics. */
+#ifdef CONFIG_CC_HAS_KASAN_MEMINTRINSIC_PREFIX
+#define __memset memset
+#define __memcpy memcpy
+#define __memmove memmove
+#else /* CONFIG_CC_HAS_KASAN_MEMINTRINSIC_PREFIX */
-
-#if defined(CONFIG_KASAN) && !defined(__SANITIZE_ADDRESS__)
+#ifndef __SANITIZE_ADDRESS__
-
-#endif
+#endif /* !__SANITIZE_ADDRESS__ */
+#endif /* CONFIG_CC_HAS_KASAN_MEMINTRINSIC_PREFIX */
+#endif /* CONFIG_KASAN */
```

### File: `arch/powerpc/kernel/prom_init_check.sh`

**Changed lines:**
```diff
-grep "^CONFIG_KASAN=y$" ${KCONFIG_CONFIG} >/dev/null
-if [ $? -eq 0 ]
+has_renamed_memintrinsics()
+{
+	grep -q "^CONFIG_KASAN=y$" ${KCONFIG_CONFIG} && \
+		! grep -q "^CONFIG_CC_HAS_KASAN_MEMINTRINSIC_PREFIX=y" ${KCONFIG_CONFIG}
+}
+
+if has_renamed_memintrinsics
```

### File: `.mailmap`

**Changed lines:**
```diff
+Tobias Klauser <tklauser@distanz.ch> <tobias.klauser@gmail.com>
+Tobias Klauser <tklauser@distanz.ch> <klto@zhaw.ch>
+Tobias Klauser <tklauser@distanz.ch> <tklauser@nuerscht.ch>
+Tobias Klauser <tklauser@distanz.ch> <tklauser@xenon.tklauser.home>
```

### File: `mm/page_alloc.c`

**Changed lines:**
```diff
+	bool skip_kasan_poison = should_skip_kasan_poison(page, fpi_flags);
-	if (!should_skip_kasan_poison(page, fpi_flags)) {
+	if (!skip_kasan_poison) {
```

### File: `.mailmap`

**Changed lines:**
```diff
+Rajendra Nayak <quic_rjendra@quicinc.com> <rnayak@codeaurora.org>
```

### File: `.mailmap`

**Changed lines:**
```diff
+Sai Prakash Ranjan <quic_saipraka@quicinc.com> <saiprakash.ranjan@codeaurora.org>
```

### File: `.mailmap`

**Changed lines:**
```diff
+Enric Balletbo i Serra <eballetbo@kernel.org> <enric.balletbo@collabora.com>
+Enric Balletbo i Serra <eballetbo@kernel.org> <eballetbo@iseebcn.com>
```

### File: `lib/dhry_run.c`

**Changed lines:**
```diff
+	unsigned int cpu = get_cpu();
+	put_cpu();
-		pr_info("CPU%u: Dhrystones per Second: %d (%d DMIPS)\n",
-			smp_processor_id(), n, n / DHRY_VAX);
+		pr_info("CPU%u: Dhrystones per Second: %d (%d DMIPS)\n", cpu,
+			n, n / DHRY_VAX);
```

### File: `mm/kfence/core.c`

**Changed lines:**
```diff
-static int __init kfence_debugfs_init(void)
+static int kfence_debugfs_init(void)
-	struct dentry *kfence_dir = debugfs_create_dir("kfence", NULL);
+	struct dentry *kfence_dir;
+	if (!READ_ONCE(kfence_enabled))
+		return 0;
+
+	kfence_dir = debugfs_create_dir("kfence", NULL);
+	kfence_debugfs_init();
+
```

### File: `mm/kfence/Makefile`

**Changed lines:**
```diff
-CFLAGS_kfence_test.o := -g -fno-omit-frame-pointer -fno-optimize-sibling-calls
+CFLAGS_kfence_test.o := -fno-omit-frame-pointer -fno-optimize-sibling-calls
```

### File: `kernel/kcsan/Makefile`

**Changed lines:**
```diff
-CFLAGS_kcsan_test.o := $(CFLAGS_KCSAN) -g -fno-omit-frame-pointer
+CFLAGS_kcsan_test.o := $(CFLAGS_KCSAN) -fno-omit-frame-pointer
```

### File: `.mailmap`

**Changed lines:**
```diff
+Richard Leitner <richard.leitner@linux.dev> <dev@g0hl1n.net>
+Richard Leitner <richard.leitner@linux.dev> <me@g0hl1n.net>
+Richard Leitner <richard.leitner@linux.dev> <richard.leitner@skidata.com>
```

### File: `include/trace/events/mmap.h`

**Changed lines:**
```diff
-	TP_printk("addr=0x%lx err=%ld total_vm=0x%lx flags=0x%lx len=0x%lx lo=0x%lx hi=0x%lx mask=0x%lx ofs=0x%lx\n",
+	TP_printk("addr=0x%lx err=%ld total_vm=0x%lx flags=0x%lx len=0x%lx lo=0x%lx hi=0x%lx mask=0x%lx ofs=0x%lx",
-	TP_printk("mt_mod %p, DESTROY\n",
+	TP_printk("mt_mod %p, DESTROY",
```
