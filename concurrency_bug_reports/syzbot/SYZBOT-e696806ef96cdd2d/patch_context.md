# Patch Context: SYZBOT-e696806ef96cdd2d

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8fc29ff3910f3af08a7c40a75d436b5720efe2bf

### Commit Message
```
[PATCH] kcm: fix strp_init() order and cleanup

strp_init() is called just a few lines above this csk->sk_user_data
check, it also initializes strp->work etc., therefore, it is
unnecessary to call strp_done() to cancel the freshly initialized
work.

And if sk_user_data is already used by KCM, psock->strp should not be
touched, particularly strp->work state, so we need to move strp_init()
after the csk->sk_user_data check.

This also makes a lockdep warning reported by syzbot go away.

Reported-and-tested-by: syzbot+9fc084a4348493ef65d2@syzkaller.appspotmail.com
Reported-by: syzbot+e696806ef96cdd2d87cd@syzkaller.appspotmail.com
Fixes: e5571240236c ("kcm: Check if sk_user_data already set in kcm_attach")
Fixes: dff8baa26117 ("kcm: Call strp_stop before strp_done in kcm_attach")
Cc: Tom Herbert <tom@herbertland.com>
Signed-off-by: Cong Wang <cong.wang@bytedance.com>
Link: https://lore.kernel.org/r/20220827181314.193710-1-xiyou.wangcong@gmail.com
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/kcm/kcmsock.c | 15 +++++++--------
 1 file changed, 7 insertions(+), 8 deletions(-)
```

### File: `net/kcm/kcmsock.c`

