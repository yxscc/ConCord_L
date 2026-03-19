# Patch Context: SYZBOT-c300ab283ba3bc07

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
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5be63fc19fcaa4c236b307420483578a56986a37

### Commit Message
```
[PATCH] Linux 6.11-rc5

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc4
+EXTRAVERSION = -rc5
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d537ae43f8a107761fb5a85c3f0cfce5ca79bcb1

### Commit Message
```
[PATCH 1/3] gpio: vf610: mask the gpio irq in system suspend and
 support wakeup

Add flag IRQCHIP_MASK_ON_SUSPEND to make sure gpio irq is masked on
suspend, if lack this flag, current irq arctitecture will not mask
the irq, and these unmasked gpio irq will wrongly wakeup the system
even they are not config as wakeup source.

Also add flag IRQCHIP_ENABLE_WAKEUP_ON_SUSPEND to make sure the gpio
irq which is configed as wakeup source can work as expect.

Fixes: 7f2691a19627 ("gpio: vf610: add gpiolib/IRQ chip driver for Vybrid")
Signed-off-by: Haibo Chen <haibo.chen@nxp.com>
Signed-off-by: Bartosz Golaszewski <bartosz.golaszewski@linaro.org>
---
 drivers/gpio/gpio-vf610.c | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

### File: `drivers/gpio/gpio-vf610.c`

**Changed lines:**
```diff
-	.flags = IRQCHIP_IMMUTABLE,
+	.flags = IRQCHIP_IMMUTABLE | IRQCHIP_MASK_ON_SUSPEND
+			| IRQCHIP_ENABLE_WAKEUP_ON_SUSPEND,
```

### File: `drivers/gpio/gpio-vf610.c`

**Changed lines:**
```diff
+	vf610_gpio_set(chip, gpio, value);
+
-	vf610_gpio_set(chip, gpio, value);
-
```

### File: `drivers/gpio/gpiolib-acpi.c`

**Changed lines:**
```diff
+	memset(&lookup, 0, sizeof(lookup));
```

## Section 4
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

## Section 5
- **Source**: https://github.com/Paragon-Software-Group/linux-ntfs3/commit/d57431c6f511bf020e474026d9f3123d7bfbea8c

### Commit Message
```
[PATCH] fs/ntfs3: Do copy_to_user out of run_lock

In order not to call copy_to_user (from fiemap_fill_next_extent)
we allocate memory in the kernel, fill it and copy it to user memory
after up_read(run_lock).

Reported-by: syzbot+36bb70085ef6edc2ebb9@syzkaller.appspotmail.com
Signed-off-by: Konstantin Komarov <almaz.alexandrovich@paragon-software.com>
---
 fs/ntfs3/frecord.c | 75 ++++++++++++++++++++++++++++++++++++++++++++--
 1 file changed, 72 insertions(+), 3 deletions(-)
```

### File: `fs/ntfs3/frecord.c`

