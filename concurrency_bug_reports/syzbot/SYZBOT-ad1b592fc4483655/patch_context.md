# Patch Context: SYZBOT-ad1b592fc4483655

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9ed46da14b9b9b2ad4edb3b0c545b6dbe5c00d39

### Commit Message
```
[PATCH] Add linux-next specific files for 20240412

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  371 ++
 Next/Trees        |  373 +++
 Next/merge.log    | 8168 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 8913 insertions(+)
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
+origin		00dcf5d862e86e57f5ce46344039f11bb1ad61f6
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	2f61e5f50dcb5e712a53c4c6627baacce484719d
+kbuild-current	89e5462bb5aee1e634a3d5bd41125809a929a486
+arc-current	ebfc2fd8873b4feb86f01835ad97282aede1e956
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	e3ba51ab24fddef79fc212f9840de54db8fd1685
+arm-soc-fixes	011d79ef1cfad701c2d8e7e80d8c77523af9c771
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	4cece764965020c22cff7665b18a012006359095
+sophgo-fixes	4cece764965020c22cff7665b18a012006359095
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	36ba64b4cbc6145103a0e3586ae7ef595bdef132
+s390-fixes	378ca2d2ad410a1cd5690d06b46c5e2297f4c8c0
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+net		2ae9a8972ce04046957f8af214509cebfd3bfb9c
+bpf		6648e613226e18897231ab5e42ffc29e63fa3365
+ipsec		bccb798e07f8bb8b91212fe8ed1e421685449076
+netfilter	6db5dc7b351b9569940cd1cf445e237c42cd6d27
+ipvs		7eaf837a4eb5f74561e2486972e7f5184b613f6e
+wireless	9ef369973cd2c97cce3388d2c0c7e3c056656e8a
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	b68e1acb5834ed1a2ad42d9d002815a8bae7c0b6
+sound-current	0b6f0ff01a4a8c1b66c600263465976d57dcc1a3
+sound-asoc-fixes	2e411e939da9557494a0d83eb2e50627d9ccb2af
+regmap-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+regulator-fixes	68adb581a39ae63a0ed082c47f01fbbe515efa0e
+spi-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+pci-current	302b84e84d108b878efc56ebfea09474159be56b
+driver-core.current	156539fd65019e8ed6b9fbac0583cf519cdbb227
+tty.current	1aa4ad4eb695bac1b0a7ba542a16d6833c9c8dd8
+usb.current	34b990e9bb54d20b9675ca9483be8668eed374d8
+usb-serial-fixes	d206a76d7d2726f3b096037f2079ce0bd3ba329b
+phy		47b3e2f3914ae5e8d9025d65ae5cffcbb54bc9c3
+staging.current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+iio-fixes	74a72baf204fd509bbe8b53eec35e39869d94341
+counter-current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+char-misc.current	ebaed6d4def877d2035786ff318379eb750044c8
+soundwire-fixes	63dc588e7af1392576071a1841298198c9cddee3
+thunderbolt-fixes	dcd12acaf384c30437fa5a9a1f71df06fc9835fd
+input-current	57ed9567e63b59350c21ae026635ae051e247abb
+crypto-current	5a7e89d3315d1be86aff8a8bf849023cda6547f7
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	72d7cb5c190befbb095bae7737e71560ec0fcaa6
+dmaengine-fixes	f221033f5c24659dc6ad7e5cf18fb1b075f4a8be
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+mtd-fixes	21c9fb611c25d5cd038f6fe485232e7884bb0b3d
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
+dmaengine-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vkoul/dmaengine.git#fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 12 Apr 2024 08:00:43 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  80% (3980/4940)
+HEAD is now at 9875c0beb8ad Merge tag 'media/v6.9-2' of git://git.kernel.org/pub/scm/linux/kernel/git/mchehab/linux-media
+Merging origin/master (00dcf5d862e8 Merge tag 'acpi-6.9-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/rafael/linux-pm)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9875c0beb8ad..00dcf5d862e8
+Fast-forward (no commit created; -m option ignored)
+ Documentation/filesystems/bcachefs/index.rst       |  11 +
+ Documentation/filesystems/index.rst                |   1 +
+ MAINTAINERS                                        |  12 +-
+ arch/loongarch/boot/dts/loongson-2k1000.dtsi       |   7 +
+ arch/loongarch/boot/dts/loongson-2k2000-ref.dts    |  33 +++
+ arch/loongarch/boot/dts/loongson-2k2000.dtsi       |  24 +-
+ arch/loongarch/include/asm/addrspace.h             |   1 +
+ arch/loongarch/include/asm/io.h                    |  20 +-
+ arch/loongarch/include/asm/kfence.h                |   9 +
+ arch/loongarch/include/asm/page.h                  |  26 ++-
+ arch/loongarch/mm/mmap.c                           |   4 +
+ arch/loongarch/mm/pgtable.c                        |   4 +-
+ drivers/acpi/scan.c                                |   3 +-
+ drivers/isdn/mISDN/socket.c                        |  10 +-
+ drivers/net/dsa/mt7530.c                           | 246 +++++++++++++++++----
+ drivers/net/dsa/mt7530.h                           |   6 +
+ drivers/net/ethernet/amazon/ena/ena_com.c          |   2 +-
+ drivers/net/ethernet/amazon/ena/ena_netdev.c       |  35 ++-
+ drivers/net/ethernet/amazon/ena/ena_xdp.c          |   4 +-
+ drivers/net/ethernet/amd/pds_core/core.c           |  13 +-
+ drivers/net/ethernet/amd/pds_core/core.h           |   2 +
+ drivers/net/ethernet/amd/pds_core/dev.c            |   3 +
+ drivers/net/ethernet/amd/pds_core/main.c           |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |   2 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt_ulp.c      |   6 +-
+ .../net/ethernet/marvell/octeontx2/af/rvu_nix.c    |  22 +-
+ drivers/net/ethernet/marvell/octeontx2/nic/qos.c   |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/ptp.h   |   8 +-
+ drivers/net/ethernet/mellanox/mlx5/core/en/qos.c   |  33 +--
+ drivers/net/ethernet/mellanox/mlx5/core/en/rqt.c   |   7 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/rqt.h   |   1 +
+ drivers/net/ethernet/mellanox/mlx5/core/en/selq.c  |   2 +
+ .../net/ethernet/mellanox/mlx5/core/en_ethtool.c   |  45 +++-
+ drivers/net/ethernet/mellanox/mlx5/core/en_main.c  |   2 -
+ drivers/net/ethernet/mellanox/mlx5/core/en_tx.c    |   7 +-
+ drivers/net/ethernet/mellanox/mlx5/core/eswitch.c  |   9 +-
+ .../ethernet/mellanox/mlx5/core/eswitch_offloads.c |  11 +
+ drivers/net/ethernet/mellanox/mlx5/core/fs_core.c  |  17 +-
+ drivers/net/ethernet/mellanox/mlx5/core/main.c     |  37 ++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240412
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=37641efaa3faa4b8292aba4bbd7d71c0b703a239

### Commit Message
```
[PATCH] hugetlb: check for anon_vma prior to folio allocation

