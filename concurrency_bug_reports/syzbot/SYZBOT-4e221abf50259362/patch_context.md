# Patch Context: SYZBOT-4e221abf50259362

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=1357b2649c026b51353c84ddd32bc963e8999603

### Commit Message
```
[PATCH] Add linux-next specific files for 20250815

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  407 +++++
 Next/Trees        |  409 +++++
 Next/merge.log    | 4343 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5160 insertions(+)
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
+origin		24ea63ea387714634813359e2c8e0e6c36952f73
+fixes		89be9a83ccf1f88522317ce02f854f30d6115c41
+ext4-fixes	d0b3b7b22dfa1f4b515fd3a295b3fd958f9e81af
+vfs-brauner-fixes	542ede096e48436dbd70869640c0d88180565933
+fscrypt-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fsverity-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+btrfs-fixes	fc0b6e6a9e3f3311c872e2a08186dc3a794a0181
+vfs-fixes	33927f3d0ecdcff06326d6e4edb6166aed42811c
+erofs-fixes	0b96d9bed324a1c1b7d02bfb9596351ef178428d
+nfsd-fixes	bee47cb026e762841f3faece47b51f985e215edb
+v9fs-fixes	2014c95afecee3e76ca4a56956a936e23283f05b
+overlayfs-fixes	924577e4f6ca473de1528953a0e13505fae61d7b
+bcachefs	2b96d222bb473039e79892a4f81ee758166b8fba
+fscrypt		0e6608d4938eb209616e8673c95364bb2a7d55bd
+btrfs		4aedd19149995c3838690886dcc79e9f7d38fb22
+ceph		c6d08336aaddd78ba60dbc1325f93b28beb0cf1b
+cifs		0938b093b1ae525ca5822fcfadfc95b607dedf59
+configfs	c6b1908224593db76f77b904894cd51933559ae9
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		8e40210788636619404871df07445fa4590138b4
+erofs		df0ce6cefa453d2236381645e529a27ef2f0a573
+exfat		150e5bf74c983e2897dee3383186358189cf8ef2
+exportfs	adc218676eef25575469234709c2d87185ca223a
+ext3		17e58687367a5d9488106067112ef7dfb201d985
+ext4		9d98cf4632258720f18265a058e62fde120c0151
+f2fs		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fsverity	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+fuse		f0e84022479b4700609e874cf220b5d7d0363403
+gfs2		c98c793e4f6cc4b4f1f2e8d84d367a41fa072a3b
+jfs		856db37592021e9155384094e331e2d4589f28b1
+ksmbd		db8a2fbcccdbefb19e84e6ed09e371dedcf9ed49
+nfs		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+nfs-anna	38074de35b015df5623f524d6f2b49a0cd395c40
+nfsd		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+ntfs3		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+orangefs	2138e89cb066b40386b1d9ddd61253347d356474
+overlayfs	6f9ccdad0feaef58b05f07e0fc9d31004147177c
+ubifs		99dbb2a1bd661418be33b1ff1462c09b7d2221cf
+v9fs		4210030d8bc4834fcb774babc458d02a2432ee76
+v9fs-ericvh	2014c95afecee3e76ca4a56956a936e23283f05b
+xfs		f76823e3b284aae30797fded988a807eab2da246
+zonefs		a42938e80357a13f8b8592111e63f2e33a919863
+vfs-brauner	0eeabb222c2a45ace6409deebbbcdea9fc97f4a1
+vfs		8f5ae30d69d7543eee0d70083daf4de8fe15d585
+mm-hotfixes	7acd464fb7ad412d167efee9ad7ba648b4a173d7
+fs-current	00768c5058fbc0d34f2cfc5505cac381bfb7f238
+kbuild-current	8f5ae30d69d7543eee0d70083daf4de8fe15d585
+arc-current	d7b8f8e20813f0179d8ef519541a3527e7661d3a
... (truncated)
```

### File: `Next/Trees`