**Changed lines:**
```diff
+/*
+ * fiemap_fill_next_extent_k - a copy of fiemap_fill_next_extent
+ * but it accepts kernel address for fi_extents_start
+ */
+static int fiemap_fill_next_extent_k(struct fiemap_extent_info *fieinfo,
+				     u64 logical, u64 phys, u64 len, u32 flags)
+{
+	struct fiemap_extent extent;
+	struct fiemap_extent __user *dest = fieinfo->fi_extents_start;
+
+	/* only count the extents */
+	if (fieinfo->fi_extents_max == 0) {
+		fieinfo->fi_extents_mapped++;
+		return (flags & FIEMAP_EXTENT_LAST) ? 1 : 0;
+	}
+
+	if (fieinfo->fi_extents_mapped >= fieinfo->fi_extents_max)
+		return 1;
+
+	if (flags & FIEMAP_EXTENT_DELALLOC)
+		flags |= FIEMAP_EXTENT_UNKNOWN;
+	if (flags & FIEMAP_EXTENT_DATA_ENCRYPTED)
+		flags |= FIEMAP_EXTENT_ENCODED;
+	if (flags & (FIEMAP_EXTENT_DATA_TAIL | FIEMAP_EXTENT_DATA_INLINE))
+		flags |= FIEMAP_EXTENT_NOT_ALIGNED;
+
+	memset(&extent, 0, sizeof(extent));
+	extent.fe_logical = logical;
+	extent.fe_physical = phys;
+	extent.fe_length = len;
+	extent.fe_flags = flags;
+
+	dest += fieinfo->fi_extents_mapped;
+	memcpy(dest, &extent, sizeof(extent));
+
+	fieinfo->fi_extents_mapped++;
+	if (fieinfo->fi_extents_mapped == fieinfo->fi_extents_max)
+		return 1;
+	return (flags & FIEMAP_EXTENT_LAST) ? 1 : 0;
+}
+
+	struct fiemap_extent __user *fe_u = fieinfo->fi_extents_start;
+	struct fiemap_extent *fe_k = NULL;
+	/*
+	 * To avoid lock problems replace pointer to user memory by pointer to kernel memory.
+	 */
+	fe_k = kmalloc_array(fieinfo->fi_extents_max,
+			     sizeof(struct fiemap_extent),
+			     GFP_NOFS | __GFP_ZERO);
+	if (!fe_k) {
... (truncated)
```

## Section 6
- **Source**: https://github.com/Paragon-Software-Group/linux-ntfs3/commit/7529036a025ad8bbd664f3aad8bd726e664a6db7

### Commit Message
```
[PATCH] fs/ntfs3: Rename ntfs3_setattr into ntfs_setattr

Aligning names to a single naming convention.

Signed-off-by: Konstantin Komarov <almaz.alexandrovich@paragon-software.com>
---
 fs/ntfs3/file.c    | 8 ++++----
 fs/ntfs3/inode.c   | 2 +-
 fs/ntfs3/namei.c   | 4 ++--
 fs/ntfs3/ntfs_fs.h | 4 ++--
 fs/ntfs3/xattr.c   | 2 +-
 5 files changed, 10 insertions(+), 10 deletions(-)
```

### File: `fs/ntfs3/file.c`

**Changed lines:**
```diff
- * ntfs3_setattr - inode_operations::setattr
+ * ntfs_setattr - inode_operations::setattr
-int ntfs3_setattr(struct mnt_idmap *idmap, struct dentry *dentry,
-		  struct iattr *attr)
+int ntfs_setattr(struct mnt_idmap *idmap, struct dentry *dentry,
+		 struct iattr *attr)
-	.setattr	= ntfs3_setattr,
+	.setattr	= ntfs_setattr,
```

### File: `fs/ntfs3/inode.c`

**Changed lines:**
```diff
-	.setattr	= ntfs3_setattr,
+	.setattr	= ntfs_setattr,
```

### File: `fs/ntfs3/namei.c`

**Changed lines:**
```diff
-	.setattr	= ntfs3_setattr,
+	.setattr	= ntfs_setattr,
-	.setattr	= ntfs3_setattr,
+	.setattr	= ntfs_setattr,
```

### File: `fs/ntfs3/ntfs_fs.h`

**Changed lines:**
```diff
-int ntfs3_setattr(struct mnt_idmap *idmap, struct dentry *dentry,
-		  struct iattr *attr);
+int ntfs_setattr(struct mnt_idmap *idmap, struct dentry *dentry,
+		 struct iattr *attr);
```

### File: `fs/ntfs3/xattr.c`

**Changed lines:**
```diff
- * ntfs_acl_chmod - Helper for ntfs3_setattr().
+ * ntfs_acl_chmod - Helper for ntfs_setattr().
```

## Section 7
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9d1ddab261f3e2af7c384dc02238784ce0cf9f98