Commit 9acad7ba3e25 ("hugetlb: use vmf_anon_prepare() instead of
anon_vma_prepare()") may bailout after allocating a folio if we do not
hold the mmap lock.  When this occurs, vmf_anon_prepare() will release the
vma lock.  Hugetlb then attempts to call restore_reserve_on_error(), which
depends on the vma lock being held.

We can move vmf_anon_prepare() prior to the folio allocation in order to
avoid calling restore_reserve_on_error() without the vma lock.

Link: https://lkml.kernel.org/r/ZiFqSrSRLhIV91og@fedora
Fixes: 9acad7ba3e25 ("hugetlb: use vmf_anon_prepare() instead of anon_vma_prepare()")
Reported-by: syzbot+ad1b592fc4483655438b@syzkaller.appspotmail.com
Signed-off-by: Vishal Moola (Oracle) <vishal.moola@gmail.com>
Cc: Muchun Song <muchun.song@linux.dev>
Cc: <stable@vger.kernel.org>
Signed-off-by: Andrew Morton <akpm@linux-foundation.org>
---
 mm/hugetlb.c | 11 +++++++----
 1 file changed, 7 insertions(+), 4 deletions(-)
```

### File: `mm/hugetlb.c`

**Changed lines:**
```diff
+		if (!(vma->vm_flags & VM_MAYSHARE)) {
+			ret = vmf_anon_prepare(vmf);
+			if (unlikely(ret))
+				goto out;
+		}
+
+				ret = VM_FAULT_SIGBUS;
-
-			ret = vmf_anon_prepare(vmf);
-			if (unlikely(ret))
-				goto backout_unlocked;
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm.git/commit/?id=96fca68c4fbf77a8185eb10f7557e23352732ea2

### Commit Message
```
[PATCH 1/2] SUNRPC: Fix rpcgss_context trace event acceptor field

The rpcgss_context trace event acceptor field is a dynamically sized
string that records the "data" parameter. But this parameter is also
dependent on the "len" field to determine the size of the data.

It needs to use __string_len() helper macro where the length can be passed
in. It also incorrectly uses strncpy() to save it instead of
__assign_str(). As these macros can change, it is not wise to open code
them in trace events.

As of commit c759e609030c ("tracing: Remove __assign_str_len()"),
__assign_str() can be used for both __string() and __string_len() fields.
Before that commit, __assign_str_len() is required to be used. This needs
to be noted for backporting. (In actuality, commit c1fa617caeb0 ("tracing:
Rework __assign_str() and __string() to not duplicate getting the string")
is the commit that makes __string_str_len() obsolete).

Cc: stable@vger.kernel.org
Fixes: 0c77668ddb4e ("SUNRPC: Introduce trace points in rpc_auth_gss.ko")
Signed-off-by: Steven Rostedt (Google) <rostedt@goodmis.org>
Signed-off-by: Chuck Lever <chuck.lever@oracle.com>
---
 include/trace/events/rpcgss.h | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `include/trace/events/rpcgss.h`

**Changed lines:**
```diff
-		__string(acceptor, data)
+		__string_len(acceptor, data, len)
-		strncpy(__get_str(acceptor), data, len);
+		__assign_str(acceptor, data);
```

### File: `fs/nfsd/nfs4xdr.c`

**Changed lines:**
```diff
+	DECLARE_BITMAP(attr_bitmap, ARRAY_SIZE(nfsd4_enc_fattr4_encode_ops));
+	u32 attrmask[3];
-	union {
-		u32		attrmask[3];
-		unsigned long	mask[2];
-	} u;
-	memset(&u, 0, sizeof(u));
-	u.attrmask[0] = bmval[0];
-	u.attrmask[1] = bmval[1];
-	u.attrmask[2] = bmval[2];
+	attrmask[0] = bmval[0];
+	attrmask[1] = bmval[1];
+	attrmask[2] = bmval[2];
-		status = fattr_handle_absent_fs(&u.attrmask[0], &u.attrmask[1],
-						&u.attrmask[2], &args.rdattr_err);
+		status = fattr_handle_absent_fs(&attrmask[0], &attrmask[1],
+						&attrmask[2], &args.rdattr_err);
-	if (u.attrmask[0] & (FATTR4_WORD0_CHANGE | FATTR4_WORD0_SIZE)) {
+	if (attrmask[0] & (FATTR4_WORD0_CHANGE | FATTR4_WORD0_SIZE)) {
-		u.attrmask[1] &= ~FATTR4_WORD1_TIME_CREATE;
-	if ((u.attrmask[0] & (FATTR4_WORD0_FILES_AVAIL | FATTR4_WORD0_FILES_FREE |
+		attrmask[1] &= ~FATTR4_WORD1_TIME_CREATE;
+	if ((attrmask[0] & (FATTR4_WORD0_FILES_AVAIL | FATTR4_WORD0_FILES_FREE |
-	    (u.attrmask[1] & (FATTR4_WORD1_SPACE_AVAIL | FATTR4_WORD1_SPACE_FREE |
+	    (attrmask[1] & (FATTR4_WORD1_SPACE_AVAIL | FATTR4_WORD1_SPACE_FREE |
-	if ((u.attrmask[0] & (FATTR4_WORD0_FILEHANDLE | FATTR4_WORD0_FSID)) &&
+	if ((attrmask[0] & (FATTR4_WORD0_FILEHANDLE | FATTR4_WORD0_FSID)) &&
-	if (u.attrmask[0] & FATTR4_WORD0_ACL) {
+	if (attrmask[0] & FATTR4_WORD0_ACL) {
-			u.attrmask[0] &= ~FATTR4_WORD0_ACL;
+			attrmask[0] &= ~FATTR4_WORD0_ACL;
-	if ((u.attrmask[2] & FATTR4_WORD2_SECURITY_LABEL) ||
-	     u.attrmask[0] & FATTR4_WORD0_SUPPORTED_ATTRS) {
+	if ((attrmask[2] & FATTR4_WORD2_SECURITY_LABEL) ||
+	     attrmask[0] & FATTR4_WORD0_SUPPORTED_ATTRS) {
-		if (u.attrmask[2] & FATTR4_WORD2_SECURITY_LABEL) {
+		if (attrmask[2] & FATTR4_WORD2_SECURITY_LABEL) {
-				u.attrmask[2] &= ~FATTR4_WORD2_SECURITY_LABEL;
+				attrmask[2] &= ~FATTR4_WORD2_SECURITY_LABEL;
-	status = nfsd4_encode_bitmap4(xdr, u.attrmask[0],
-				      u.attrmask[1], u.attrmask[2]);
+	status = nfsd4_encode_bitmap4(xdr, attrmask[0], attrmask[1],
+				      attrmask[2]);
-	for_each_set_bit(bit, (const unsigned long *)&u.mask,
+	bitmap_from_arr32(attr_bitmap, attrmask,
+			  ARRAY_SIZE(nfsd4_enc_fattr4_encode_ops));
+	for_each_set_bit(bit, attr_bitmap,
```
