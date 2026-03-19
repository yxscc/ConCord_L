# Patch Context: SYZBOT-98edc2df894917b3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=bb7a2467e6beef44a80a17d45ebf2931e7631083

### Commit Message
```
[PATCH] Add linux-next specific files for 20240426

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   373 ++
 Next/Trees        |   375 ++
 Next/merge.log    | 11611 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 12360 insertions(+)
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
+origin		c942a0cd3603e34dd2d7237e064d9318cb7f9654
+fixes		2dde18cd1d8fac735875f2e4987f11817cc0bc2c
+mm-hotfixes	1813e32b8c43ff0c0bea7684cf713602fe1d1438
+kbuild-current	89e5462bb5aee1e634a3d5bd41125809a929a486
+arc-current	61231eb8113ce47991f35024f9c20810b37996bf
+arm-current	0c66c6f4e21cb22220cbd8821c5c73fc157d20dc
+arm64-fixes	50449ca66cc5a8cbc64749cf4b9f3d3fc5f4b457
+arm-soc-fixes	011d79ef1cfad701c2d8e7e80d8c77523af9c771
+davinci-current	6613476e225e090cc9aad49be7fa504e290dd33d
+drivers-memory-fixes	4cece764965020c22cff7665b18a012006359095
+sophgo-fixes	4cece764965020c22cff7665b18a012006359095
+m68k-current	e8a7824856def1c8608401b0d7d05566d6e81c95
+powerpc-fixes	210cfef579260ed6c3b700e7baeae51a5e183f43
+s390-fixes	412050af2ea39407fe43324b0be4ab641530ce88
+fscrypt-current	4cece764965020c22cff7665b18a012006359095
+fsverity-current	4cece764965020c22cff7665b18a012006359095
+net		52afb15e9d9a021ab6eec923a087ec9f518cb713
+bpf		5bcf0dcbf9066348058b88a510c57f70f384c92c
+ipsec		8b06a24bb625728ac709f2c69405eb01025687e1
+netfilter	52afb15e9d9a021ab6eec923a087ec9f518cb713
+ipvs		7eaf837a4eb5f74561e2486972e7f5184b613f6e
+wireless	91112fc6212a9be6f3be636d885df9c17395e1a4
+wpan		b85ea95d086471afb4ad062012a4d73cd328fa86
+rdma-fixes	ed30a4a51bb196781c8058073ea720133a65596f
+sound-current	f25f17dc5c6a5e3f2014d44635f0c0db45224efe
+sound-asoc-fixes	bda16500dd0b05e2e047093b36cbe0873c95aeae
+regmap-fixes	fec50db7033ea478773b159e0e2efb135270e3b7
+regulator-fixes	ff33132605c1a0acea59e4c523cb7c6fabe856b2
+spi-fixes	7430764f5a85d30314aeef2d5438dff1fb0b1d68
+pci-current	4cece764965020c22cff7665b18a012006359095
+driver-core.current	ed30a4a51bb196781c8058073ea720133a65596f
+tty.current	ed30a4a51bb196781c8058073ea720133a65596f
+usb.current	f2004e82abb679735e1dff99f9c94eb4bfe735b4
+usb-serial-fixes	582ee2f9d268d302595db3e36b985e5cbb93284d
+phy		bf6e4ee5c43690e4c5a8a057bbcd4ff986bed052
+staging.current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+iio-fixes	74a72baf204fd509bbe8b53eec35e39869d94341
+counter-current	39cd87c4eb2b893354f3b850f916353f2658ae6f
+char-misc.current	4108a30f1097eead0f6bd5d885e6bf093b4d460f
+soundwire-fixes	63dc588e7af1392576071a1841298198c9cddee3
+thunderbolt-fixes	ed30a4a51bb196781c8058073ea720133a65596f
+input-current	be81415a32ef6d8a8a85529fcfac03d05b3e757d
+crypto-current	5a7e89d3315d1be86aff8a8bf849023cda6547f7
+vfio-fixes	4ea95c04fa6b9043a1a301240996aeebe3cb28ec
+kselftest-fixes	72d7cb5c190befbb095bae7737e71560ec0fcaa6
+dmaengine-fixes	f221033f5c24659dc6ad7e5cf18fb1b075f4a8be
+backlight-fixes	6613476e225e090cc9aad49be7fa504e290dd33d
+mtd-fixes	d2d73a6dd17365c43e109263841f7c26da55cfb0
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
+Fri, 26 Apr 2024 08:53:52 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  59% (4456/7528)
+HEAD is now at 9d1ddab261f3 Merge tag '6.9-rc5-smb-client-fixes' of git://git.samba.org/sfrench/cifs-2.6
+Merging origin/master (c942a0cd3603 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 9d1ddab261f3..c942a0cd3603
+Fast-forward (no commit created; -m option ignored)
+ .mailmap                                           |  12 +++
+ MAINTAINERS                                        |   7 +-
+ drivers/acpi/cppc_acpi.c                           |  57 ++++++----
+ drivers/acpi/x86/s2idle.c                          |   8 +-
+ drivers/bluetooth/btmtk.c                          |   7 +-
+ drivers/bluetooth/btqca.c                          |  38 +++++++
+ drivers/bluetooth/btusb.c                          |  11 +-
+ drivers/bluetooth/hci_qca.c                        |  29 ++++--
+ drivers/dpll/dpll_core.c                           |  58 ++++++-----
+ drivers/hid/hid-logitech-dj.c                      |   4 +-
+ drivers/hid/hid-mcp2221.c                          |   2 +
+ drivers/hid/hid-nintendo.c                         |   8 +-
+ drivers/hid/i2c-hid/i2c-hid-core.c                 |  38 ++-----
+ drivers/hid/intel-ish-hid/ipc/ipc.c                |   2 +-
+ drivers/net/dsa/mv88e6xxx/chip.c                   |  56 +++++++++-
+ drivers/net/dsa/mv88e6xxx/port.h                   |  23 ++++-
+ drivers/net/ethernet/broadcom/asp2/bcmasp_intf.c   |  21 ++--
+ drivers/net/ethernet/broadcom/b44.c                |  14 +--
+ drivers/net/ethernet/broadcom/bnxt/bnxt.c          |  82 ++++++++-------
+ drivers/net/ethernet/intel/i40e/i40e_main.c        |   6 +-
+ drivers/net/ethernet/intel/iavf/iavf_main.c        |  30 +++++-
+ drivers/net/ethernet/intel/ice/ice_vf_lib.c        |  16 +--
+ drivers/net/ethernet/intel/igc/igc.h               |   2 +
+ drivers/net/ethernet/intel/igc/igc_leds.c          |  38 +++++--
+ drivers/net/ethernet/intel/igc/igc_main.c          |   3 +
+ .../net/ethernet/marvell/octeontx2/af/rvu_npc.c    |   1 -
+ .../ethernet/mellanox/mlx5/core/en_accel/macsec.c  |   1 +
+ drivers/net/ethernet/mellanox/mlxsw/core.c         |   2 +-
+ drivers/net/ethernet/mellanox/mlxsw/core_env.c     |  20 ++--
+ drivers/net/ethernet/mellanox/mlxsw/pci.c          |  10 +-
+ .../ethernet/mellanox/mlxsw/spectrum_acl_tcam.c    | 115 +++++++++++++--------
+ .../ethernet/mellanox/mlxsw/spectrum_acl_tcam.h    |   5 +-
+ drivers/net/ethernet/renesas/ravb_main.c           |  11 +-
+ drivers/net/ethernet/ti/am65-cpts.c                |   5 +
+ drivers/net/ethernet/ti/icssg/icssg_prueth.c       |   8 +-
+ drivers/net/ethernet/wangxun/libwx/wx_lib.c        |   2 +-
+ drivers/net/ethernet/wangxun/txgbe/txgbe_phy.c     |   8 +-
+ drivers/net/gtp.c                                  |   3 +-
+ drivers/net/macsec.c                               |  46 +++++++--
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20240426
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost.git/commit/?id=f138e94c1f0dbeae721917694fb2203446a68ea9

### Commit Message
```
[PATCH] KASAN: slab-use-after-free Read in vhost_task_fn

