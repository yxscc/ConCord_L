# Patch Context: SYZBOT-68771c0e74f7bb78

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=6d0c806803170f120f8cb97b321de7bd89d3a791

### Commit Message
```
[PATCH] Add linux-next specific files for 20220610

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  354 ++++
 Next/Trees        |  356 ++++
 Next/merge.log    | 4521 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5232 insertions(+)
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
+origin		874c8ca1e60b2c564a48f7e7acc40d328d5c8733
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	a0553c7c0f1a99fd8adf333343c46070d921dd33
+kbuild-current	da4288b95baa1c7c9aa8a476f58b37eb238745b0
+arc-current	f978e8023f33d15fa17ea178021f4a0ab175ab4c
+arm-current	3cfb3019979666bdf33a1010147363cf05e0f17b
+arm64-fixes	f539316fe8106b4f4b4e95c1e70a31b545523b03
+arm-soc-fixes	609a097f5f0687539490625523ec3075b7d404b8
+drivers-memory-fixes	1332661e09304b7b8e84e5edc11811ba08d12abe
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	30b5e6ef4a32ea4985b99200e06d6660a69f9246
+powerpc-fixes	8e1278444446fc97778a5e5c99bca1ce0bbc5ec9
+s390-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		825464e79db4aac936e0fdae62cdfb7546d0028f
+bpf		825464e79db4aac936e0fdae62cdfb7546d0028f
+ipsec		f85daf0e725358be78dfd208dea5fd665d8cb901
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	58f9d52ff689a262bec7f5713c07f5a79e115168
+rdma-fixes	118f767413ada4eef7825fbd4af7c0866f883441
+sound-current	5f3d696eea916693b2d4ed7e62794653fcdd6ec0
+sound-asoc-fixes	3d0ac945fe7d5745d9d5bb43e67a285cb64a0d22
+regmap-fixes	cc993887f34785da663cf9f5a165410173b4eeac
+regulator-fixes	122e951eb8045338089b086c8bd9b0b9afb04a92
+spi-fixes	6aa27071e4354c351d98e345fc888b70f335f185
+pci-current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+driver-core.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+tty.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+usb.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	158f7585bfcea4aae0ad4128d032a80fec550df1
+phy		f2906aa863381afb0015a9eb7fefad885d4e5a56
+staging.current	96f0a54e8e65a765b3a4ad4b53751581f23279f3
+iio-fixes	dee61a0ffff512c81a11c0082ccb076c168d784d
+counter-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+char-misc.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+input-current	6ab2e51898cd4343bbdf8587af8ce8fbabddbcb5
+crypto-current	e4e62bbc6aba49a5edb3156ec65f6698ff37d228
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+modules-fixes	7390b94a3c2d93272d6da4945b81a9cf78055b7b
+dmaengine-fixes	a7cd3cf0b2e5aaacfe5e02c472bd28e98e640be7
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	2c5947cffd81ac8181346efacdca3c777ab330ba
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
+counter-fixes	git	https://gitlab.com/vilhelmgray/counter.git#fixes-togreg
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/mcgrof/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 10 Jun 2022 09:23:20 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 6bfb56e93bce cert host tools: Stop complaining about deprecated OpenSSL functions
+Merging origin/master (874c8ca1e60b netfs: Fix gcc-12 warning by embedding vfs inode in netfs_i_context)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 6bfb56e93bce..874c8ca1e60b
+Fast-forward (no commit created; -m option ignored)
+ Documentation/filesystems/netfs_library.rst        |  37 ++++----
+ MAINTAINERS                                        |   7 ++
+ Makefile                                           |   4 +
+ arch/arm64/net/bpf_jit_comp.c                      |   1 +
+ arch/powerpc/Kconfig                               |   2 -
+ arch/powerpc/include/asm/thread_info.h             |  10 +-
+ arch/powerpc/kernel/Makefile                       |   2 +
+ arch/powerpc/kernel/process.c                      |   4 +-
+ arch/powerpc/kernel/ptrace/ptrace-fpu.c            |  20 ++--
+ arch/powerpc/kernel/ptrace/ptrace.c                |   3 +
+ arch/powerpc/kernel/rtas.c                         |   4 +-
+ arch/powerpc/kexec/crash.c                         |   2 +-
+ arch/powerpc/mm/nohash/kaslr_booke.c               |   8 +-
+ arch/powerpc/platforms/powernv/Makefile            |   1 +
+ arch/powerpc/platforms/pseries/papr_scm.c          |   3 +
+ arch/s390/Kconfig                                  |   1 +
+ arch/s390/Makefile                                 |  10 +-
+ drivers/gpu/drm/imx/ipuv3-crtc.c                   |   2 +-
+ drivers/net/amt.c                                  |  59 ++++++++----
+ drivers/net/dsa/lantiq_gswip.c                     |   4 +-
+ drivers/net/dsa/mv88e6xxx/serdes.c                 |  35 +++----
+ drivers/net/dsa/realtek/rtl8365mb.c                |  38 ++------
+ drivers/net/ethernet/altera/altera_tse_main.c      |   6 +-
+ drivers/net/ethernet/amd/au1000_eth.c              |  22 ++---
+ drivers/net/ethernet/amd/au1000_eth.h              |   4 +-
+ drivers/net/ethernet/amd/xgbe/xgbe-drv.c           |   2 +-
+ drivers/net/ethernet/broadcom/bgmac-bcma-mdio.c    |   1 +
+ drivers/net/ethernet/intel/ixgbe/ixgbe_sriov.c     |   8 +-
+ drivers/net/ethernet/mediatek/mtk_eth_soc.c        |  21 ++++-
+ drivers/net/ethernet/mellanox/mlx4/en_ethtool.c    |   2 +-
+ drivers/net/ethernet/mellanox/mlx5/core/lag/lag.c  |   2 +-
+ drivers/net/ethernet/stmicro/stmmac/dwmac-intel.c  |   4 +-
+ drivers/net/phy/dp83867.c                          |  29 ++++++
+ drivers/net/phy/mdio_bus.c                         |   1 -
+ drivers/nfc/nfcmrvl/usb.c                          |  16 +++-
+ drivers/nfc/st21nfca/se.c                          |  53 ++++++-----
+ fs/9p/cache.c                                      |   4 +-
+ fs/9p/v9fs.c                                       |   2 +-
+ fs/9p/v9fs.h                                       |  10 +-
+ fs/9p/vfs_addr.c                                   |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220610
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d3ccd17e7c9647b956d415acdf3e3fde7ae9e20c

### Commit Message
```
[PATCH] mm: start tracking VMAs with maple tree

