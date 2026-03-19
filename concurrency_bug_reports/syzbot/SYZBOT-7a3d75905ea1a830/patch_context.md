# Patch Context: SYZBOT-7a3d75905ea1a830

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=11763a8598f888dec631a8a903f7ada32181001f

### Commit Message
```
[PATCH] fs/9p: fix uaf in in v9fs_stat2inode_dotl

The incorrect logical order of accessing the st object code in v9fs_fid_iget_dotl
is causing this uaf.

Fixes: 724a08450f74 ("fs/9p: simplify iget to remove unnecessary paths")
Reported-and-tested-by: syzbot+7a3d75905ea1a830dbe5@syzkaller.appspotmail.com
Signed-off-by: Lizhi Xu <lizhi.xu@windriver.com>
Tested-by: Breno Leitao <leitao@debian.org>
Reviewed-by: Dominique Martinet <asmadeus@codewreck.org>
Signed-off-by: Eric Van Hensbergen <ericvh@kernel.org>
---
 fs/9p/vfs_inode_dotl.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `fs/9p/vfs_inode_dotl.c`

**Changed lines:**
```diff
+	v9fs_stat2inode_dotl(st, inode, 0);
-	v9fs_stat2inode_dotl(st, inode, 0);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=076d56d74f17e625b3d63cf4743b3d7d02180379

