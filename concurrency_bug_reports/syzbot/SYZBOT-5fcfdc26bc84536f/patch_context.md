# Patch Context: SYZBOT-5fcfdc26bc84536f

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2b14864acbaaf03d9c01982e243a84632524c3ac

### Commit Message
```
[PATCH 1/4] ceph: fix duplicate increment of opened_inodes metric

opened_inodes is incremented twice when the same inode is opened twice
with O_RDONLY and O_WRONLY respectively.

To reproduce, run this python script, then check the metrics:

import os
for _ in range(10000):
    fd_r = os.open('a', os.O_RDONLY)
    fd_w = os.open('a', os.O_WRONLY)
    os.close(fd_r)
    os.close(fd_w)

Fixes: 1dd8d4708136 ("ceph: metrics for opened files, pinned caps and opened inodes")
Signed-off-by: Hu Weiwen <sehuww@mail.scut.edu.cn>
Reviewed-by: Xiubo Li <xiubli@redhat.com>
Signed-off-by: Ilya Dryomov <idryomov@gmail.com>
---
 fs/ceph/caps.c | 16 ++++++++--------
 1 file changed, 8 insertions(+), 8 deletions(-)
```

### File: `fs/ceph/caps.c`

**Changed lines:**
```diff
-	bool is_opened = false;
+	bool already_opened = false;
-		if (bits & (1 << i))
-			ci->i_nr_by_mode[i] += count;
-
-		 * If any of the mode ref is larger than 1,
+		 * If any of the mode ref is larger than 0,
-		if (i && ci->i_nr_by_mode[i] > 1)
-			is_opened = true;
+		if (i && ci->i_nr_by_mode[i])
+			already_opened = true;
+
+		if (bits & (1 << i))
+			ci->i_nr_by_mode[i] += count;
-	if (!is_opened)
+	if (!already_opened)
```

### File: `fs/ceph/file.c`

**Changed lines:**
```diff
-	u64 i_size;
+	u64 i_size = i_size_read(inode);
```

### File: `fs/ceph/mds_client.c`

**Changed lines:**
```diff
-	int pathlen, err;
+	int pathlen = 0, err;
-		pathlen = 0;
```

### File: `fs/ceph/file.c`

**Changed lines:**
```diff
-	in.mode = cpu_to_le32((u32)mode);
-	in.gid = cpu_to_le32(from_kgid(&init_user_ns, dir->i_mode & S_ISGID ?
-				dir->i_gid : current_fsgid()));
+	if (dir->i_mode & S_ISGID) {
+		in.gid = cpu_to_le32(from_kgid(&init_user_ns, dir->i_gid));
+
+		/* Directories always inherit the setgid bit. */
+		if (S_ISDIR(mode))
+			mode |= S_ISGID;
+		else if ((mode & (S_ISGID | S_IXGRP)) == (S_ISGID | S_IXGRP) &&
+			 !in_group_p(dir->i_gid) &&
+			 !capable_wrt_inode_uidgid(&init_user_ns, dir, CAP_FSETID))
+			mode &= ~S_ISGID;
+	} else {
+		in.gid = cpu_to_le32(from_kgid(&init_user_ns, current_fsgid()));
+	}
+	in.mode = cpu_to_le32((u32)mode);
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=584d3226d665214dc1c498045c253529acdd3134

### Commit Message
```
[PATCH] namei: make do_mkdirat() take struct filename

Pass in the struct filename pointers instead of the user string, and
update the three callers to do the same. This is heavily based on
commit dbea8d345177 ("fs: make do_renameat2() take struct filename").

This behaves like do_unlinkat() and do_renameat2().

Cc: Al Viro <viro@zeniv.linux.org.uk>
Acked-by: Linus Torvalds <torvalds@linux-foundation.org>
Signed-off-by: Dmitry Kadashev <dkadashev@gmail.com>
Acked-by: Christian Brauner <christian.brauner@ubuntu.com>
Link: https://lore.kernel.org/r/20210708063447.3556403-4-dkadashev@gmail.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 fs/internal.h |  1 +
 fs/namei.c    | 26 +++++++++++++++++++-------
 2 files changed, 20 insertions(+), 7 deletions(-)
