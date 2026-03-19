# Patch Context: SYZBOT-c041b4ce3a6dfd1e

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=d18d3f0a24fc4a3513495892ab1a3753628b341b

### Commit Message
```
[PATCH] l2tp: replace hlist with simple list for per-tunnel session
 list

The per-tunnel session list is no longer used by the
datapath. However, we still need a list of sessions in the tunnel for
l2tp_session_get_nth, which is used by management code. (An
alternative might be to walk each session IDR list, matching only
sessions of a given tunnel.)

Replace the per-tunnel hlist with a per-tunnel list. In functions
which walk a list of sessions of a tunnel, walk this list instead.

Signed-off-by: James Chapman <jchapman@katalix.com>
Reviewed-by: Tom Parkin <tparkin@katalix.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/l2tp/l2tp_core.c    | 109 ++++++++++++++--------------------------
 net/l2tp/l2tp_core.h    |  19 +++----
 net/l2tp/l2tp_debugfs.c |  13 ++---
 3 files changed, 50 insertions(+), 91 deletions(-)
```

### File: `net/l2tp/l2tp_core.c`

**Changed lines:**
```diff
-#include <linux/hash.h>
-/* Session hash list.
- * The session_id SHOULD be random according to RFC2661, but several
- * L2TP implementations (Cisco and Microsoft) use incrementing
- * session_ids.  So we do a real hash on the session_id, rather than a
- * simple bitmask.
- */
-static inline struct hlist_head *
-l2tp_session_id_hash(struct l2tp_tunnel *tunnel, u32 session_id)
-{
-	return &tunnel->session_hlist[hash_32(session_id, L2TP_HASH_BITS)];
-}
-
-	int hash;
-	for (hash = 0; hash < L2TP_HASH_SIZE; hash++) {
-		hlist_for_each_entry_rcu(session, &tunnel->session_hlist[hash], hlist) {
-			if (++count > nth) {
-				l2tp_session_inc_refcount(session);
-				rcu_read_unlock_bh();
-				return session;
-			}
+	list_for_each_entry_rcu(session, &tunnel->session_list, list) {
+		if (++count > nth) {
+			l2tp_session_inc_refcount(session);
+			rcu_read_unlock_bh();
+			return session;
-
-	unsigned long session_id, tmp;
+	unsigned long tunnel_id, tmp;
+	struct l2tp_tunnel *tunnel;
-	idr_for_each_entry_ul(&pn->l2tp_v3_session_idr, session, tmp, session_id) {
-		if (session) {
-			if (!strcmp(session->ifname, ifname)) {
-				l2tp_session_inc_refcount(session);
-				rcu_read_unlock_bh();
-
-				return session;
+	idr_for_each_entry_ul(&pn->l2tp_tunnel_idr, tunnel, tmp, tunnel_id) {
+		if (tunnel) {
+			list_for_each_entry_rcu(session, &tunnel->session_list, list) {
+				if (!strcmp(session->ifname, ifname)) {
+					l2tp_session_inc_refcount(session);
+					rcu_read_unlock_bh();
+
+					return session;
+				}
-
-	struct l2tp_session *session_walk;
-	struct hlist_head *head;
-	head = l2tp_session_id_hash(tunnel, session->session_id);
... (truncated)
```

### File: `net/l2tp/l2tp_core.h`

**Changed lines:**
```diff
-/* Per tunnel session hash table size */
-#define L2TP_HASH_BITS	4
-#define L2TP_HASH_SIZE	BIT(L2TP_HASH_BITS)
-
- * Is linked into a per-tunnel session hashlist; and in the case of an L2TPv3 session into
- * an additional per-net ("global") hashlist.
+ * Is linked into a per-tunnel session list and a per-net ("global") IDR tree.
+	struct list_head	list;		/* per-tunnel list node */
-	 * The callback is called by core after unhashing the session and purging its
+	 * The callback is called by core after unlisting the session and purging its
- * Maintains a hashlist of sessions belonging to the tunnel instance.
+ * Maintains a list of sessions belonging to the tunnel instance.
-	spinlock_t		hlist_lock;	/* write-protection for session_hlist */
+	spinlock_t		list_lock;	/* write-protection for session_list */
-						 * new sessions. Protected by hlist_lock.
+						 * new sessions. Protected by list_lock.
-	struct hlist_head	session_hlist[L2TP_HASH_SIZE];
-						/* hashed list of sessions, hashed by id */
+	struct list_head	session_list;	/* list of sessions */
```