### Commit Message
```
[PATCH 1/4] cifs: Fix reacquisition of volume cookie on still-live
 connection

During mount, cifs_mount_get_tcon() gets a tcon resource connection record
and then attaches an fscache volume cookie to it.  However, it does this
irrespective of whether or not the tcon returned from cifs_get_tcon() is a
new record or one that's already in use.  This leads to a warning about a
volume cookie collision and a leaked volume cookie because tcon->fscache
gets reset.

Fix this be adding a mutex and a "we've already tried this" flag and only
doing it once for the lifetime of the tcon.

[!] Note: Looking at cifs_mount_get_tcon(), a more general solution may
actually be required.  Reacquiring the volume cookie isn't the only thing
that function does: it also partially reinitialises the tcon record without
any locking - which may cause live filesystem ops already using the tcon
through a previous mount to malfunction.

This can be reproduced simply by something like:

    mount //example.com/test /xfstest.test -o user=shares,pass=xxx,fsc
    mount //example.com/test /mnt -o user=shares,pass=xxx,fsc

Fixes: 70431bfd825d ("cifs: Support fscache indexing rewrite")
Signed-off-by: David Howells <dhowells@redhat.com>
Acked-by: Paulo Alcantara (Red Hat) <pc@manguebit.com>
cc: Shyam Prasad N <sprasad@microsoft.com>
cc: linux-cifs@vger.kernel.org
cc: linux-fsdevel@vger.kernel.org
Signed-off-by: Steve French <stfrench@microsoft.com>
---
 fs/smb/client/cifsglob.h |  2 ++
 fs/smb/client/fscache.c  | 13 +++++++++++++
 fs/smb/client/misc.c     |  3 +++
 3 files changed, 18 insertions(+)
```

### File: `fs/smb/client/cifsglob.h`

**Changed lines:**
```diff
+	bool fscache_acquired;		/* T if we've tried acquiring a cookie */
+	struct mutex fscache_lock;	/* Prevent regetting a cookie */
```

### File: `fs/smb/client/fscache.c`

**Changed lines:**
```diff
+	if (tcon->fscache_acquired)
+		return 0;
+
+	mutex_lock(&tcon->fscache_lock);
+	if (tcon->fscache_acquired) {
+		mutex_unlock(&tcon->fscache_lock);
+		return 0;
+	}
+	tcon->fscache_acquired = true;
+
+		mutex_unlock(&tcon->fscache_lock);
+		mutex_unlock(&tcon->fscache_lock);
+	mutex_unlock(&tcon->fscache_lock);
```

### File: `fs/smb/client/misc.c`

**Changed lines:**
```diff
+#ifdef CONFIG_CIFS_FSCACHE
+	mutex_init(&ret_buf->fscache_lock);
+#endif
```

### File: `fs/smb/client/cifsfs.c`

**Changed lines:**
```diff
+	trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+			    netfs_trace_tcon_ref_see_umount);
```

### File: `fs/smb/client/cifsglob.h`

**Changed lines:**
```diff
+	int debug_id;		/* Debugging for tracing */
```

### File: `fs/smb/client/cifsproto.h`

**Changed lines:**
```diff
-extern void cifs_put_tcon(struct cifs_tcon *tcon);
+extern void cifs_put_tcon(struct cifs_tcon *tcon, enum smb3_tcon_ref_trace trace);
-extern struct cifs_tcon *tcon_info_alloc(bool dir_leases_enabled);
-extern void tconInfoFree(struct cifs_tcon *);
+extern struct cifs_tcon *tcon_info_alloc(bool dir_leases_enabled,
+					 enum smb3_tcon_ref_trace trace);
+extern void tconInfoFree(struct cifs_tcon *tcon, enum smb3_tcon_ref_trace trace);
-struct super_block *cifs_get_tcon_super(struct cifs_tcon *tcon);
-void cifs_put_tcon_super(struct super_block *sb);
```

### File: `fs/smb/client/connect.c`