```

### File: `fs/internal.h`

**Changed lines:**
```diff
+long do_mkdirat(int dfd, struct filename *name, umode_t mode);
```

### File: `fs/namei.c`

**Changed lines:**
```diff
-static struct dentry *filename_create(int dfd, struct filename *name,
+static struct dentry *__filename_create(int dfd, struct filename *name,
-	error = filename_parentat(dfd, name, lookup_flags, path, &last, &type);
+	error = __filename_parentat(dfd, name, lookup_flags, path, &last, &type);
+static inline struct dentry *filename_create(int dfd, struct filename *name,
+				struct path *path, unsigned int lookup_flags)
+{
+	struct dentry *res = __filename_create(dfd, name, path, lookup_flags);
+
+	putname(name);
+	return res;
+}
+
-static long do_mkdirat(int dfd, const char __user *pathname, umode_t mode)
+long do_mkdirat(int dfd, struct filename *name, umode_t mode)
-	dentry = user_path_create(dfd, pathname, &path, lookup_flags);
+	dentry = __filename_create(dfd, name, &path, lookup_flags);
+	error = PTR_ERR(dentry);
-		return PTR_ERR(dentry);
+		goto out_putname;
+out_putname:
+	putname(name);
-	return do_mkdirat(dfd, pathname, mode);
+	return do_mkdirat(dfd, getname(pathname), mode);
-	return do_mkdirat(AT_FDCWD, pathname, mode);
+	return do_mkdirat(AT_FDCWD, getname(pathname), mode);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=7afeac307a9561e3a93682c1e7eb22f918aa1187

### Commit Message
```
[PATCH] Add linux-next specific files for 20211203

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  347 ++
 Next/Trees        |  349 ++
 Next/merge.log    | 7918 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8615 insertions(+)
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
+origin		a51e3ac43ddbad891c2b1a4f3aa52371d6939570
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	e851dfae4371d3c751f1e18e8eb5eba993de1467
+arc-current	b9cac915c541749864acf02fa7f1b675d6048374
+arm-current	418ace9992a7647c446ed3186df40cf165b67298
+arm64-fixes	35b6b28e69985eafb20b3b2c7bd6eca452b56b53
+arm-soc-fixes	383a44aec91c327ef4a9d03cfa65d1eaf3746c06
+drivers-memory-fixes	8c5ba21c16bd7f8e23b8740dead6eaf164b8caa0
+tee-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+m68k-current	8a3c0a74ae87473589cb881a3854948d40000b7a
+powerpc-fixes	3dc709e518b47386e6af937eaec37bb36539edfd
+s390-fixes	3c088b1e82cfb7c889823d39846d32079f190f3f
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		a51e3ac43ddbad891c2b1a4f3aa52371d6939570
+bpf		099f83aa2d06680d5987e43fed1afeda14b5037e
+ipsec		ec3bb890817e4398f2d46e12e2e205495b116be9
+netfilter	b43c2793f5e9910862e8fe07846b74e45b104501
+ipvs		619ca0d0108a5866cca7793bd7e19c5d7a30e750
+wireless-drivers	191587cd1a5f36852a0fc32cff2d5bc7680551db
+mac80211	1eda919126b420fee6b8d546f7f728fbbd4b8f11
+rdma-fixes	db6169b5bac1c75ed37cfdaedc7dfb1618f3f362
+sound-current	b6409dd6bdc03aa178bbff0d80db2a30d29b63ac
+sound-asoc-fixes	7dddcb7fe014bdec3e5d6beca18ff50346b7c3b4
+regmap-fixes	459e1cd0d5ec360fb7e601701fbc1179e33de517
+regulator-fixes	6966df483d7b5b218aeb0e13e7e334a8fc3c1744
+spi-fixes	4095fa088b566c9b5a191276c05e2db4e57a9bfe
+pci-current	39bd54d43b3f8b3c7b3a75f5d868d8bb858860e7
+driver-core.current	136057256686de39cc3a07c2e39ef6bc43003ff6
+tty.current	bb1201d4b38ec67bd9a871cf86b0cc10f28b15b5
+usb.current	d58071a8a76d779eedab38033ae4c821c30295a5
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+usb-chipidea-fixes	f130d08a8d79fd419c339d95eb28ddff72a73f52
+phy		f0ae8685b2858fc1dabf5ea743642abb5f242375
+staging.current	d58071a8a76d779eedab38033ae4c821c30295a5
+iio-fixes	784b470728f5ae44f245338e4660144d46dc0876
+char-misc.current	d58071a8a76d779eedab38033ae4c821c30295a5
+soundwire-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+thunderbolt-fixes	d58071a8a76d779eedab38033ae4c821c30295a5
+input-current	1d72d9f960ccf1052a0630a68c3d358791dbdaaa
+crypto-current	beaaaa37c664e9afdf2913aee19185d8e3793b50
+vfio-fixes	8704e89349080bd640d1755c46d8cdc359a89748
+kselftest-fixes	fa55b7dcdc43c1aa1ba12bca9d2dd4318c2a0dbf
+modules-fixes	0d67e332e6df72f43eaa21228daa3a79e23093f3
+dmaengine-fixes	fa51b16d05583c7aebbc06330afb50276243d198
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	bed96b1b5b2c03bc61e0ac0f679c0de36a6f717f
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
+wireless-drivers	git	git://git.kernel.org/pub/scm/linux/kernel/git/kvalo/wireless-drivers.git#master
+mac80211	git	git://git.kernel.org/pub/scm/linux/kernel/git/jberg/mac80211.git#master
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
+usb-chipidea-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/peter.chen/usb.git#for-usb-fixes
+phy		git	git://git.kernel.org/pub/scm/linux/kernel/git/phy/linux-phy.git#fixes
+staging.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/staging.git#staging-linus
+iio-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jic23/iio.git#fixes-togreg
+char-misc.current	git	git://git.kernel.org/pub/scm/linux/kernel/git/gregkh/char-misc.git#char-misc-linus
+soundwire-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/soundwire.git#fixes
+thunderbolt-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/westeri/thunderbolt.git#fixes
+input-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/dtor/input.git#for-linus
+crypto-current	git	git://git.kernel.org/pub/scm/linux/kernel/git/herbert/crypto-2.6.git#master
+vfio-fixes	git	git://github.com/awilliam/linux-vfio.git#for-linus
+kselftest-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/shuah/linux-kselftest.git#fixes
+modules-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/jeyu/linux.git#modules-linus
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 03 Dec 2021 08:11:05 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 58e1100fdc59 MAINTAINERS: co-maintain random.c
+Merging origin/master (a51e3ac43ddb Merge tag 'net-5.16-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 58e1100fdc59..a51e3ac43ddb
+Fast-forward (no commit created; -m option ignored)
+ MAINTAINERS                                        |   6 +-
+ drivers/char/ipmi/ipmi_msghandler.c                |  41 ++-
+ drivers/net/dsa/b53/b53_spi.c                      |  14 +
+ drivers/net/dsa/mv88e6xxx/serdes.c                 | 252 +++++++++++++++---
+ drivers/net/dsa/mv88e6xxx/serdes.h                 |   4 +
+ drivers/net/dsa/rtl8365mb.c                        |   9 +-
+ drivers/net/ethernet/aquantia/atlantic/aq_common.h |  27 +-
+ drivers/net/ethernet/aquantia/atlantic/aq_hw.h     |   2 +
+ drivers/net/ethernet/aquantia/atlantic/aq_nic.c    |  34 ++-
+ .../net/ethernet/aquantia/atlantic/aq_pci_func.c   |   7 +-
+ drivers/net/ethernet/aquantia/atlantic/aq_vec.c    |   3 -
+ .../aquantia/atlantic/hw_atl/hw_atl_utils.c        |  15 +-
+ .../aquantia/atlantic/hw_atl/hw_atl_utils_fw2x.c   |   3 -
+ .../ethernet/aquantia/atlantic/hw_atl2/hw_atl2.c   |  22 +-
+ .../ethernet/aquantia/atlantic/hw_atl2/hw_atl2.h   |   2 +
+ .../aquantia/atlantic/hw_atl2/hw_atl2_utils.h      |  38 ++-
+ .../aquantia/atlantic/hw_atl2/hw_atl2_utils_fw.c   | 110 ++++++--
+ drivers/net/ethernet/freescale/dpaa2/dpaa2-eth.c   |   2 +
+ drivers/net/ethernet/ibm/ibmvnic.c                 |  28 +-
+ drivers/net/ethernet/intel/ice/ice_xsk.c           |   1 +
+ drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c    |   2 +-
+ drivers/net/ethernet/marvell/octeontx2/af/rvu.c    |   2 +-
+ drivers/net/ethernet/mellanox/mlx4/en_ethtool.c    |   6 +-
+ drivers/net/ethernet/mellanox/mlx4/en_netdev.c     |   9 +-
+ drivers/net/ethernet/mellanox/mlx5/core/cmd.c      |   2 +-
+ .../net/ethernet/mellanox/mlx5/core/en/rx_res.c    |  41 ++-
+ .../net/ethernet/mellanox/mlx5/core/en/rx_res.h    |   6 +-
+ .../mellanox/mlx5/core/en_accel/ipsec_rxtx.c       |   2 +-
+ .../ethernet/mellanox/mlx5/core/en_accel/ktls_rx.c |  24 +-
+ drivers/net/ethernet/mellanox/mlx5/core/en_rep.c   |   4 +
+ drivers/net/ethernet/mellanox/mlx5/core/en_rx.c    |   8 +-
+ drivers/net/ethernet/mellanox/mlx5/core/esw/qos.c  |   4 +-
+ .../ethernet/mellanox/mlx5/core/eswitch_offloads.c |  20 +-
+ drivers/net/ethernet/mellanox/mlx5/core/health.c   |   5 +-
+ .../net/ethernet/mellanox/mlx5/core/lag/port_sel.c |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/lib/tout.c |   5 +-
+ drivers/net/ethernet/mellanox/mlx5/core/lib/tout.h |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/main.c     |  30 +--
+ drivers/net/ethernet/mscc/ocelot.c                 |   4 +-
+ drivers/net/ethernet/natsemi/xtsonic.c             |   2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20211203
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6c53b45c71b4920b5e62f0ea8079a1da382b9434

### Commit Message
```
[PATCH] spi: fix use-after-free of the add_lock mutex
MIME-Version: 1.0
Content-Type: text/plain; charset=UTF-8
Content-Transfer-Encoding: 8bit

Commit 6098475d4cb4 ("spi: Fix deadlock when adding SPI controllers on
SPI buses") introduced a per-controller mutex. But mutex_unlock() of
said lock is called after the controller is already freed:

  spi_unregister_controller(ctlr)
  -> put_device(&ctlr->dev)
    -> spi_controller_release(dev)
  -> mutex_unlock(&ctrl->add_lock)

Move the put_device() after the mutex_unlock().

Fixes: 6098475d4cb4 ("spi: Fix deadlock when adding SPI controllers on SPI buses")
Signed-off-by: Michael Walle <michael@walle.cc>
Reviewed-by: Uwe Kleine-König <u.kleine-koenig@pengutronix.de>
Reviewed-by: Lukas Wunner <lukas@wunner.de>
Cc: stable@vger.kernel.org # v5.15
Link: https://lore.kernel.org/r/20211111083713.3335171-1-michael@walle.cc
Signed-off-by: Mark Brown <broonie@kernel.org>
---
 drivers/spi/spi.c | 12 ++++++------
 1 file changed, 6 insertions(+), 6 deletions(-)
```

### File: `drivers/spi/spi.c`

**Changed lines:**
```diff
-	/* Release the last reference on the controller if its driver
-	 * has not yet been converted to devm_spi_alloc_master/slave().
-	 */
-	if (!ctlr->devm_allocated)
-		put_device(&ctlr->dev);
-
+
+	/* Release the last reference on the controller if its driver
+	 * has not yet been converted to devm_spi_alloc_master/slave().
+	 */
+	if (!ctlr->devm_allocated)
+		put_device(&ctlr->dev);
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=0ee50b47532a81ab36046241822d1ecb4e08e76d

### Commit Message
```
[PATCH] namei: change filename_parentat() calling conventions

Since commit 5c31b6cedb675 ("namei: saner calling conventions for
filename_parentat()") filename_parentat() had the following behavior WRT
the passed in struct filename *:

* On error the name is consumed (putname() is called on it);
* On success the name is returned back as the return value;

Now there is a need for filename_create() and filename_lookup() variants
that do not consume the passed filename, and following the same "consume
the name only on error" semantics is proven to be hard to reason about
and result in confusing code.

Hence this preparation change splits filename_parentat() into two: one
that always consumes the name and another that never consumes the name.
This will allow to implement two filename_create() variants in the same
way, and is a consistent and hopefully easier to reason about approach.

Link: https://lore.kernel.org/io-uring/CAOKbgA7MiqZAq3t-HDCpSGUFfco4hMA9ArAE-74fTpU+EkvKPw@mail.gmail.com/
Cc: Al Viro <viro@zeniv.linux.org.uk>
Cc: Christian Brauner <christian.brauner@ubuntu.com>
Acked-by: Linus Torvalds <torvalds@linux-foundation.org>
Signed-off-by: Dmitry Kadashev <dkadashev@gmail.com>
Link: https://lore.kernel.org/r/20210708063447.3556403-3-dkadashev@gmail.com
Signed-off-by: Jens Axboe <axboe@kernel.dk>
---
 fs/namei.c | 108 ++++++++++++++++++++++++++---------------------------
 1 file changed, 53 insertions(+), 55 deletions(-)
```

### File: `fs/namei.c`

**Changed lines:**
```diff
-static struct filename *filename_parentat(int dfd, struct filename *name,
+static int __filename_parentat(int dfd, struct filename *name,
-		return name;
+		return PTR_ERR(name);
-	} else {
-		putname(name);
-		name = ERR_PTR(retval);
-	return name;
+	return retval;
+}
+
+static int filename_parentat(int dfd, struct filename *name,
+				unsigned int flags, struct path *parent,
+				struct qstr *last, int *type)
+{
+	int retval = __filename_parentat(dfd, name, flags, parent, last, type);
+
+	putname(name);
+	return retval;
-	struct filename *filename;
-	int type;
+	int type, error;
-	filename = filename_parentat(AT_FDCWD, getname_kernel(name), 0, path,
+	error = filename_parentat(AT_FDCWD, getname_kernel(name), 0, path,
-	if (IS_ERR(filename))
-		return ERR_CAST(filename);
+	if (error)
+		return ERR_PTR(error);
-		putname(filename);
-	putname(filename);
-	name = filename_parentat(dfd, name, lookup_flags, path, &last, &type);
-	if (IS_ERR(name))
-		return ERR_CAST(name);
+	error = filename_parentat(dfd, name, lookup_flags, path, &last, &type);
+	if (error)
+		return ERR_PTR(error);
-	putname(name);
-	putname(name);
-	int error = 0;
+	int error;
-	name = filename_parentat(dfd, name, lookup_flags,
-				&path, &last, &type);
-	if (IS_ERR(name))
-		return PTR_ERR(name);
+	error = __filename_parentat(dfd, name, lookup_flags, &path, &last, &type);
+	if (error)
+		goto exit1;
-		goto exit1;
+		goto exit2;
-		goto exit1;
... (truncated)
```
