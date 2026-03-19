# Patch Context: SYZBOT-7170d66493145b71

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=f02ac5c95dfd45d2f50ecc68d79177de326c668c

### Commit Message
```
[PATCH] Add linux-next specific files for 20220427

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   345 ++
 Next/Trees        |   347 ++
 Next/merge.log    | 10929 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 11622 insertions(+)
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
+origin		cf424ef014ac30b0da27125dd1fbdf10b0d3a520
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+kbuild-current	3123109284176b1532874591f7c81f3837bbdc17
+arc-current	c6ed4d84a2c49de7d6f490144cca7b4a4831fb6e
+arm-current	9be4c88bb7924f68f88cfd47d925c2d046f51a73
+arm64-fixes	23bc8f69f0eceecbb87c3801d2e48827d2dca92b
+arm-soc-fixes	2f477ee3ed92d7b3786778399cf3e08007721c0f
+drivers-memory-fixes	73039c6c7f36f90391626222438f5f32742e959e
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	0d52a01a266ba21840c7cb02e1de39c503759dda
+powerpc-fixes	bb82c574691daf8f7fa9a160264d15c5804cb769
+s390-fixes	af2d861d4cd2a4da5137f795ee3509e6f944a25b
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		acb16b395c3f3d7502443e0c799c2b42df645642
+bpf		ba3beec2ec1d3b4fd8672ca6e781dac4b3267f6e
+ipsec		5bd8baab087dff657e05387aee802e70304cc813
+netfilter	05ae2fba821c4d122ab4ba3e52144e21586c4010
+ipvs		05ae2fba821c4d122ab4ba3e52144e21586c4010
+wireless	4dd4e6f659850f2df20b9612593f5a0f040549e1
+rdma-fixes	570a4bf7440e9fb2a4164244a6bf60a46362b627
+sound-current	eb9d84b0ffe39893cb23b0b6712bbe3637fa25fa
+sound-asoc-fixes	ff81d768a792f2ac82e96a831a7f4c5af4cf3080
+regmap-fixes	3123109284176b1532874591f7c81f3837bbdc17
+regulator-fixes	dfd2b37edf7ef469574ef7f36e3a1905ac9ead62
+spi-fixes	8868c03f3ca584abec7bb53d6c3f7c5ab6b60949
+pci-current	92597f97a40bf661bebceb92e26ff87c76d562d4
+driver-core.current	c95ce3a23dcda678f6f7811dd39b6d14eeb6f192
+tty.current	19317433057dc1f2ca9a975e4e6b547282c2a5ef
+usb.current	03e607cbb2931374db1825f371e9c7f28526d3f4
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	e23e50e7acc8d8f16498e9c129db33e6a00e80eb
+phy		2c8045d48dee703ad8eab2be7d6547765a89c069
+staging.current	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+iio-fixes	b5d6ba09b10d2ccb865ed9bc45941db0a41c6756
+counter-fixes	ce522ba9ef7e2d9fb22a39eb3371c0c64e2a433e
+char-misc.current	5b47b751b760ee1c74a51660fd096aa148a362cd
+soundwire-fixes	3123109284176b1532874591f7c81f3837bbdc17
+thunderbolt-fixes	af2d861d4cd2a4da5137f795ee3509e6f944a25b
+input-current	470776c6b03491a3e82c644737a6da5466b8b3eb
+crypto-current	aa8e73eed7d3084c18dd16d195748661c7e881b5
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	e8f0c89659323f3ddf60dcedcd56fe3ac36a37bf
+modules-fixes	dc0ce6cc4b133f5f2beb8b47dacae13a7d283c2c
+dmaengine-fixes	9889fc4f19e005b258196d801a097b9ca0252683
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	ba7542eb2dd5dfc75c457198b88986642e602065
+mfd-fixes	a61f4661fba404418a7c77e86586dc52a58a93c6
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
+wireless	git	git git://git.kernel.org/pub/scm/linux/kernel/git/wireless/wireless.git#main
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
+backlight-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/lee/backlight.git#for-backlight-fixes
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Wed, 27 Apr 2022 07:47:14 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  85% (6209/7247)
+HEAD is now at d615b5416f8a Merge tag 'f2fs-fix-5.18' of git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs
+Merging origin/master (cf424ef014ac Merge tag 'for-5.18/fbdev-2' of git://git.kernel.org/pub/scm/linux/kernel/git/deller/linux-fbdev)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating d615b5416f8a..cf424ef014ac
+Fast-forward (no commit created; -m option ignored)
+ drivers/video/fbdev/arkfb.c                |  3 ++
+ drivers/video/fbdev/aty/aty128fb.c         |  1 -
+ drivers/video/fbdev/aty/atyfb_base.c       |  1 -
+ drivers/video/fbdev/aty/radeon_pm.c        |  1 -
+ drivers/video/fbdev/aty/radeonfb.h         |  2 +-
+ drivers/video/fbdev/clps711x-fb.c          |  3 +-
+ drivers/video/fbdev/controlfb.c            |  3 --
+ drivers/video/fbdev/i740fb.c               |  5 +++-
+ drivers/video/fbdev/imxfb.c                |  2 ++
+ drivers/video/fbdev/kyro/fbdev.c           |  2 ++
+ drivers/video/fbdev/matrox/matroxfb_base.h |  1 -
+ drivers/video/fbdev/mb862xx/mb862xxfbdrv.c |  2 ++
+ drivers/video/fbdev/mmp/core.c             | 11 ++++----
+ drivers/video/fbdev/neofb.c                |  2 +-
+ drivers/video/fbdev/omap/hwa742.c          |  6 ++--
+ drivers/video/fbdev/omap/lcdc.c            |  6 ++--
+ drivers/video/fbdev/omap/sossi.c           |  5 ++--
+ drivers/video/fbdev/platinumfb.c           |  2 +-
+ drivers/video/fbdev/pm2fb.c                |  8 ++----
+ drivers/video/fbdev/pxafb.c                |  4 +--
+ drivers/video/fbdev/s3fb.c                 |  3 ++
+ drivers/video/fbdev/sh_mobile_lcdcfb.c     |  3 --
+ drivers/video/fbdev/sis/sis_main.c         |  2 +-
+ drivers/video/fbdev/tridentfb.c            |  3 ++
+ drivers/video/fbdev/udlfb.c                | 14 ++++++++--
+ drivers/video/fbdev/valkyriefb.c           |  3 +-
+ drivers/video/fbdev/vt8623fb.c             |  3 ++
+ drivers/video/of_display_timing.c          |  2 +-
+ fs/btrfs/ctree.h                           |  1 +
+ fs/btrfs/dev-replace.c                     |  7 ++++-
+ fs/btrfs/disk-io.c                         |  1 +
+ fs/btrfs/extent_io.c                       | 44 ++++++++++++++++++++----------
+ fs/btrfs/inode.c                           | 18 ++++++------
+ fs/btrfs/scrub.c                           | 26 +++++++++++++++++-
+ fs/btrfs/tree-log.c                        |  1 +
+ fs/btrfs/volumes.h                         |  3 ++
+ fs/btrfs/zoned.h                           |  4 +--
+ fs/gfs2/file.c                             |  2 +-
+ include/uapi/linux/fb.h                    |  2 +-
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220427
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=59f2f4b8a757412fce372f6d0767bdb55da127a8

### Commit Message
```
[PATCH] fs/userfaultfd: Fix maple tree iterator in
 userfaultfd_unregister()

When iterating the VMAs, the maple state needs to be invalidated if the
tree is modified by a split or merge to ensure the maple tree node
contained in the maple state is still valid.  These invalidations were
missed, so add them to the paths which alter the tree.

Reported-by: syzbot+0d2014e4da2ccced5b41@syzkaller.appspotmail.com
Fixes: 69dbe6daf104 (userfaultfd: use maple tree iterator to iterate VMAs)
Signed-off-by: Liam R. Howlett <Liam.Howlett@oracle.com>
Signed-off-by: Linus Torvalds <torvalds@linux-foundation.org>
---
 fs/userfaultfd.c | 3 +++
 1 file changed, 3 insertions(+)
```

### File: `fs/userfaultfd.c`

**Changed lines:**
```diff
+			mas_pause(&mas);
+			mas_pause(&mas);
+			mas_pause(&mas);
```