**Changed lines:**
```diff
-	tcon = tcon_info_alloc(false);
+	tcon = tcon_info_alloc(false, netfs_trace_tcon_ref_new_ipc);
-		tconInfoFree(tcon);
+		tconInfoFree(tcon, netfs_trace_tcon_ref_free_ipc_fail);
-	tconInfoFree(tcon);
+	tconInfoFree(tcon, netfs_trace_tcon_ref_free_ipc);
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_get_find);
-cifs_put_tcon(struct cifs_tcon *tcon)
+cifs_put_tcon(struct cifs_tcon *tcon, enum smb3_tcon_ref_trace trace)
+	trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count - 1, trace);
-	tconInfoFree(tcon);
+	tconInfoFree(tcon, netfs_trace_tcon_ref_free);
-	tcon = tcon_info_alloc(!nohandlecache);
+	tcon = tcon_info_alloc(!nohandlecache, netfs_trace_tcon_ref_new);
-	tconInfoFree(tcon);
+	tconInfoFree(tcon, netfs_trace_tcon_ref_free_fail);
-		cifs_put_tcon(tlink_tcon(tlink));
+		cifs_put_tcon(tlink_tcon(tlink), netfs_trace_tcon_ref_put_tlink);
-		cifs_put_tcon(mnt_ctx->tcon);
+		cifs_put_tcon(mnt_ctx->tcon, netfs_trace_tcon_ref_put_mnt_ctx);
```

### File: `fs/smb/client/fscache.c`

**Changed lines:**
```diff
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_see_fscache_collision);
+	} else {
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_see_fscache_okay);
+	trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+			    netfs_trace_tcon_ref_see_fscache_relinq);
```

### File: `fs/smb/client/misc.c`

**Changed lines:**
```diff
-tcon_info_alloc(bool dir_leases_enabled)
+tcon_info_alloc(bool dir_leases_enabled, enum smb3_tcon_ref_trace trace)
+	static atomic_t tcon_debug_id;
-	++ret_buf->tc_count;
+	ret_buf->debug_id = atomic_inc_return(&tcon_debug_id);
+	ret_buf->tc_count = 1;
+	trace_smb3_tcon_ref(ret_buf->debug_id, ret_buf->tc_count, trace);
-tconInfoFree(struct cifs_tcon *tcon)
+tconInfoFree(struct cifs_tcon *tcon, enum smb3_tcon_ref_trace trace)
+	trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count, trace);
```

### File: `fs/smb/client/smb2misc.c`

**Changed lines:**
```diff
-	cifs_put_tcon(tcon);
+	cifs_put_tcon(tcon, netfs_trace_tcon_ref_put_cancelled_close_fid);
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_see_cancelled_close);
+	trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+			    netfs_trace_tcon_ref_get_cancelled_close);
-		cifs_put_tcon(tcon);
+		cifs_put_tcon(tcon, netfs_trace_tcon_ref_put_cancelled_close);
-		cifs_put_tcon(tcon);
+		cifs_put_tcon(tcon, netfs_trace_tcon_ref_put_cancelled_mid);
```

### File: `fs/smb/client/smb2ops.c`

**Changed lines:**
```diff
-		if (tcon)
+		if (tcon) {
+			trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+					    netfs_trace_tcon_ref_get_dfs_refer);
+		}
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_dec_dfs_refer);
```

### File: `fs/smb/client/smb2pdu.c`

**Changed lines:**
```diff
+				trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+						    netfs_trace_tcon_ref_get_reconnect_server);
-			cifs_put_tcon(tcon);
+			cifs_put_tcon(tcon, netfs_trace_tcon_ref_put_reconnect_server);
-	tcon = tcon_info_alloc(false);
+	tcon = tcon_info_alloc(false, netfs_trace_tcon_ref_new_reconnect_server);
-	tconInfoFree(tcon);
+	tconInfoFree(tcon, netfs_trace_tcon_ref_free_reconnect_server);
```

### File: `fs/smb/client/smb2transport.c`

**Changed lines:**
```diff
+		trace_smb3_tcon_ref(tcon->debug_id, tcon->tc_count,
+				    netfs_trace_tcon_ref_get_find_sess_tcon);
```

### File: `fs/smb/client/trace.h`