please test uaf in vhost_task_fn

#syz test https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git bb7a2467e6be
Message-Id: <tencent_546DA49414E876EEBECF2C78D26D242EE50A@qq.com>
---
 kernel/vhost_task.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `kernel/vhost_task.c`

**Changed lines:**
```diff
-	complete(&vtsk->exited);
+	complete(&vtsk->exited);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=a3df30984f4faf82d63d2a96f8ac773403ce935d

### Commit Message
```
[PATCH] vhost_task: Handle SIGKILL by flushing work and exiting

Instead of lingering until the device is closed, this has us handle
SIGKILL by:

1. marking the worker as killed so we no longer try to use it with
new virtqueues and new flush operations.
2. setting the virtqueue to worker mapping so no new works are queued.
3. running all the exiting works.

Signed-off-by: Mike Christie <michael.christie@oracle.com>
Message-Id: <20240316004707.45557-9-michael.christie@oracle.com>
Signed-off-by: Michael S. Tsirkin <mst@redhat.com>
---
 drivers/vhost/vhost.c            | 54 +++++++++++++++++++++++++++++---
 drivers/vhost/vhost.h            |  2 ++
 include/linux/sched/vhost_task.h |  3 +-
 kernel/vhost_task.c              | 53 ++++++++++++++++++++-----------
 4 files changed, 88 insertions(+), 24 deletions(-)
