# Patch Context: SYZBOT-8bee3285b9e190f1

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4abc99652812a2ddf932f137515d5c5a04723538

### Commit Message
```
[PATCH] kernfs: fix use-after-free in __kernfs_remove

Syzkaller managed to trigger concurrent calls to
kernfs_remove_by_name_ns() for the same file resulting in
a KASAN detected use-after-free. The race occurs when the root
node is freed during kernfs_drain().

To prevent this acquire an additional reference for the root
of the tree that is removed before calling __kernfs_remove().

Found by syzkaller with the following reproducer (slab_nomerge is
required):

syz_mount_image$ext4(0x0, &(0x7f0000000100)='./file0\x00', 0x100000, 0x0, 0x0, 0x0, 0x0)
r0 = openat(0xffffffffffffff9c, &(0x7f0000000080)='/proc/self/exe\x00', 0x0, 0x0)
close(r0)
pipe2(&(0x7f0000000140)={0xffffffffffffffff, <r1=>0xffffffffffffffff}, 0x800)
mount$9p_fd(0x0, &(0x7f0000000040)='./file0\x00', &(0x7f00000000c0), 0x408, &(0x7f0000000280)={'trans=fd,', {'rfdno', 0x3d, r0}, 0x2c, {'wfdno', 0x3d, r1}, 0x2c, {[{@cache_loose}, {@mmap}, {@loose}, {@loose}, {@mmap}], [{@mask={'mask', 0x3d, '^MAY_EXEC'}}, {@fsmagic={'fsmagic', 0x3d, 0x10001}}, {@dont_hash}]}})

Sample report:

==================================================================
BUG: KASAN: use-after-free in kernfs_type include/linux/kernfs.h:335 [inline]
BUG: KASAN: use-after-free in kernfs_leftmost_descendant fs/kernfs/dir.c:1261 [inline]
BUG: KASAN: use-after-free in __kernfs_remove.part.0+0x843/0x960 fs/kernfs/dir.c:1369
Read of size 2 at addr ffff8880088807f0 by task syz-executor.2/857

CPU: 0 PID: 857 Comm: syz-executor.2 Not tainted 6.0.0-rc3-00363-g7726d4c3e60b #5
Hardware name: QEMU Standard PC (i440FX + PIIX, 1996), BIOS 1.15.0-1 04/01/2014
Call Trace:
 <TASK>
 __dump_stack lib/dump_stack.c:88 [inline]
 dump_stack_lvl+0x6e/0x91 lib/dump_stack.c:106
 print_address_description mm/kasan/report.c:317 [inline]
 print_report.cold+0x5e/0x5e5 mm/kasan/report.c:433
 kasan_report+0xa3/0x130 mm/kasan/report.c:495
 kernfs_type include/linux/kernfs.h:335 [inline]
 kernfs_leftmost_descendant fs/kernfs/dir.c:1261 [inline]
 __kernfs_remove.part.0+
```

### File: `fs/kernfs/dir.c`

**Changed lines:**
```diff
-	if (kn)
+	if (kn) {
+		kernfs_get(kn);
+		kernfs_put(kn);
+	}
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=b10b85fe5149ee8b39fbbf86095b303632dde2cd

### Commit Message
```
[PATCH] ovl: warn if trusted xattr creation fails

When mounting overlayfs in an unprivileged user namespace, trusted xattr
creation will fail.  This will lead to failures in some file operations,
e.g. in the following situation:

  mkdir lower upper work merged
  mkdir lower/directory
  mount -toverlay -olowerdir=lower,upperdir=upper,workdir=work none merged
  rmdir merged/directory
  mkdir merged/directory

The last mkdir will fail:

  mkdir: cannot create directory 'merged/directory': Input/output error

The cause for these failures is currently extremely non-obvious and hard to
debug.  Hence, warn the user and suggest using the userxattr mount option,
if it is not already supplied and xattr creation fails during the
self-check.

Reported-by: Alois Wohlschlager <alois1@gmx-topmail.de>
Signed-off-by: Miklos Szeredi <mszeredi@redhat.com>
---
 fs/overlayfs/super.c | 7 +++++--
 1 file changed, 5 insertions(+), 2 deletions(-)
```

### File: `fs/overlayfs/super.c`

**Changed lines:**
```diff
+		pr_warn("failed to set xattr on upper\n");
-			pr_warn("upper fs does not support xattr, falling back to index=off,metacopy=off.\n");
+			pr_warn("...falling back to index=off,metacopy=off.\n");
-			pr_warn("upper fs does not support xattr, falling back to xino=off.\n");
+			pr_warn("...falling back to xino=off.\n");
+		if (err == -EPERM && !ofs->config.userxattr)
+			pr_info("try mounting with 'userxattr' option\n");
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=68a00424bf69036970ced7930f9e4d709b4a6423