Start tracking the VMAs with the new maple tree structure in parallel with
the rb_tree.  Add debug and trace events for maple tree operations and
duplicate the rb_tree that is created on forks into the maple tree.

The maple tree is added to the mm_struct including the mm_init struct,
added support in required mm/mmap functions, added tracking in kernel/fork
for process forking, and used to find the unmapped_area and checked
against what the rbtree finds.

This also moves the mmap_lock() in exit_mmap() since the oom reaper call
does walk the VMAs.  Otherwise lockdep will be unhappy if oom happens.

Link: https://lkml.kernel.org/r/20220504010716.661115-10-Liam.Howlett@oracle.com
Signed-off-by: Liam R. Howlett <Liam.Howlett@Oracle.com>
Signed-off-by: Matthew Wilcox (Oracle) <willy@infradead.org>
Cc: Catalin Marinas <catalin.marinas@arm.com>
Cc: David Howells <dhowells@redhat.com>
Cc: SeongJae Park <sj@kernel.org>
Cc: Vlastimil Babka <vbabka@suse.cz>
Cc: Will Deacon <will@kernel.org>
Cc: Davidlohr Bueso <dave@stgolabs.net>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 arch/x86/kernel/tboot.c     |   1 +
 drivers/firmware/efi/efi.c  |   1 +
 include/linux/mm.h          |   2 +
 include/linux/mm_types.h    |   3 +
 include/trace/events/mmap.h |  73 +++++++++
 kernel/fork.c               |  20 ++-
 mm/init-mm.c                |   2 +
 mm/mmap.c                   | 318 +++++++++++++++++++++++++++++++++---
 8 files changed, 394 insertions(+), 26 deletions(-)