**Changed lines:**
```diff
+Trees included into this release:
+
+Name		Url
+----		---
+origin		https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git#master
+fixes		../next-fixes#fixes
+ext4-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
+vfs-brauner-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	https://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	https://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+bcachefs	git://evilpiepirate.org/bcachefs.git#for-next
+fscrypt		https://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+btrfs		https://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		https://github.com/ceph/ceph-client.git#master
+cifs		git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	https://git.kernel.org/pub/scm/linux/kernel/git/a.hindborg/linux.git#configfs-next
+ecryptfs	https://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
+dlm		https://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		https://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux.git#exportfs-next
+ext3		https://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		https://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		https://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	https://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		https://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		https://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		https://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		https://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	https://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux.git#for-next
+overlayfs	https://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		https://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		https://github.com/martinetd/linux#9p-next
+v9fs-ericvh	https://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		https://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		https://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+vfs-brauner	https://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
+vfs		https://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#for-next
+mm-hotfixes	https://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm#mm-hotfixes-unstable
+fs-current	linux-next
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 15 Aug 2025 09:07:07 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at dfc0f6373094 Merge tag 'erofs-for-6.17-rc2-fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs
+Merging origin/master (24ea63ea3877 Merge tag 'acpi-6.17-rc2' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'master' of https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating dfc0f6373094..24ea63ea3877
+Fast-forward (no commit created; -m option ignored)
+ .../devicetree/bindings/net/thead,th1520-gmac.yaml |  6 +-
+ Documentation/networking/ip-sysctl.rst             |  2 +-
+ MAINTAINERS                                        |  9 +--
+ arch/riscv/boot/dts/thead/th1520.dtsi              | 10 ++--
+ drivers/acpi/ec.c                                  | 10 +++-
+ drivers/acpi/processor_perflib.c                   |  5 +-
+ drivers/cpufreq/intel_pstate.c                     |  1 +
+ drivers/cpuidle/governors/menu.c                   | 21 +++++--
+ drivers/idle/intel_idle.c                          |  2 +-
+ drivers/net/dsa/microchip/ksz8.c                   | 20 ++++---
+ drivers/net/dsa/microchip/ksz_common.c             |  1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          | 21 +++++--
+ drivers/net/ethernet/hisilicon/hibmcge/hbg_err.c   | 14 ++---
+ drivers/net/ethernet/hisilicon/hibmcge/hbg_hw.c    | 15 ++++-
+ drivers/net/ethernet/hisilicon/hibmcge/hbg_txrx.h  |  7 ++-
+ drivers/net/ethernet/intel/ixgbe/devlink/devlink.c |  1 +
+ .../ethernet/stmicro/stmmac/dwmac-dwc-qos-eth.c    | 13 +----
+ drivers/net/ethernet/stmicro/stmmac/dwmac-rk.c     |  6 +-
+ drivers/net/ethernet/stmicro/stmmac/dwmac-thead.c  | 14 +++++
+ drivers/net/ethernet/ti/icssg/icss_iep.c           |  3 +-
+ drivers/net/ethernet/ti/icssg/icssg_prueth.c       |  6 ++
+ drivers/net/hamradio/bpqether.c                    |  2 +-
+ drivers/net/hyperv/hyperv_net.h                    |  3 +
+ drivers/net/hyperv/netvsc_drv.c                    | 29 +++++++++-
+ drivers/net/netdevsim/netdev.c                     | 10 +++-
+ drivers/net/phy/mdio_bus.c                         |  1 +
+ drivers/net/phy/mdio_bus_provider.c                |  3 -
+ drivers/net/phy/nxp-c45-tja11xx.c                  | 23 ++++----
+ drivers/net/usb/asix_devices.c                     |  1 +
+ drivers/net/usb/qmi_wwan.c                         |  1 +
+ drivers/net/wan/lapbether.c                        |  2 +-
+ drivers/ptp/ptp_private.h                          |  5 ++
+ drivers/ptp/ptp_vclock.c                           |  7 +++
+ include/linux/netdevice.h                          |  5 +-
+ include/net/devlink.h                              |  6 +-
+ include/net/ip_vs.h                                | 13 +++++
+ include/net/kcm.h                                  |  1 -
+ include/net/page_pool/types.h                      |  2 +
+ kernel/kthread.c                                   |  1 +
+ lib/ref_tracker.c                                  |  2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20250815
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=d50dabff4d1f2c815b2faf184f5d6db40596e2cc

### Commit Message
```
[PATCH] mm/mremap: catch invalid multi VMA moves earlier

Previously, any attempt to solely move a VMA would require that the
span specified reside within the span of that single VMA, with no gaps
before or afterwards.

After commit d23cb648e365 ("mm/mremap: permit mremap() move of multiple
VMAs"), the multi VMA move permitted a gap to exist only after VMAs.
This was done to provide maximum flexibility.

However, We have consequently permitted this behaviour for the move of
a single VMA including those not eligible for multi VMA move.

The change introduced here means that we no longer permit non-eligible
VMAs from being moved in this way.

This is consistent, as it means all eligible VMA moves are treated the
same, and all non-eligible moves are treated as they were before.

This change does not break previous behaviour, which equally would have
disallowed such a move (only in all cases).

Link: https://lkml.kernel.org/r/2b5aad5681573be85b5b8fac61399af6fb6b68b6.1754218667.git.lorenzo.stoakes@oracle.com
Signed-off-by: Lorenzo Stoakes <lorenzo.stoakes@oracle.com>
Reviewed-by: Vlastimil Babka <vbabka@suse.cz>
Cc: David Hildenbrand <david@redhat.com>
Cc: Jann Horn <jannh@google.com>
Cc: Liam Howlett <liam.howlett@oracle.com>
Cc: Michal Hocko <mhocko@suse.com>
Cc: Mike Rapoport <rppt@kernel.org>
Cc: Suren Baghdasaryan <surenb@google.com>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 mm/mremap.c | 20 ++++++++++++--------
 1 file changed, 12 insertions(+), 8 deletions(-)
```

### File: `mm/mremap.c`

**Changed lines:**
```diff
-	bool allowed = true, seen_vma = false;
+	bool seen_vma = false;
+
-		if (!allowed)
-			return -EFAULT;
-
-		allowed = vma_multi_allowed(vma);
-		if (seen_vma && !allowed)
-			return -EFAULT;
+		if (!vma_multi_allowed(vma)) {
+			/* This is not the first VMA, abort immediately. */
+			if (seen_vma)
+				return -EFAULT;
+			/* This is the first, but there are more, abort. */
+			if (vma->vm_end < end)
+				return -EFAULT;
+		}
-			VM_WARN_ON_ONCE(allowed && res_vma != new_addr);
+			VM_WARN_ON_ONCE(vma_multi_allowed(vma) &&
+					res_vma != new_addr);
```