### Commit Message
```
[PATCH] Add linux-next specific files for 20220824

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  359 +++
 Next/Trees        |  361 +++
 Next/merge.log    | 5691 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6412 insertions(+)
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
+origin		df0219d11b6f04251d38e345db4f9780cb32e2e2
+fixes		1c23f9e627a7b412978b4e852793c5e3c3efc555
+mm-hotfixes	112afce11910dfc3c2b28432d150226548ce22f8
+kbuild-current	15b3f48a4339e3c16acf18624e2b7f60bc5e9a2c
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	ec85bd369fd2bfaed6f45dd678706429d4f75b48
+arm64-fixes	714f3cbd70a4db9f9b7fe5b8a032896ed33fb824
+arm-soc-fixes	3cbd673846772153a0aa85471aef5788f1a53dcd
+drivers-memory-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	f889a2e89ea5b4db5cf09765ee5e310be43c7b6f
+s390-fixes	0fef40be5d1f8e7af3d61e8827a63c5862cd99f7
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		15f7cfae912ea1739c8844b7edf3621ba981a37a
+bpf		7d6620f107bae6ed687ff07668e8e8f855487aa9
+ipsec		17ecd4a4db4783392edd4944f5e8268205083f70
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		677fb7525331375ba2f90f4bc94a80b9b6e697a3
+wireless	bc3c8fe3c79bcdae4d90e3726054fac5cca8ac32
+rdma-fixes	56c310de0b4b3aca1c4fdd9c1093fc48372a7335
+sound-current	a8d302a0b77057568350fe0123e639d02dba0745
+sound-asoc-fixes	2a91980012abc54841da530a6de90f74a41c9e34
+regmap-fixes	f5723cfc01932c7a8d5c78dbf7e067e537c91439
+regulator-fixes	c32f1ebfd26bece77141257864ed7b4720da1557
+spi-fixes	9ee5b6d53b8c99d13a47227e3b7052a1365556c9
+pci-current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+driver-core.current	a4f124908617553ea3929a17293cea4960c92ba3
+tty.current	b5a5b9d5f28d23b84f06b45c61dcad95b07d41bc
+usb.current	5f73aa2cf8bef4a39baa1591c3144ede4788826e
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	1c23f9e627a7b412978b4e852793c5e3c3efc555
+phy		568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+staging.current	e01f5c8d6af231b3b09e23c1fe8a4057cdcc4e42
+iio-fixes	0096fc879358ad6b82ee7e790c07b118c515c980
+counter-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+char-misc.current	a582123d6f4c6a0ae850864974eb7afd01fffab7
+soundwire-fixes	c6e50787889c8d55db65c769dccee98c7fcd1732
+thunderbolt-fixes	93a3c0d4e8bfbb15145e5dd7da68a3de4b904aba
+input-current	80b9ebd3e478cd41526cbf84f80c3e0eb885d1d3
+crypto-current	af5d35b83f642399c719ea9a8599a13b8a0c4167
+vfio-fixes	afe4e376ac5d568367b447ca90c12858d0935b86
+kselftest-fixes	bdbf0617bbc3641af158d1aeffeebb1505f76263
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	0fddf9ad06fd9f439f137139861556671673e31c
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
+Wed, 24 Aug 2022 08:04:08 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 072e51356cd5 Merge tag 'nfs-for-5.20-2' of git://git.linux-nfs.org/projects/trondmy/linux-nfs
+Merging origin/master (df0219d11b6f Merge tag 'parisc-for-6.0-2' of git://git.kernel.org/pub/scm/linux/kernel/git/deller/parisc-linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 072e51356cd5..df0219d11b6f
+Fast-forward (no commit created; -m option ignored)
+ .get_maintainer.ignore                  |  2 +
+ arch/parisc/Kconfig                     | 21 +++-------
+ arch/parisc/include/asm/bitops.h        |  8 ----
+ arch/parisc/kernel/head.S               | 43 ++++++++++++++++++++-
+ arch/parisc/kernel/unaligned.c          |  2 +-
+ drivers/block/zram/zram_drv.c           | 42 +++++++++++++++-----
+ drivers/block/zram/zram_drv.h           |  1 +
+ drivers/mmc/host/Kconfig                |  1 +
+ drivers/parisc/ccio-dma.c               | 13 +++++--
+ drivers/parisc/led.c                    |  2 +-
+ fs/proc/task_mmu.c                      |  7 ++--
+ fs/userfaultfd.c                        |  4 ++
+ include/linux/mm.h                      |  1 -
+ include/linux/shmem_fs.h                | 13 ++-----
+ include/linux/userfaultfd_k.h           |  2 +
+ include/linux/vm_event_item.h           | 15 ++++++--
+ kernel/kprobes.c                        |  9 +++--
+ kernel/module/main.c                    |  2 +-
+ kernel/sys_ni.c                         |  1 +
+ mm/gup.c                                | 68 ++++++++++++++++++++++-----------
+ mm/huge_memory.c                        | 64 +++++++++++++++++++++----------
+ mm/hugetlb.c                            | 26 +++++++++----
+ mm/mmap.c                               |  7 +++-
+ mm/shmem.c                              | 59 ++++++++++++++++------------
+ mm/userfaultfd.c                        | 29 ++++++++------
+ mm/vmstat.c                             |  9 ++++-
+ tools/testing/selftests/lib.mk          |  1 +
+ tools/testing/selftests/sgx/sigstruct.c |  6 +++
+ 28 files changed, 308 insertions(+), 150 deletions(-)
+Merging fixes/fixes (1c23f9e627a7 Linux 6.0-rc2)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (112afce11910 squashfs: don't call kmalloc in decompressors)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ .mailmap                       |  3 +--
+ drivers/android/binder_alloc.c | 31 +++++++++++++++++++++----------
+ fs/ntfs/super.c                |  3 ++-
+ fs/ocfs2/dlmglue.c             |  8 +++++---
+ fs/ocfs2/super.c               |  3 +--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220824
```