### Commit Message
```
[PATCH] Add linux-next specific files for 20240202

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  370 +++
 Next/Trees        |  372 +++
 Next/merge.log    | 5656 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 6399 insertions(+)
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
+origin		41b9fb381a486360b2daaec0c7480f8e3ff72bc7
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	bbac2bacc15831e9f92dbf7deabe8192c2d8ea92
+kbuild-current	bfef491df67022c56aab3b831044f8d259f9441f
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	f54e8634d1366926c807e2af6125b33cff555fa7
+arm64-fixes	c7767f5c43df2c453af4651d1f58f489e3eb4ac1
+arm-soc-fixes	1b5af823d703ee183ffdde188aaf584ab93eea19
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sophgo-fixes	41bccc98fb7931d63d03f326a746ac4d429c1dd3
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	6b9c045b0602cf64b33ea6da5e6aa6f81dd47ae8
+powerpc-fixes	18f14afe281648e31ed35c9ad2fcb724c4838ad9
+s390-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		4e192be1a225b7b1c4e315a44754312347628859
+bpf		577e4432f3ac810049cb7e6b71f4d96ec7c6e894
+ipsec		983a73da1f996faee9997149eb05b12fa7bd8cbf
+netfilter	8059918a1377f2f1fff06af4f5a4ed3d5acd6bc4
+ipvs		8059918a1377f2f1fff06af4f5a4ed3d5acd6bc4
+wireless	aa125f229076a8230a171d519dbdb2a862145d33
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	80dde187f734cf9ccf988d5c2ef1a46b990660fd
+sound-current	d4ea2bd1bb502c54380cc44a4130660494679bb8
+sound-asoc-fixes	e81fdba0208666b65bafeaba814874b4d6e5edde
+regmap-fixes	8b921545ddc68c960f86699af906b6c6f361f16c
+regulator-fixes	a3fa9838e8140584a6f338e8516f2b05d3bea812
+spi-fixes	6500ad28fd5d67d5ca0fee9da73c463090842440
+pci-current	925bd5e08106bd5bfbd1cb8e124c89a0b4003569
+driver-core.current	98323e9d70172f1b46d1cadb20d6c54abf62870d
+tty.current	b35f8dbbce818b02c730dc85133dc7754266e084
+usb.current	f2e5d3de7e1fbf24483e7f996e519b3ebc3935a1
+usb-serial-fixes	b4a1f4eaf1d798066affc6ad040f76eb1a16e1c9
+phy		7104ba0f1958adb250319e68a15eff89ec4fd36d
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	6f6c72acddf4357fcc83593c20ef9064fb42db92
+counter-current	6613476e225e090cc9aad49be7fa504e290dd33d
+char-misc.current	97830f3c3088638ff90b20dfba2eb4d487bf14d7
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	ec4d82f855ce332de26fe080892483de98cc1a19
+input-current	2b9c3eb32a699acdd4784d6b93743271b4970899
+crypto-current	c5a2f74db71a849f3a60bc153d684d6d28a0c665
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b54761f6e9773350c0d1fb8e1e5aacaba7769d0f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	a22fe1d6dec7e98535b97249fdc95c2be79120bb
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
+Fri, 02 Feb 2024 08:21:16 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 6764c317b6bb Merge tag 'scsi-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/jejb/scsi
+Merging origin/master (41b9fb381a48 Merge tag 'net-6.8-rc3' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 6764c317b6bb..41b9fb381a48
+Fast-forward (no commit created; -m option ignored)
+ Documentation/ABI/testing/sysfs-class-net-queues   |  22 +--
+ Documentation/netlink/specs/rt_link.yaml           |  10 ++
+ MAINTAINERS                                        |   3 +-
+ Makefile                                           |  14 +-
+ arch/m68k/Makefile                                 |   4 +-
+ arch/parisc/Kconfig                                |   1 -
+ arch/parisc/Makefile                               |   4 +-
+ arch/parisc/include/asm/assembly.h                 |   1 +
+ arch/parisc/include/asm/extable.h                  |  64 +++++++++
+ arch/parisc/include/asm/special_insns.h            |   6 +-
+ arch/parisc/include/asm/uaccess.h                  |  48 +------
+ arch/parisc/kernel/cache.c                         |  10 +-
+ arch/parisc/kernel/drivers.c                       |   5 +-
+ arch/parisc/kernel/unaligned.c                     |  44 +++---
+ arch/parisc/kernel/vmlinux.lds.S                   |   2 +-
+ arch/parisc/mm/fault.c                             |  11 +-
+ arch/um/Makefile                                   |   4 +-
+ arch/x86/Makefile                                  |  10 +-
+ drivers/crypto/caam/caamalg_qi2.c                  |   7 +-
+ drivers/crypto/caam/caamhash.c                     |   7 +-
+ .../crypto/intel/qat/qat_4xxx/adf_4xxx_hw_data.c   |   1 +
+ drivers/firewire/core-device.c                     |  18 ++-
+ drivers/hid/bpf/hid_bpf_dispatch.c                 | 117 +++++++++++-----
+ drivers/hid/bpf/hid_bpf_dispatch.h                 |   4 +-
+ drivers/hid/bpf/hid_bpf_jmp_table.c                |  40 +++---
+ drivers/hid/hid-ids.h                              |   3 +
+ drivers/hid/hid-logitech-hidpp.c                   |   2 +
+ drivers/hid/hid-nvidia-shield.c                    |   4 +
+ drivers/hid/hid-steam.c                            |  36 ++---
+ drivers/hid/hidraw.c                               |   7 +-
+ drivers/hid/i2c-hid/i2c-hid-core.c                 |   6 +-
+ drivers/hid/i2c-hid/i2c-hid-of.c                   |   1 +
+ drivers/net/dsa/mt7530.c                           |   3 +-
+ drivers/net/dsa/mv88e6xxx/chip.c                   |   2 +-
+ drivers/net/dsa/qca/qca8k-8xxx.c                   |   3 +-
+ drivers/net/ethernet/amd/pds_core/adminq.c         |  60 +++++++--
+ drivers/net/ethernet/amd/pds_core/core.c           |  46 +++++--
+ drivers/net/ethernet/amd/pds_core/core.h           |   2 +-
+ drivers/net/ethernet/amd/pds_core/debugfs.c        |   4 +
+ drivers/net/ethernet/amd/pds_core/dev.c            |  16 +--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240202
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=724a08450f74b02bd89078a596fd24857827c012

### Commit Message
```
[PATCH] fs/9p: simplify iget to remove unnecessary paths

Remove the additional comparison operators and switch to
simply lookup by inode number (aka qid.path).

Signed-off-by: Eric Van Hensbergen <ericvh@kernel.org>
---
 fs/9p/v9fs.h           | 31 +++----------
 fs/9p/v9fs_vfs.h       |  2 +-
 fs/9p/vfs_inode.c      | 98 +++++++++---------------------------------
 fs/9p/vfs_inode_dotl.c | 92 ++++++++-------------------------------
 fs/9p/vfs_super.c      |  2 +-
 5 files changed, 45 insertions(+), 180 deletions(-)