**Changed lines:**
```diff
+ *
+ * Please use this 3-part article as a reference for writing new tracepoints:
+ * https://lwn.net/Articles/379903/
- * Please use this 3-part article as a reference for writing new tracepoints:
- * https://lwn.net/Articles/379903/
+ * Specify enums for tracing information.
+ */
+#define smb3_tcon_ref_traces					      \
+	EM(netfs_trace_tcon_ref_dec_dfs_refer,		"DEC DfsRef") \
+	EM(netfs_trace_tcon_ref_free,			"FRE       ") \
+	EM(netfs_trace_tcon_ref_free_fail,		"FRE Fail  ") \
+	EM(netfs_trace_tcon_ref_free_ipc,		"FRE Ipc   ") \
+	EM(netfs_trace_tcon_ref_free_ipc_fail,		"FRE Ipc-F ") \
+	EM(netfs_trace_tcon_ref_free_reconnect_server,	"FRE Reconn") \
+	EM(netfs_trace_tcon_ref_get_cancelled_close,	"GET Cn-Cls") \
+	EM(netfs_trace_tcon_ref_get_dfs_refer,		"GET DfsRef") \
+	EM(netfs_trace_tcon_ref_get_find,		"GET Find  ") \
+	EM(netfs_trace_tcon_ref_get_find_sess_tcon,	"GET FndSes") \
+	EM(netfs_trace_tcon_ref_get_reconnect_server,	"GET Reconn") \
+	EM(netfs_trace_tcon_ref_new,			"NEW       ") \
+	EM(netfs_trace_tcon_ref_new_ipc,		"NEW Ipc   ") \
+	EM(netfs_trace_tcon_ref_new_reconnect_server,	"NEW Reconn") \
+	EM(netfs_trace_tcon_ref_put_cancelled_close,	"PUT Cn-Cls") \
+	EM(netfs_trace_tcon_ref_put_cancelled_close_fid, "PUT Cn-Fid") \
+	EM(netfs_trace_tcon_ref_put_cancelled_mid,	"PUT Cn-Mid") \
+	EM(netfs_trace_tcon_ref_put_mnt_ctx,		"PUT MntCtx") \
+	EM(netfs_trace_tcon_ref_put_reconnect_server,	"PUT Reconn") \
+	EM(netfs_trace_tcon_ref_put_tlink,		"PUT Tlink ") \
+	EM(netfs_trace_tcon_ref_see_cancelled_close,	"SEE Cn-Cls") \
+	EM(netfs_trace_tcon_ref_see_fscache_collision,	"SEE FV-CO!") \
+	EM(netfs_trace_tcon_ref_see_fscache_okay,	"SEE FV-Ok ") \
+	EM(netfs_trace_tcon_ref_see_fscache_relinq,	"SEE FV-Rlq") \
+	E_(netfs_trace_tcon_ref_see_umount,		"SEE Umount")
+
+#undef EM
+#undef E_
+
+/*
+ * Define those tracing enums.
+ */
+#ifndef __SMB3_DECLARE_TRACE_ENUMS_ONCE_ONLY
+#define __SMB3_DECLARE_TRACE_ENUMS_ONCE_ONLY
+
+#define EM(a, b) a,
+#define E_(a, b) a
+
+enum smb3_tcon_ref_trace { smb3_tcon_ref_traces } __mode(byte);
+
+#undef EM
+#undef E_
... (truncated)
```

### File: `fs/smb/client/cifsfs.c`

**Changed lines:**
```diff
+	cifs_inode->lease_granted = false;
```

### File: `fs/smb/client/fs_context.c`

**Changed lines:**
```diff
+	if (ctx->uid_specified && !ctx->forceuid_specified) {
+		ctx->override_uid = 1;
+		pr_notice("enabling forceuid mount option implicitly because uid= option is specified\n");
+	}
+
+	if (ctx->gid_specified && !ctx->forcegid_specified) {
+		ctx->override_gid = 1;
+		pr_notice("enabling forcegid mount option implicitly because gid= option is specified\n");
+	}
+
+		ctx->forceuid_specified = true;
+		ctx->forcegid_specified = true;
```

### File: `fs/smb/client/fs_context.h`

**Changed lines:**
```diff
+	bool forceuid_specified;
+	bool forcegid_specified;
```