**Changed lines:**
```diff
-	err = strp_init(&psock->strp, csk, &cb);
-	if (err) {
-		kmem_cache_free(kcm_psockp, psock);
-		goto out;
-	}
-
-		strp_stop(&psock->strp);
-		strp_done(&psock->strp);
+	err = strp_init(&psock->strp, csk, &cb);
+	if (err) {
+		write_unlock_bh(&csk->sk_callback_lock);
+		kmem_cache_free(kcm_psockp, psock);
+		goto out;
+	}
+
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=95d10484d66e54d5c01e36389e9318221fb8f60b

### Commit Message
```
[PATCH] Add linux-next specific files for 20220817

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  358 +++++
 Next/Trees        |  360 +++++
 Next/merge.log    | 3318 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 4037 insertions(+)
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
+origin		3cc40a443a04d52b0c95255dce264068b01e9bfe
+fixes		4a57a8400075bc5287c5c877702c68aeae2a033d
+mm-hotfixes	93c46a2d477249bd5040815403ec79dbe2513882
+kbuild-current	39bdf96287823a7caa4df12b05f203dd74716565
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	ec85bd369fd2bfaed6f45dd678706429d4f75b48
+arm64-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+arm-soc-fixes	3cbd673846772153a0aa85471aef5788f1a53dcd
+drivers-memory-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	b508128bb0d1e243beb56cca5d819bcbb5c269b1
+powerpc-fixes	83ee9f23763a432a4077bf20624ee35de87bce99
+s390-fixes	0fef40be5d1f8e7af3d61e8827a63c5862cd99f7
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		ae806c7805571a9813e41bf6763dd08d0706f4ed
+bpf		58ca14ed98c87cfe0d1408cc65a9745d9e9b7a56
+ipsec		ba953a9d89a00c078b85f4b190bc1dde66fe16b5
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		677fb7525331375ba2f90f4bc94a80b9b6e697a3
+wireless	bc3c8fe3c79bcdae4d90e3726054fac5cca8ac32
+rdma-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+sound-current	70cfdd0365acf550350d8949096c0b34a96b6b48
+sound-asoc-fixes	dcdfa3471f9c28ee716c687d85701353e2e86fde
+regmap-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+regulator-fixes	ac5d2f049c4b9b466f9757415007f65db949fe24
+spi-fixes	46f7ac3d7892e808c9ba01c39da6bb85cda26ecd
+pci-current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+driver-core.current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+tty.current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+usb.current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	ff6992735ade75aae3e35d16b17da1008d753d28
+phy		f2906aa863381afb0015a9eb7fefad885d4e5a56
+staging.current	e01f5c8d6af231b3b09e23c1fe8a4057cdcc4e42
+iio-fixes	31a08a9202e95fd6525be87bb629c63ab17699b9
+counter-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+char-misc.current	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	568035b01cfb107af8d2e4bd2fb9aea22cf5b868
+input-current	425fe4709c76e35f93f4c0e50240f0b61b2a2e54
+crypto-current	af5d35b83f642399c719ea9a8599a13b8a0c4167
+vfio-fixes	afe4e376ac5d568367b447ca90c12858d0935b86
+kselftest-fixes	5f4d1fd5b5d3506759b5d9cf20bb5fb5b8bdcab1
+modules-fixes	e69a66147d49506062cd837f3b230ee3e98102ab
+dmaengine-fixes	607a48c78e6b427b0b684d24e61c19e846ad65d6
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
+Wed, 17 Aug 2022 08:29:57 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+HEAD is now at 568035b01cfb Linux 6.0-rc1
+Merging origin/master (3cc40a443a04 Merge tag 'nios2_fixes_v6.0' of git://git.kernel.org/pub/scm/linux/kernel/git/dinguyen/linux)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 568035b01cfb..3cc40a443a04
+Fast-forward (no commit created; -m option ignored)
+ Documentation/atomic_bitops.txt                    |   2 +-
+ .../bindings/regulator/nxp,pca9450-regulator.yaml  |  11 --
+ .../spi/cdns,qspi-nor-peripheral-props.yaml        |   2 +-
+ .../devicetree/bindings/spi/cdns,qspi-nor.yaml     |   2 +-
+ .../bindings/spi/spi-peripheral-props.yaml         |   2 +-
+ MAINTAINERS                                        |   2 +-
+ arch/nios2/include/asm/entry.h                     |   3 +-
+ arch/nios2/include/asm/ptrace.h                    |   2 +
+ arch/nios2/kernel/entry.S                          |  22 ++--
+ arch/nios2/kernel/signal.c                         |   3 +-
+ arch/nios2/kernel/syscall_table.c                  |   1 +
+ arch/x86/include/asm/extable_fixup_types.h         |   2 +
+ arch/x86/include/asm/word-at-a-time.h              |  46 +-------
+ arch/x86/mm/extable.c                              |  55 +++++++++
+ drivers/regulator/core.c                           |   2 +-
+ drivers/spi/spi-meson-spicc.c                      | 129 ++++++++++++++++-----
+ drivers/spi/spi.c                                  |  14 +--
+ include/asm-generic/bitops/atomic.h                |   6 -
+ 18 files changed, 196 insertions(+), 110 deletions(-)
+Merging fixes/fixes (4a57a8400075 vf/remap: return the amount of bytes actually deduplicated)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (93c46a2d4772 kprobes: don't call disarm_kprobe() for disabled kprobes.)
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ .get_maintainer.ignore         |  2 ++
+ .mailmap                       |  2 ++
+ drivers/android/binder_alloc.c | 29 +++++++++++-------
+ drivers/block/zram/zram_drv.c  | 42 +++++++++++++++++++-------
+ drivers/block/zram/zram_drv.h  |  1 +
+ fs/fs-writeback.c              | 12 ++++----
+ fs/ntfs/super.c                |  3 +-
+ fs/proc/task_mmu.c             |  7 +++--
+ fs/userfaultfd.c               |  4 +++
+ include/linux/mm.h             |  6 ++--
+ include/linux/shmem_fs.h       | 13 +++-----
+ include/linux/userfaultfd_k.h  |  2 ++
+ include/linux/vm_event_item.h  | 15 +++++++---
+ kernel/crash_core.c            |  1 +
+ kernel/kprobes.c               |  9 +++---
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220817
```