```

### File: `arch/x86/kernel/tboot.c`

**Changed lines:**
```diff
+	.mm_mt          = MTREE_INIT_EXT(mm_mt, MM_MT_FLAGS, tboot_mm.mmap_lock),
```

### File: `drivers/firmware/efi/efi.c`

**Changed lines:**
```diff
+	.mm_mt			= MTREE_INIT_EXT(mm_mt, MM_MT_FLAGS, efi_mm.mmap_lock),
```

### File: `include/linux/mm.h`

**Changed lines:**
```diff
+/* mmap.c */
+void vma_mas_store(struct vm_area_struct *vma, struct ma_state *mas);
```

### File: `include/linux/mm_types.h`

**Changed lines:**
```diff
+#include <linux/maple_tree.h>
+		struct maple_tree mm_mt;
+#define MM_MT_FLAGS	(MT_FLAGS_ALLOC_RANGE | MT_FLAGS_LOCK_EXTERN)
```

### File: `include/trace/events/mmap.h`

**Changed lines:**
```diff
+
+TRACE_EVENT(vma_mas_szero,
+	TP_PROTO(struct maple_tree *mt, unsigned long start,
+		 unsigned long end),
+
+	TP_ARGS(mt, start, end),
+
+	TP_STRUCT__entry(
+			__field(struct maple_tree *, mt)
+			__field(unsigned long, start)
+			__field(unsigned long, end)
+	),
+
+	TP_fast_assign(
+			__entry->mt		= mt;
+			__entry->start		= start;
+			__entry->end		= end;
+	),
+
+	TP_printk("mt_mod %p, (NULL), SNULL, %lu, %lu,",
+		  __entry->mt,
+		  (unsigned long) __entry->start,
+		  (unsigned long) __entry->end
+	)
+);
+
+TRACE_EVENT(vma_store,
+	TP_PROTO(struct maple_tree *mt, struct vm_area_struct *vma),
+
+	TP_ARGS(mt, vma),
+
+	TP_STRUCT__entry(
+			__field(struct maple_tree *, mt)
+			__field(struct vm_area_struct *, vma)
+			__field(unsigned long, vm_start)
+			__field(unsigned long, vm_end)
+	),
+
+	TP_fast_assign(
+			__entry->mt		= mt;
+			__entry->vma		= vma;
+			__entry->vm_start	= vma->vm_start;
+			__entry->vm_end		= vma->vm_end - 1;
+	),
+
+	TP_printk("mt_mod %p, (%p), STORE, %lu, %lu,",
+		  __entry->mt, __entry->vma,
+		  (unsigned long) __entry->vm_start,
+		  (unsigned long) __entry->vm_end
+	)
... (truncated)
```

### File: `kernel/fork.c`

**Changed lines:**
```diff
+	MA_STATE(mas, &mm->mm_mt, 0, 0);
+	retval = mas_expected_entries(&mas, oldmm->map_count);
+	if (retval)
+		goto out;
+
-			goto out;
+			goto loop_out;
+		/* Link the vma into the MT */
+		mas.index = tmp->vm_start;
+		mas.last = tmp->vm_end - 1;
+		mas_store(&mas, tmp);
+
-			goto out;
+			goto loop_out;
+loop_out:
+	mas_destroy(&mas);
-	goto out;
+	goto loop_out;
+	mt_init_flags(&mm->mm_mt, MM_MT_FLAGS);
+	mt_set_external_lock(&mm->mm_mt, &mm->mmap_lock);
```

### File: `mm/init-mm.c`

**Changed lines:**
```diff
+#include <linux/maple_tree.h>
+	.mm_mt		= MTREE_INIT_EXT(mm_mt, MM_MT_FLAGS, init_mm.mmap_lock),
```

### File: `mm/mmap.c`

**Changed lines:**
```diff
+#if defined(CONFIG_DEBUG_VM_MAPLE_TREE)
+extern void mt_validate(struct maple_tree *mt);
+extern void mt_dump(const struct maple_tree *mt);
+/* Validate the maple tree */
+static void validate_mm_mt(struct mm_struct *mm)
+{
+	struct maple_tree *mt = &mm->mm_mt;
+	struct vm_area_struct *vma_mt, *vma = mm->mmap;
+
+	MA_STATE(mas, mt, 0, 0);
+	mas_for_each(&mas, vma_mt, ULONG_MAX) {
+		if (xa_is_zero(vma_mt))
+			continue;
+
+		if (!vma)
+			break;
+
+		if ((vma != vma_mt) ||
+		    (vma->vm_start != vma_mt->vm_start) ||
+		    (vma->vm_end != vma_mt->vm_end) ||
+		    (vma->vm_start != mas.index) ||
+		    (vma->vm_end - 1 != mas.last)) {
+			pr_emerg("issue in %s\n", current->comm);
+			dump_stack();
+#ifdef CONFIG_DEBUG_VM
+			dump_vma(vma_mt);
+			pr_emerg("and next in rb\n");
+			dump_vma(vma->vm_next);
+#endif
+			pr_emerg("mt piv: %px %lu - %lu\n", vma_mt,
+				 mas.index, mas.last);
+			pr_emerg("mt vma: %px %lu - %lu\n", vma_mt,
+				 vma_mt->vm_start, vma_mt->vm_end);
+			pr_emerg("rb vma: %px %lu - %lu\n", vma,
+				 vma->vm_start, vma->vm_end);
+			pr_emerg("rb->next = %px %lu - %lu\n", vma->vm_next,
+					vma->vm_next->vm_start, vma->vm_next->vm_end);
+
+			mt_dump(mas.tree);
+			if (vma_mt->vm_end != mas.last + 1) {
+				pr_err("vma: %px vma_mt %lu-%lu\tmt %lu-%lu\n",
+						mm, vma_mt->vm_start, vma_mt->vm_end,
+						mas.index, mas.last);
+				mt_dump(mas.tree);
+			}
+			VM_BUG_ON_MM(vma_mt->vm_end != mas.last + 1, mm);
+			if (vma_mt->vm_start != mas.index) {
+				pr_err("vma: %px vma_mt %px %lu - %lu doesn't match\n",
+						mm, vma_mt, vma_mt->vm_start, vma_mt->vm_end);
+				mt_dump(mas.tree);
... (truncated)
```
