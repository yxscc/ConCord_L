# Patch Context: SYZBOT-78c55c7bc6f66e53

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a91b750fd6629354460282bbf5146c01b05c4859

### Commit Message
```
[PATCH] net: rds: don't hold sock lock when cancelling work from
 rds_tcp_reset_callbacks()

syzbot is reporting lockdep warning at rds_tcp_reset_callbacks() [1], for
commit ac3615e7f3cffe2a ("RDS: TCP: Reduce code duplication in
rds_tcp_reset_callbacks()") added cancel_delayed_work_sync() into a section
protected by lock_sock() without realizing that rds_send_xmit() might call
lock_sock().

We don't need to protect cancel_delayed_work_sync() using lock_sock(), for
even if rds_{send,recv}_worker() re-queued this work while __flush_work()
 from cancel_delayed_work_sync() was waiting for this work to complete,
retried rds_{send,recv}_worker() is no-op due to the absence of RDS_CONN_UP
bit.

Link: https://syzkaller.appspot.com/bug?extid=78c55c7bc6f66e53dce2 [1]
Reported-by: syzbot <syzbot+78c55c7bc6f66e53dce2@syzkaller.appspotmail.com>
Co-developed-by: Hillf Danton <hdanton@sina.com>
Signed-off-by: Hillf Danton <hdanton@sina.com>
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Tested-by: syzbot <syzbot+78c55c7bc6f66e53dce2@syzkaller.appspotmail.com>
Fixes: ac3615e7f3cffe2a ("RDS: TCP: Reduce code duplication in rds_tcp_reset_callbacks()")
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 net/rds/tcp.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `net/rds/tcp.c`

**Changed lines:**
```diff
-	lock_sock(osock->sk);
+	lock_sock(osock->sk);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=8755ae45a9e8ae883fa7f4eb0162830c55aacf14

### Commit Message
```
[PATCH] Add linux-next specific files for 20220819

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  359 ++++
 Next/Trees        |  361 ++++
 Next/merge.log    | 4358 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 5079 insertions(+)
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
+origin		573ae4f13f630d6660008f1974c0a8a29c30e18a
+fixes		4a57a8400075bc5287c5c877702c68aeae2a033d
+mm-hotfixes	71443ad8d6944bc3100ec3ee7b677a3eba992d9e
+kbuild-current	d873be383baa3a7b60886af6e73674b8e20e25c1
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	ec85bd369fd2bfaed6f45dd678706429d4f75b48
+arm64-fixes	ff5900092227ade3e31fe25f97faf406cde902e6
+arm-soc-fixes	3cbd673846772153a0aa85471aef5788f1a53dcd
+drivers-memory-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	f889a2e89ea5b4db5cf09765ee5e310be43c7b6f
+s390-fixes	0fef40be5d1f8e7af3d61e8827a63c5862cd99f7
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		f4693b81ea3802d2c28c868e1639e580d0da2d1f
+bpf		7d6620f107bae6ed687ff07668e8e8f855487aa9
+ipsec		17ecd4a4db4783392edd4944f5e8268205083f70
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		677fb7525331375ba2f90f4bc94a80b9b6e697a3
+wireless	bc3c8fe3c79bcdae4d90e3726054fac5cca8ac32
+rdma-fixes	b16de8b9e7d1aae169d059c3a0dd9a881a3c0d1d
+sound-current	90d74fdbd8059bf041ac797092c9b1d461555280
+sound-asoc-fixes	ecdb10df7e0d83bfd12fb8f71e28ea4753e3716a
+regmap-fixes	f5723cfc01932c7a8d5c78dbf7e067e537c91439
+regulator-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+spi-fixes	46f7ac3d7892e808c9ba01c39da6bb85cda26ecd
+pci-current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+driver-core.current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+tty.current	b5a5b9d5f28d23b84f06b45c61dcad95b07d41bc
+usb.current	c1e5c2f0cb8a22ec2e14af92afc7006491bebabb
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	ff6992735ade75aae3e35d16b17da1008d753d28
+phy		568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+staging.current	e01f5c8d6af231b3b09e23c1fe8a4057cdcc4e42
+iio-fixes	31a08a9202e95fd6525be87bb629c63ab17699b9
+counter-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+char-misc.current	d6f35446d0769a98e9d761593d267cdd24f09ecd
+soundwire-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+thunderbolt-fixes	93a3c0d4e8bfbb15145e5dd7da68a3de4b904aba
+input-current	425fe4709c76e35f93f4c0e50240f0b61b2a2e54
+crypto-current	af5d35b83f642399c719ea9a8599a13b8a0c4167
+vfio-fixes	afe4e376ac5d568367b447ca90c12858d0935b86
+kselftest-fixes	5f4d1fd5b5d3506759b5d9cf20bb5fb5b8bdcab1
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
+Fri, 19 Aug 2022 07:57:49 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 3b06a2755758 Merge tag 'ntfs3_for_6.0' of https://github.com/Paragon-Software-Group/linux-ntfs3
+Merging origin/master (573ae4f13f63 tee: add overflow check in register_shm_helper())
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 3b06a2755758..573ae4f13f63
+Fast-forward (no commit created; -m option ignored)
+ drivers/tee/tee_shm.c | 3 +++
+ 1 file changed, 3 insertions(+)
+Merging fixes/fixes (4a57a8400075 vf/remap: return the amount of bytes actually deduplicated)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (71443ad8d694 ocfs2: fix freeing uninitialized resource on ocfs2_dlm_shutdown)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ .get_maintainer.ignore         |  2 ++
+ drivers/android/binder_alloc.c | 29 +++++++++++-------
+ drivers/block/zram/zram_drv.c  | 42 +++++++++++++++++++-------
+ drivers/block/zram/zram_drv.h  |  1 +
+ fs/ntfs/super.c                |  3 +-
+ fs/ocfs2/dlmglue.c             |  8 +++--
+ fs/ocfs2/super.c               |  3 +-
+ fs/proc/task_mmu.c             |  7 +++--
+ fs/userfaultfd.c               |  4 +++
+ include/linux/memcontrol.h     | 15 ++++++++--
+ include/linux/mm.h             |  6 ++--
+ include/linux/shmem_fs.h       | 13 +++-----
+ include/linux/userfaultfd_k.h  |  2 ++
+ include/linux/vm_event_item.h  | 15 +++++++---
+ kernel/kprobes.c               |  9 +++---
+ kernel/sys_ni.c                |  1 +
+ mm/filemap.c                   |  2 +-
+ mm/gup.c                       | 68 ++++++++++++++++++++++++++++--------------
+ mm/huge_memory.c               | 64 ++++++++++++++++++++++++++-------------
+ mm/hugetlb.c                   | 26 +++++++++++-----
+ mm/migrate_device.c            | 21 +++++--------
+ mm/mmap.c                      |  7 +++--
+ mm/shmem.c                     | 59 +++++++++++++++++++++---------------
+ mm/userfaultfd.c               | 29 +++++++++++-------
+ mm/vmscan.c                    | 10 +++----
+ mm/vmstat.c                    |  9 +++++-
+ mm/zsmalloc.c                  |  2 +-
+ 27 files changed, 296 insertions(+), 161 deletions(-)
+Merging kbuild-current/fixes (d873be383baa scripts/clang-tools: Remove DeprecatedOrUnsafeBufferHandling check)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Merge made by the 'ort' strategy.
+ Makefile                               | 6 ++----
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220819
```