```

### File: `drivers/vhost/vhost.c`

**Changed lines:**
```diff
-	if (!worker->attachment_cnt)
+	if (!worker->attachment_cnt || worker->killed)
-static bool vhost_worker(void *data)
+static bool vhost_run_work_list(void *data)
+static void vhost_worker_killed(void *data)
+{
+	struct vhost_worker *worker = data;
+	struct vhost_dev *dev = worker->dev;
+	struct vhost_virtqueue *vq;
+	int i, attach_cnt = 0;
+
+	mutex_lock(&worker->mutex);
+	worker->killed = true;
+
+	for (i = 0; i < dev->nvqs; i++) {
+		vq = dev->vqs[i];
+
+		mutex_lock(&vq->mutex);
+		if (worker ==
+		    rcu_dereference_check(vq->worker,
+					  lockdep_is_held(&vq->mutex))) {
+			rcu_assign_pointer(vq->worker, NULL);
+			attach_cnt++;
+		}
+		mutex_unlock(&vq->mutex);
+	}
+
+	worker->attachment_cnt -= attach_cnt;
+	if (attach_cnt)
+		synchronize_rcu();
+	/*
+	 * Finish vhost_worker_flush calls and any other works that snuck in
+	 * before the synchronize_rcu.
+	 */
+	vhost_run_work_list(worker);
+	mutex_unlock(&worker->mutex);
+}
+
+	worker->dev = dev;
-	vtsk = vhost_task_create(vhost_worker, worker, name);
+	vtsk = vhost_task_create(vhost_run_work_list, vhost_worker_killed,
+				 worker, name);
+	if (worker->killed) {
+		mutex_unlock(&worker->mutex);
+		return;
+	}
+
+	if (old_worker->killed) {
+		mutex_unlock(&old_worker->mutex);
+		return;
... (truncated)
```

### File: `drivers/vhost/vhost.h`

**Changed lines:**
```diff
+	struct vhost_dev	*dev;
+	bool			killed;
```

### File: `include/linux/sched/vhost_task.h`

**Changed lines:**
```diff
-struct vhost_task *vhost_task_create(bool (*fn)(void *), void *arg,
+struct vhost_task *vhost_task_create(bool (*fn)(void *),
+				     void (*handle_kill)(void *), void *arg,
```

### File: `kernel/vhost_task.c`

**Changed lines:**
```diff
+	VHOST_TASK_FLAGS_KILLED,
+	void (*handle_sigkill)(void *data);
+	/* serialize SIGKILL and vhost_task_stop calls */
+	struct mutex exit_mutex;
-	bool dead = false;
-		if (!dead && signal_pending(current)) {
+		if (signal_pending(current)) {
-			/*
-			 * Calling get_signal will block in SIGSTOP,
-			 * or clear fatal_signal_pending, but remember
-			 * what was set.
-			 *
-			 * This thread won't actually exit until all
-			 * of the file descriptors are closed, and
-			 * the release function is called.
-			 */
-			dead = get_signal(&ksig);
-			if (dead)
-				clear_thread_flag(TIF_SIGPENDING);
+
+			if (get_signal(&ksig))
+				break;
+	mutex_lock(&vtsk->exit_mutex);
+	/*
+	 * If a vhost_task_stop and SIGKILL race, we can ignore the SIGKILL.
+	 * When the vhost layer has called vhost_task_stop it's already stopped
+	 * new work and flushed.
+	 */
+	if (!test_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags)) {
+		set_bit(VHOST_TASK_FLAGS_KILLED, &vtsk->flags);
+		vtsk->handle_sigkill(vtsk->data);
+	}
+	mutex_unlock(&vtsk->exit_mutex);
+
- * VHOST_TASK_FLAGS_SOP becomes true.
+ * VHOST_TASK_FLAGS_STOP becomes true.
-	set_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags);
-	vhost_task_wake(vtsk);
+	mutex_lock(&vtsk->exit_mutex);
+	if (!test_bit(VHOST_TASK_FLAGS_KILLED, &vtsk->flags)) {
+		set_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags);
+		vhost_task_wake(vtsk);
+	}
+	mutex_unlock(&vtsk->exit_mutex);
+
- * @arg: data to be passed to fn
+ * @handle_sigkill: vhost function to handle when we are killed
+ * @arg: data to be passed to fn and handled_kill
-struct vhost_task *vhost_task_create(bool (*fn)(void *), void *arg,
+struct vhost_task *vhost_task_create(bool (*fn)(void *),
... (truncated)
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=db5247d9bf5c6ade9fd70b4e4897441e0269b233

### Commit Message
```
[PATCH] vhost_task: Handle SIGKILL by flushing work and exiting

Instead of lingering until the device is closed, this has us handle
SIGKILL by:

1. marking the worker as killed so we no longer try to use it with
   new virtqueues and new flush operations.
2. setting the virtqueue to worker mapping so no new works are queued.
3. running all the exiting works.

Suggested-by: Edward Adam Davis <eadavis@qq.com>
Reported-and-tested-by: syzbot+98edc2df894917b3431f@syzkaller.appspotmail.com
Message-Id: <tencent_546DA49414E876EEBECF2C78D26D242EE50A@qq.com>
Signed-off-by: Mike Christie <michael.christie@oracle.com>
Message-Id: <20240316004707.45557-9-michael.christie@oracle.com>
Signed-off-by: Michael S. Tsirkin <mst@redhat.com>
---
 drivers/vhost/vhost.c            | 54 +++++++++++++++++++++++++++++---
 drivers/vhost/vhost.h            |  2 ++
 include/linux/sched/vhost_task.h |  3 +-
 kernel/vhost_task.c              | 53 ++++++++++++++++++++-----------
 4 files changed, 88 insertions(+), 24 deletions(-)
```

### File: `drivers/vhost/vhost.c`

**Changed lines:**
```diff
-	if (!worker->attachment_cnt)
+	if (!worker->attachment_cnt || worker->killed)
-static bool vhost_worker(void *data)
+static bool vhost_run_work_list(void *data)
+static void vhost_worker_killed(void *data)
+{
+	struct vhost_worker *worker = data;
+	struct vhost_dev *dev = worker->dev;
+	struct vhost_virtqueue *vq;
+	int i, attach_cnt = 0;
+
+	mutex_lock(&worker->mutex);
+	worker->killed = true;
+
+	for (i = 0; i < dev->nvqs; i++) {
+		vq = dev->vqs[i];
+
+		mutex_lock(&vq->mutex);
+		if (worker ==
+		    rcu_dereference_check(vq->worker,
+					  lockdep_is_held(&vq->mutex))) {
+			rcu_assign_pointer(vq->worker, NULL);
+			attach_cnt++;
+		}
+		mutex_unlock(&vq->mutex);
+	}
+
+	worker->attachment_cnt -= attach_cnt;
+	if (attach_cnt)
+		synchronize_rcu();
+	/*
+	 * Finish vhost_worker_flush calls and any other works that snuck in
+	 * before the synchronize_rcu.
+	 */
+	vhost_run_work_list(worker);
+	mutex_unlock(&worker->mutex);
+}
+
+	worker->dev = dev;
-	vtsk = vhost_task_create(vhost_worker, worker, name);
+	vtsk = vhost_task_create(vhost_run_work_list, vhost_worker_killed,
+				 worker, name);
+	if (worker->killed) {
+		mutex_unlock(&worker->mutex);
+		return;
+	}
+
+	if (old_worker->killed) {
+		mutex_unlock(&old_worker->mutex);
+		return;
... (truncated)
```

### File: `drivers/vhost/vhost.h`

**Changed lines:**
```diff
+	struct vhost_dev	*dev;
+	bool			killed;
```

### File: `include/linux/sched/vhost_task.h`

**Changed lines:**
```diff
-struct vhost_task *vhost_task_create(bool (*fn)(void *), void *arg,
+struct vhost_task *vhost_task_create(bool (*fn)(void *),
+				     void (*handle_kill)(void *), void *arg,
```

### File: `kernel/vhost_task.c`

**Changed lines:**
```diff
+	VHOST_TASK_FLAGS_KILLED,
+	void (*handle_sigkill)(void *data);
+	/* serialize SIGKILL and vhost_task_stop calls */
+	struct mutex exit_mutex;
-	bool dead = false;
-		if (!dead && signal_pending(current)) {
+		if (signal_pending(current)) {
-			/*
-			 * Calling get_signal will block in SIGSTOP,
-			 * or clear fatal_signal_pending, but remember
-			 * what was set.
-			 *
-			 * This thread won't actually exit until all
-			 * of the file descriptors are closed, and
-			 * the release function is called.
-			 */
-			dead = get_signal(&ksig);
-			if (dead)
-				clear_thread_flag(TIF_SIGPENDING);
+
+			if (get_signal(&ksig))
+				break;
+	mutex_lock(&vtsk->exit_mutex);
+	/*
+	 * If a vhost_task_stop and SIGKILL race, we can ignore the SIGKILL.
+	 * When the vhost layer has called vhost_task_stop it's already stopped
+	 * new work and flushed.
+	 */
+	if (!test_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags)) {
+		set_bit(VHOST_TASK_FLAGS_KILLED, &vtsk->flags);
+		vtsk->handle_sigkill(vtsk->data);
+	}
+	mutex_unlock(&vtsk->exit_mutex);
+
- * VHOST_TASK_FLAGS_SOP becomes true.
+ * VHOST_TASK_FLAGS_STOP becomes true.
-	set_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags);
-	vhost_task_wake(vtsk);
+	mutex_lock(&vtsk->exit_mutex);
+	if (!test_bit(VHOST_TASK_FLAGS_KILLED, &vtsk->flags)) {
+		set_bit(VHOST_TASK_FLAGS_STOP, &vtsk->flags);
+		vhost_task_wake(vtsk);
+	}
+	mutex_unlock(&vtsk->exit_mutex);
+
- * @arg: data to be passed to fn
+ * @handle_sigkill: vhost function to handle when we are killed
+ * @arg: data to be passed to fn and handled_kill
-struct vhost_task *vhost_task_create(bool (*fn)(void *), void *arg,
+struct vhost_task *vhost_task_create(bool (*fn)(void *),
... (truncated)
```