```

### File: `fs/9p/v9fs.h`

**Changed lines:**
```diff
-extern struct inode *v9fs_inode_from_fid(struct v9fs_session_info *v9ses,
-					 struct p9_fid *fid,
-					 struct super_block *sb, int new);
+extern struct inode *v9fs_fid_iget(struct super_block *sb, struct p9_fid *fid);
-extern struct inode *v9fs_inode_from_fid_dotl(struct v9fs_session_info *v9ses,
-					      struct p9_fid *fid,
-					      struct super_block *sb, int new);
+extern struct inode *v9fs_fid_iget_dotl(struct super_block *sb,
+					struct p9_fid *fid);
-		return v9fs_inode_from_fid_dotl(v9ses, fid, sb, 0);
+		return v9fs_fid_iget_dotl(sb, fid);
-		return v9fs_inode_from_fid(v9ses, fid, sb, 0);
-}
-
-/**
- * v9fs_get_new_inode_from_fid - Helper routine to populate an inode by
- * issuing a attribute request
- * @v9ses: session information
- * @fid: fid to issue attribute request for
- * @sb: superblock on which to create inode
- *
- */
-static inline struct inode *
-v9fs_get_new_inode_from_fid(struct v9fs_session_info *v9ses, struct p9_fid *fid,
-			    struct super_block *sb)
-{
-	if (v9fs_proto_dotl(v9ses))
-		return v9fs_inode_from_fid_dotl(v9ses, fid, sb, 1);
-	else
-		return v9fs_inode_from_fid(v9ses, fid, sb, 1);
+		return v9fs_fid_iget(sb, fid);
```

### File: `fs/9p/v9fs_vfs.h`

**Changed lines:**
```diff
-		    struct inode *inode, umode_t mode, dev_t rdev);
+		    struct inode *inode, struct p9_qid *qid, umode_t mode, dev_t rdev);
```

### File: `fs/9p/vfs_inode.c`

**Changed lines:**
```diff
-		    struct inode *inode, umode_t mode, dev_t rdev)
+		    struct inode *inode, struct p9_qid *qid, umode_t mode, dev_t rdev)
+	struct v9fs_inode *v9inode = V9FS_I(inode);
+
+	memcpy(&v9inode->qid, qid, sizeof(struct p9_qid));
-static int v9fs_test_inode(struct inode *inode, void *data)
-{
-	int umode;
-	dev_t rdev;
-	struct v9fs_inode *v9inode = V9FS_I(inode);
-	struct p9_wstat *st = (struct p9_wstat *)data;
-	struct v9fs_session_info *v9ses = v9fs_inode2v9ses(inode);
-
-	umode = p9mode2unixmode(v9ses, st, &rdev);
-	/* don't match inode of different type */
-	if (inode_wrong_type(inode, umode))
-		return 0;
-
-	/* compare qid details */
-	if (memcmp(&v9inode->qid.version,
-		   &st->qid.version, sizeof(v9inode->qid.version)))
-		return 0;
-
-	if (v9inode->qid.type != st->qid.type)
-		return 0;
-
-	if (v9inode->qid.path != st->qid.path)
-		return 0;
-	return 1;
-}
-
-static int v9fs_test_new_inode(struct inode *inode, void *data)
-{
-	return 0;
-}
-
-static int v9fs_set_inode(struct inode *inode,  void *data)
-{
-	struct v9fs_inode *v9inode = V9FS_I(inode);
-	struct p9_wstat *st = (struct p9_wstat *)data;
-
-	memcpy(&v9inode->qid, &st->qid, sizeof(st->qid));
-	return 0;
-}
-
-static struct inode *v9fs_qid_iget(struct super_block *sb,
-				   struct p9_qid *qid,
-				   struct p9_wstat *st,
-				   int new)
+struct inode *v9fs_fid_iget(struct super_block *sb, struct p9_fid *fid)
... (truncated)
```

### File: `fs/9p/vfs_inode_dotl.c`

**Changed lines:**
```diff
-static int v9fs_test_inode_dotl(struct inode *inode, void *data)
-{
-	struct v9fs_inode *v9inode = V9FS_I(inode);
-	struct p9_stat_dotl *st = (struct p9_stat_dotl *)data;
-
-	/* don't match inode of different type */
-	if (inode_wrong_type(inode, st->st_mode))
-		return 0;
-
-	if (inode->i_generation != st->st_gen)
-		return 0;
-
-	/* compare qid details */
-	if (memcmp(&v9inode->qid.version,
-		   &st->qid.version, sizeof(v9inode->qid.version)))
-		return 0;
-
-	if (v9inode->qid.type != st->qid.type)
-		return 0;
-
-	if (v9inode->qid.path != st->qid.path)
-		return 0;
-	return 1;
-}
-
-/* Always get a new inode */
-static int v9fs_test_new_inode_dotl(struct inode *inode, void *data)
-{
-	return 0;
-}
-
-static int v9fs_set_inode_dotl(struct inode *inode,  void *data)
-{
-	struct v9fs_inode *v9inode = V9FS_I(inode);
-	struct p9_stat_dotl *st = (struct p9_stat_dotl *)data;
-
-	memcpy(&v9inode->qid, &st->qid, sizeof(st->qid));
-	inode->i_generation = st->st_gen;
-	return 0;
-}
-
-static struct inode *v9fs_qid_iget_dotl(struct super_block *sb,
-					struct p9_qid *qid,
-					struct p9_fid *fid,
-					struct p9_stat_dotl *st,
-					int new)
+struct inode *v9fs_fid_iget_dotl(struct super_block *sb, struct p9_fid *fid)
+	struct p9_stat_dotl *st;
-	int (*test)(struct inode *inode, void *data);
-
... (truncated)
```

### File: `fs/9p/vfs_super.c`

**Changed lines:**
```diff
-	inode = v9fs_get_new_inode_from_fid(v9ses, fid, sb);
+	inode = v9fs_get_inode_from_fid(v9ses, fid, sb);
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1870cdc0e8dee32e3c221704a2977898ba4c10e8