### File: `net/l2tp/l2tp_debugfs.c`

**Changed lines:**
```diff
-	int hash;
-	for (hash = 0; hash < L2TP_HASH_SIZE; hash++) {
-		hlist_for_each_entry_rcu(session, &tunnel->session_hlist[hash], hlist) {
-			/* Session ID of zero is a dummy/reserved value used by pppol2tp */
-			if (session->session_id == 0)
-				continue;
+	list_for_each_entry_rcu(session, &tunnel->session_list, list) {
+		/* Session ID of zero is a dummy/reserved value used by pppol2tp */
+		if (session->session_id == 0)
+			continue;
-			session_count++;
-		}
+		session_count++;
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=185d72112b951404968cfaa9f77cd9ee19207205

### Commit Message
```
[PATCH] net: xilinx: axienet: Enable multicast by default

We support multicast addresses, so enable it by default.

Signed-off-by: Sean Anderson <sean.anderson@linux.dev>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/ethernet/xilinx/xilinx_axienet_main.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `drivers/net/ethernet/xilinx/xilinx_axienet_main.c`

**Changed lines:**
```diff
-	ndev->flags &= ~IFF_MULTICAST;  /* clear multicast */
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/netdev/net-next.git/commit/?id=185d72112b951404968cfaa9f77cd9ee19207205

### Commit Message
```
[PATCH] net: xilinx: axienet: Enable multicast by default

We support multicast addresses, so enable it by default.

Signed-off-by: Sean Anderson <sean.anderson@linux.dev>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/ethernet/xilinx/xilinx_axienet_main.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `drivers/net/ethernet/xilinx/xilinx_axienet_main.c`

**Changed lines:**
```diff
-	ndev->flags &= ~IFF_MULTICAST;  /* clear multicast */
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=185d72112b951404968cfaa9f77cd9ee19207205

### Commit Message
```
[PATCH] net: xilinx: axienet: Enable multicast by default

We support multicast addresses, so enable it by default.

Signed-off-by: Sean Anderson <sean.anderson@linux.dev>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/ethernet/xilinx/xilinx_axienet_main.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `drivers/net/ethernet/xilinx/xilinx_axienet_main.c`

**Changed lines:**
```diff
-	ndev->flags &= ~IFF_MULTICAST;  /* clear multicast */
```

## Section 5
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f76698bd9a8ca01d3581236082d786e9a6b72bb7

### Commit Message
```
[PATCH] Add linux-next specific files for 20240621

Signed-off-by: Mark Brown <broonie@kernel.org>
---
 Next/SHA1s        |   380 ++
 Next/Trees        |   382 ++
 Next/merge.log    | 11358 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12121 insertions(+)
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
+origin		50736169ecc8387247fe6a00932852ce7b057083
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	375f3ad79c477af927dad0c388e864cd30089a99
+vfs-brauner-fixes	7d1cf5e624ef5d81b933e8b7f4927531166c0f7a
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+btrfs-fixes	dbaa36ca6e1edf0ebae00493fb18204eae1525f2
+vfs-fixes	bba1f6758a9ec90c1adac5dcf78f8a15f1bad65b
+erofs-fixes	7af2ae1b1531feab5d38ec9c8f472dc6cceb4606
+nfsd-fixes	da2c8fef130ec7197e2f91c7ed70a8c5bede4bea
+v9fs-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+fs-current	dbbb8ddceec2a520f29b38115a2646e9ed393f59
+kbuild-current	83a7eefedc9b56fe7bfeff13b6c7356688ffa670
+arc-current	e67572cd2204894179d89bd7b984072f19313b03
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	895a37028a4854962def6e2f2820a23c84062f66
+arm-soc-fixes	e7c3696d4692e8046d25f6e63f983e934e12f2c5
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+sophgo-fixes	90f6cc7f8e07b926f60e3a37944c428e7809bed1
+m68k-current	ec8c8266373f6283a3e99b036aea7b9428480625
+powerpc-fixes	a986fa57fd81a1430e00b3c6cf8a325d6f894a63
+s390-fixes	d8354a1de2c4cc693812f6130fc922537a59217d
+net		e3f02f32a05009a688a87f5799e049ed6b55bab5
+bpf		66b5867150630e8f9c9a2b7430e55a3beaa83a5b
+ipsec		15f5fe9e84839dcc9eaa69b08ced9d24cb464369
+netfilter	fba383985354e83474f95f36d7c65feb75dba19d
+ipvs		a9b9741854a9fe9df948af49ca5514e0ed0429df
+wireless	14f89946b6b383e617657a1e81fe6bf520ce86d5
+wpan		b8ec0dc3845f6c9089573cb5c2c4b05f7fc10728
+rdma-fixes	542bb08ab014ec52d71f3ff01e1725005cfb677a
+sound-current	17563b4a19d1844bdbccc7a82d2f31c28ca9cfae
+sound-asoc-fixes	90f3feb24172185f1832636264943e8b5e289245
+regmap-fixes	76f19626bd35a1791faeb75264d358256ebc544c
+regulator-fixes	0057222c45140830a7bf55e92fb67f84a2814f67
+spi-fixes	df75470b317b46affbe1f5f8f006b34175be9789
+pci-current	419d57d429f6e1fbd9024d34b11eb84b3138c60e
+driver-core.current	6ba59ff4227927d3a8530fc2973b80e94b54d58f
+tty.current	6ba59ff4227927d3a8530fc2973b80e94b54d58f
+usb.current	dba7567c2fbbf10a4de2471cdb0e16e5572dc007
+usb-serial-fixes	dd5a440a31fae6e459c0d6271dddd62825505361
+phy		163c1a356a847ab4767200fd4a45b3f8e4ddc900
+staging.current	6ba59ff4227927d3a8530fc2973b80e94b54d58f
+iio-fixes	74cb21576ea5247efbbb7d92f71cafee12159cd9
+counter-current	1613e604df0cd359cf2a7fbd9be7a0bcfacfabd0
+char-misc.current	8fe050e94daeb0280338d04ff8c6207dea44ddfc
+soundwire-fixes	e2d8ea0a066a6db51f31efd2710057271d685d2e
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
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+fs-current	git	linux-next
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
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Fri, 21 Jun 2024 12:32:21 +0100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  59% (4236/7067)
+HEAD is now at e5b3efbe1ab17 Merge tag 'probes-fixes-v6.10-rc4' of git://git.kernel.org/pub/scm/linux/kernel/git/trace/linux-trace
+Merging origin/master (50736169ecc83 Merge tag 'for-6.10-rc4-tag' of git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating e5b3efbe1ab17..50736169ecc83
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |   1 +
+ MAINTAINERS                                        |   2 +-
+ drivers/mfd/axp20x.c                               |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |   8 +-
+ drivers/net/ethernet/broadcom/bnxt/bnxt.h          |   1 +
+ drivers/net/ethernet/broadcom/bnxt/bnxt_hsi.h      | 311 +++++++++++--------
+ drivers/net/ethernet/intel/ice/ice_ddp.c           |  23 +-
+ drivers/net/ethernet/intel/ice/ice_main.c          |  10 +-
+ drivers/net/ethernet/intel/ice/ice_switch.c        |   6 +-
+ drivers/net/ethernet/marvell/mvpp2/mvpp2_main.c    |   5 +-
+ .../net/ethernet/marvell/octeontx2/nic/Makefile    |   3 +-
+ .../ethernet/marvell/octeontx2/nic/otx2_dcbnl.c    |   7 +
+ .../ethernet/marvell/octeontx2/nic/otx2_devlink.c  |   2 +
+ .../net/ethernet/marvell/octeontx2/nic/otx2_txrx.c |   5 +-
+ drivers/net/ethernet/microchip/lan743x_ethtool.c   |  44 ++-
+ drivers/net/ethernet/microchip/lan743x_main.c      |  48 ++-
+ drivers/net/ethernet/microchip/lan743x_main.h      |  28 ++
+ drivers/net/ethernet/qualcomm/qca_debug.c          |   6 +-
+ drivers/net/ethernet/qualcomm/qca_spi.c            |  16 +-
+ drivers/net/ethernet/qualcomm/qca_spi.h            |   3 +-
+ .../net/ethernet/stmicro/stmmac/stmmac_hwtstamp.c  |   6 +-
+ drivers/net/ethernet/stmicro/stmmac/stmmac_tc.c    |  40 +--
+ drivers/net/phy/dp83tg720.c                        |  38 ++-
+ drivers/net/phy/mxl-gpy.c                          |  58 ++--
+ drivers/net/usb/ax88179_178a.c                     |  18 +-
+ drivers/net/usb/rtl8150.c                          |   3 +-
+ drivers/net/virtio_net.c                           |  32 +-
+ drivers/net/wireless/intel/iwlwifi/mvm/mac80211.c  |   2 +-
+ drivers/net/wireless/intel/iwlwifi/mvm/scan.c      |   2 +-
+ .../net/wireless/intel/iwlwifi/mvm/time-event.c    |   2 +
+ drivers/ptp/ptp_sysfs.c                            |   3 +-
+ fs/btrfs/bio.c                                     |   4 +-
+ fs/btrfs/block-group.c                             |  11 +-
+ include/linux/bpf_verifier.h                       |   2 +
+ include/linux/btf.h                                |   2 +-
+ include/linux/compiler_types.h                     |  23 ++
+ include/net/netns/netfilter.h                      |   3 +
+ kernel/bpf/verifier.c                              |  25 +-
+ net/core/filter.c                                  |   5 +
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240621
```