### Commit Message
```
[PATCH] Add linux-next specific files for 20240301

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   371 ++
 Next/Trees        |   373 ++
 Next/merge.log    | 13454 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 14199 insertions(+)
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
+origin		87adedeba51a822533649b143232418b9e26d08b
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	adc20ebbeac57ee390bf171a63ac1a02b3cc6dc5
+kbuild-current	b401b621758e46812da61fa58a67c3fd8d91de0d
+arc-current	861deac3b092f37b2c5e6871732f3e11486f7082
+arm-current	6613476e225e090cc9aad49be7fa504e290dd33d
+arm64-fixes	d7b77a0d565b048cb0808fa8a4fb031352b22a01
+arm-soc-fixes	dcb8e53e339e534eecfd86fb21674d7eef7380eb
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+sophgo-fixes	41bccc98fb7931d63d03f326a746ac4d429c1dd3
+tee-fixes	ceaa837f96adb69c0df0397937cd74991d5d821a
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	fad87dbd48156ab940538f052f1820f4b6ed2819
+s390-fixes	5ef1dc40ffa6a6cb968b0fdc43c3a61727a9e950
+fscrypt-current	4bcf6f827a79c59806c695dc280e763c5b6a6813
+fsverity-current	a075bacde257f755bea0e53400c9f1cdd1b8e8e6
+net		640f41ed33b5a420e05daf395afae85e6b20c003
+bpf		dced881ead78e4d6add3735d02a9186ba2415630
+ipsec		1a807e46aa93ebad1dfbed4f82dc3bf779423a6e
+netfilter	6523cf516c55db164f8f73306027b1caebb5628e
+ipvs		40b9385dd8e6a0515e1c9cd06a277483556b7286
+wireless	413dafc8170fcb925fb17af8842f06af305f8e0b
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	eb5c7465c3240151cd42a55c7ace9da0026308a1
+sound-current	17c6a0c986fbea2c09010c39ef4b44334f06e390
+sound-asoc-fixes	f8b0127aca8c60826e7354e504a12d4a46b1c3bb
+regmap-fixes	2f0dbb24f78a333433a2b875c0b76bf55c119cd4
+regulator-fixes	e5d40e9afd84cec01cdbbbfe62d52f89959ab3ee
+spi-fixes	6415c7fe7cf420fa469095a34d9153f991391116
+pci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+driver-core.current	b401b621758e46812da61fa58a67c3fd8d91de0d
+tty.current	d206a76d7d2726f3b096037f2079ce0bd3ba329b
+usb.current	d206a76d7d2726f3b096037f2079ce0bd3ba329b
+usb-serial-fixes	54be6c6c5ae8e0d93a6c4641cb7528eb0b6ba478
+phy		d4c08d8b23b22807c712208cd05cb047e92e7672
+staging.current	6613476e225e090cc9aad49be7fa504e290dd33d
+iio-fixes	11dadb631007324c7a8bcb2650eda88ed2b9eed0
+counter-current	c83ccdc9586b3e9882da9e27507c046751999d59
+char-misc.current	daaf5286b6d2528a73c651aa2d4059bc1bd67c2e
+soundwire-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+thunderbolt-fixes	d3d17e23d1a0d1f959b4fa55b35f1802d9c584fa
+input-current	4255447ad34c5c3785fcdcf76cfa0271d6e5ed39
+crypto-current	183420038444547c149a0fc5f58e792c2752860c
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	b54761f6e9773350c0d1fb8e1e5aacaba7769d0f
+modules-fixes	f412eef03938d3a40d4f6f5a79d0f98ed89b596d
+dmaengine-fixes	df2515a17914ecfc2a0594509deaf7fcb8d191ac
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
+arm-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/rmk/linux.git#fixes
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
+Fri, 01 Mar 2024 09:26:24 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  57% (5388/9380)
+HEAD is now at 805d849d7c3c Merge tag 'acpi-6.8-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm
+Merging origin/master (87adedeba51a Merge tag 'net-6.8-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 805d849d7c3c..87adedeba51a
+Fast-forward (no commit created; -m option ignored)
+ .../networking/net_cachelines/inet_sock.rst        |   6 +-
+ MAINTAINERS                                        |  11 +-
+ drivers/bluetooth/btqca.c                          |   2 +-
+ drivers/bluetooth/hci_bcm4377.c                    |   3 +-
+ drivers/bluetooth/hci_qca.c                        |  22 ++-
+ drivers/dpll/dpll_core.c                           |   7 +-
+ drivers/dpll/dpll_core.h                           |   2 +
+ drivers/net/ethernet/adi/Kconfig                   |   2 +-
+ drivers/net/ethernet/freescale/fman/fman_memac.c   |  18 +-
+ drivers/net/ethernet/intel/ice/ice_base.c          |  10 +-
+ drivers/net/ethernet/intel/ice/ice_dpll.c          |  91 ++++++++--
+ drivers/net/ethernet/intel/ice/ice_lib.c           |  88 ++++++++--
+ drivers/net/ethernet/intel/ice/ice_lib.h           |  10 +-
+ drivers/net/ethernet/intel/ice/ice_main.c          |   3 +-
+ drivers/net/ethernet/intel/igb/igb_ptp.c           |   5 +-
+ .../net/ethernet/pensando/ionic/ionic_bus_pci.c    |  15 +-
+ drivers/net/ethernet/pensando/ionic/ionic_dev.c    |  10 ++
+ .../net/ethernet/pensando/ionic/ionic_ethtool.c    |   7 +-
+ drivers/net/ethernet/pensando/ionic/ionic_fw.c     |   5 +
+ drivers/net/ethernet/pensando/ionic/ionic_lif.c    |   5 +-
+ drivers/net/ethernet/pensando/ionic/ionic_main.c   |   3 +
+ drivers/net/ethernet/stmicro/stmmac/stmmac_main.c  |   7 +-
+ drivers/net/ethernet/toshiba/ps3_gelic_net.c       |  12 +-
+ drivers/net/gtp.c                                  |  12 +-
+ drivers/net/tun.c                                  |   1 +
+ drivers/net/usb/dm9601.c                           |   2 +-
+ drivers/net/usb/lan78xx.c                          |   5 +-
+ drivers/net/usb/smsc95xx.c                         |   5 +
+ drivers/net/veth.c                                 |  40 ++---
+ drivers/net/wireless/intel/iwlwifi/fw/api/txq.h    |  12 +-
+ drivers/net/wireless/intel/iwlwifi/mvm/d3.c        |   9 +-
+ drivers/net/wireless/intel/iwlwifi/mvm/mac-ctxt.c  |  11 ++
+ drivers/net/wireless/intel/iwlwifi/mvm/mvm.h       |   8 +-
+ drivers/net/wireless/intel/iwlwifi/mvm/sta.c       |  28 +++
+ drivers/net/wireless/intel/iwlwifi/mvm/sta.h       |   3 +-
+ include/linux/dpll.h                               |  11 ++
+ include/linux/netdevice.h                          |  11 +-
+ include/linux/netfilter.h                          |   1 +
+ include/net/mctp.h                                 |   1 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240301
```