## Section 6
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=f8ad00f3fb2af98f29aacd7ceb4ecdd5ad3c9a7f

### Commit Message
```
[PATCH] l2tp: fix possible UAF when cleaning up tunnels

syzbot reported a UAF caused by a race when the L2TP work queue closes a
tunnel at the same time as a userspace thread closes a session in that
tunnel.

Tunnel cleanup is handled by a work queue which iterates through the
sessions contained within a tunnel, and closes them in turn.

Meanwhile, a userspace thread may arbitrarily close a session via
either netlink command or by closing the pppox socket in the case of
l2tp_ppp.

The race condition may occur when l2tp_tunnel_closeall walks the list
of sessions in the tunnel and deletes each one.  Currently this is
implemented using list_for_each_safe, but because the list spinlock is
dropped in the loop body it's possible for other threads to manipulate
the list during list_for_each_safe's list walk.  This can lead to the
list iterator being corrupted, leading to list_for_each_safe spinning.
One sequence of events which may lead to this is as follows:

 * A tunnel is created, containing two sessions A and B.
 * A thread closes the tunnel, triggering tunnel cleanup via the work
   queue.
 * l2tp_tunnel_closeall runs in the context of the work queue.  It
   removes session A from the tunnel session list, then drops the list
   lock.  At this point the list_for_each_safe temporary variable is
   pointing to the other session on the list, which is session B, and
   the list can be manipulated by other threads since the list lock has
   been released.
 * Userspace closes session B, which removes the session from its parent
   tunnel via l2tp_session_delete.  Since l2tp_tunnel_closeall has
   released the tunnel list lock, l2tp_session_delete is able to call
   list_del_init on the session B list node.
 * Back on the work queue, l2tp_tunnel_closeall resumes execution and
   will now spin forever on the same list entry until the underlying
   session structure is freed, at which point UAF occurs.

The solution is to iterate over the tunnel's session list using
list_first
```

### File: `net/l2tp/l2tp_core.c`

**Changed lines:**
```diff
-	struct list_head *pos;
-	struct list_head *tmp;
-	list_for_each_safe(pos, tmp, &tunnel->session_list) {
-		session = list_entry(pos, struct l2tp_session, list);
+	for (;;) {
+		session = list_first_entry_or_null(&tunnel->session_list,
+						   struct l2tp_session, list);
+		if (!session)
+			break;
+		l2tp_session_inc_refcount(session);
+		l2tp_session_dec_refcount(session);
```
