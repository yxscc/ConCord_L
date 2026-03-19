# Patch Context: SYZBOT-b0de012ceb1e2a97

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=cb71b93c2dc36d18a8b05245973328d018272cdf

### Commit Message
```
[PATCH] Add linux-next specific files for 20220628

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  359 ++
 Next/Trees        |  361 ++
 Next/merge.log    | 9407 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10128 insertions(+)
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
+origin		941e3e7912696b9fbe3586083a7c2e102cee7a87
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	e2d407440437cd232a7b6db88c1824f747b60c0d
+kbuild-current	03c765b0e3b4cb5063276b086c76f7a612856a9a
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	3cfb3019979666bdf33a1010147363cf05e0f17b
+arm64-fixes	c50f11c6196f45c92ca48b16a5071615d4ae0572
+arm-soc-fixes	7f058112873e86ca760f2d2b0e1ccc2ab111f418
+drivers-memory-fixes	1332661e09304b7b8e84e5edc11811ba08d12abe
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	30b5e6ef4a32ea4985b99200e06d6660a69f9246
+powerpc-fixes	6886da5f49e6d86aad76807a93f3eef5e4f01b10
+s390-fixes	21e876448792af2dd5261338907c72bdf37fa056
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		cb8092d70a6f5f01ec1490fce4d35efed3ed996c
+bpf		179a93f74b29d0f37871d7afe826292cda90f113
+ipsec		f85daf0e725358be78dfd208dea5fd665d8cb901
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	c2b3a0759c76d67186199eb1d076fb55497eac98
+rdma-fixes	118f767413ada4eef7825fbd4af7c0866f883441
+sound-current	ae8b1631561a3634cc09d0c62bbdd938eade05ec
+sound-asoc-fixes	8f6b05d04969ba0f9442a80c5a5e3b2f8ec919cd
+regmap-fixes	3f05010f243be06478a9b11cfce0ce994f5a0890
+regulator-fixes	122e951eb8045338089b086c8bd9b0b9afb04a92
+spi-fixes	419bc8f681a0dc63588cee693b6d45e7caa6006c
+pci-current	a2b36ffbf5b6ec301e61249c8b09e610bc80772f
+driver-core.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+tty.current	ec5ad331680c96ef3dd30dc297b206988023b9e1
+usb.current	03c765b0e3b4cb5063276b086c76f7a612856a9a
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	03c765b0e3b4cb5063276b086c76f7a612856a9a
+phy		9293ee00cc1c4a49325f7694563dd15591652897
+staging.current	a111daf0c53ae91e71fd2bfe7497862d14132e3e
+iio-fixes	315f7e15c261167ea71c1a4cce2a18ca30e990ea
+counter-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+char-misc.current	19e506b317497a8c2b3ec2f12314d355d2f00ad0
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	03c765b0e3b4cb5063276b086c76f7a612856a9a
+input-current	039d4ed3428cf9c2052048d177880ebd02104764
+crypto-current	87d044096ea62f1f230e8c4679ee8abf03266f64
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	9b4d5c01eb234f66a15a746b1c73e10209edb199
+modules-fixes	7390b94a3c2d93272d6da4945b81a9cf78055b7b
+dmaengine-fixes	a7cd3cf0b2e5aaacfe5e02c472bd28e98e640be7
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	06781a5026350cde699d2d10c9914a25c1524f45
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
+Tue, 28 Jun 2022 08:39:46 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  95% (5603/5857)
+HEAD is now at 03c765b0e3b4 Linux 5.19-rc4
+Merging origin/master (941e3e791269 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 03c765b0e3b4..941e3e791269
+Fast-forward (no commit created; -m option ignored)
+ drivers/net/caif/caif_virtio.c         | 10 +++-
+ drivers/net/virtio_net.c               |  8 ++-
+ drivers/s390/virtio/virtio_ccw.c       |  9 +++-
+ drivers/vdpa/mlx5/net/mlx5_vnet.c      | 33 ++++++++-----
+ drivers/vdpa/vdpa_user/vduse_dev.c     | 60 ++++++++++++++---------
+ drivers/vhost/vdpa.c                   |  2 +-
+ drivers/virtio/Kconfig                 | 13 +++++
+ drivers/virtio/virtio.c                |  2 +
+ drivers/virtio/virtio_mmio.c           | 26 ++++++++++
+ drivers/virtio/virtio_pci_modern_dev.c |  2 -
+ drivers/virtio/virtio_ring.c           | 89 +++++++++++++++++++++++-----------
+ include/linux/virtio_config.h          |  2 +
+ kernel/time/tick-sched.c               |  1 -
+ 13 files changed, 187 insertions(+), 70 deletions(-)
+Merging fixes/fixes (d06c942efea4 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (e2d407440437 Revert "ocfs2: mount shared volume without ha stack")
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ arch/riscv/Kconfig       |  2 +-
+ arch/sh/include/asm/io.h |  8 ++++++--
+ fs/nilfs2/nilfs.h        |  3 +++
+ fs/ocfs2/ocfs2.h         |  4 +---
+ fs/ocfs2/slot_map.c      | 46 +++++++++++++++++++---------------------------
+ fs/ocfs2/super.c         | 21 ---------------------
+ include/linux/highmem.h  | 18 +++++++++---------
+ mm/damon/vaddr.c         |  3 +--
+ mm/memory.c              | 27 ++++++++++++++-------------
+ mm/rmap.c                | 27 +++++++++++++++++----------
+ mm/sparse-vmemmap.c      |  8 ++++++++
+ mm/userfaultfd.c         |  5 ++++-
+ 12 files changed, 83 insertions(+), 89 deletions(-)
+Merging kbuild-current/fixes (03c765b0e3b4 Linux 5.19-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (952deecb065e arc: dts: Harmonize EHCI/OHCI DT nodes name)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220628
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git//commit/?id=cb71b93c2dc36d18a8b05245973328d018272cdf

### Commit Message
```
[PATCH] Add linux-next specific files for 20220628

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |  359 ++
 Next/Trees        |  361 ++
 Next/merge.log    | 9407 +++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |    1 +
 4 files changed, 10128 insertions(+)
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
+origin		941e3e7912696b9fbe3586083a7c2e102cee7a87
+fixes		d06c942efea40e1701ade200477a7449008d9f24
+mm-hotfixes	e2d407440437cd232a7b6db88c1824f747b60c0d
+kbuild-current	03c765b0e3b4cb5063276b086c76f7a612856a9a
+arc-current	952deecb065e23784fd6fcab3020de397d51d296
+arm-current	3cfb3019979666bdf33a1010147363cf05e0f17b
+arm64-fixes	c50f11c6196f45c92ca48b16a5071615d4ae0572
+arm-soc-fixes	7f058112873e86ca760f2d2b0e1ccc2ab111f418
+drivers-memory-fixes	1332661e09304b7b8e84e5edc11811ba08d12abe
+tee-fixes	98268f2a2a9f1dddf20984f79fdc7b655d0e35fe
+m68k-current	30b5e6ef4a32ea4985b99200e06d6660a69f9246
+powerpc-fixes	6886da5f49e6d86aad76807a93f3eef5e4f01b10
+s390-fixes	21e876448792af2dd5261338907c72bdf37fa056
+sparc		05a59d79793d482f628a31753c671f2e92178a21
+fscrypt-current	80f6e3080bfcf865062a926817b3ca6c4a137a57
+net		cb8092d70a6f5f01ec1490fce4d35efed3ed996c
+bpf		179a93f74b29d0f37871d7afe826292cda90f113
+ipsec		f85daf0e725358be78dfd208dea5fd665d8cb901
+netfilter	7fb0269720d7d5359bc8349eef908a1c96866b65
+ipvs		7fb0269720d7d5359bc8349eef908a1c96866b65
+wireless	c2b3a0759c76d67186199eb1d076fb55497eac98
+rdma-fixes	118f767413ada4eef7825fbd4af7c0866f883441
+sound-current	ae8b1631561a3634cc09d0c62bbdd938eade05ec
+sound-asoc-fixes	8f6b05d04969ba0f9442a80c5a5e3b2f8ec919cd
+regmap-fixes	3f05010f243be06478a9b11cfce0ce994f5a0890
+regulator-fixes	122e951eb8045338089b086c8bd9b0b9afb04a92
+spi-fixes	419bc8f681a0dc63588cee693b6d45e7caa6006c
+pci-current	a2b36ffbf5b6ec301e61249c8b09e610bc80772f
+driver-core.current	f2906aa863381afb0015a9eb7fefad885d4e5a56
+tty.current	ec5ad331680c96ef3dd30dc297b206988023b9e1
+usb.current	03c765b0e3b4cb5063276b086c76f7a612856a9a
+usb-gadget-fixes	e49d033bddf5b565044e2abe4241353959bc9120
+usb-serial-fixes	03c765b0e3b4cb5063276b086c76f7a612856a9a
+phy		9293ee00cc1c4a49325f7694563dd15591652897
+staging.current	a111daf0c53ae91e71fd2bfe7497862d14132e3e
+iio-fixes	315f7e15c261167ea71c1a4cce2a18ca30e990ea
+counter-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+char-misc.current	19e506b317497a8c2b3ec2f12314d355d2f00ad0
+soundwire-fixes	f2906aa863381afb0015a9eb7fefad885d4e5a56
+thunderbolt-fixes	03c765b0e3b4cb5063276b086c76f7a612856a9a
+input-current	039d4ed3428cf9c2052048d177880ebd02104764
+crypto-current	87d044096ea62f1f230e8c4679ee8abf03266f64
+vfio-fixes	1ef3342a934e235aca72b4bcc0d6854d80a65077
+kselftest-fixes	9b4d5c01eb234f66a15a746b1c73e10209edb199
+modules-fixes	7390b94a3c2d93272d6da4945b81a9cf78055b7b
+dmaengine-fixes	a7cd3cf0b2e5aaacfe5e02c472bd28e98e640be7
+backlight-fixes	a38fd8748464831584a19438cbb3082b5a2dab15
+mtd-fixes	06781a5026350cde699d2d10c9914a25c1524f45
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
+Tue, 28 Jun 2022 08:39:46 +1000
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  95% (5603/5857)
+HEAD is now at 03c765b0e3b4 Linux 5.19-rc4
+Merging origin/master (941e3e791269 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 03c765b0e3b4..941e3e791269
+Fast-forward (no commit created; -m option ignored)
+ drivers/net/caif/caif_virtio.c         | 10 +++-
+ drivers/net/virtio_net.c               |  8 ++-
+ drivers/s390/virtio/virtio_ccw.c       |  9 +++-
+ drivers/vdpa/mlx5/net/mlx5_vnet.c      | 33 ++++++++-----
+ drivers/vdpa/vdpa_user/vduse_dev.c     | 60 ++++++++++++++---------
+ drivers/vhost/vdpa.c                   |  2 +-
+ drivers/virtio/Kconfig                 | 13 +++++
+ drivers/virtio/virtio.c                |  2 +
+ drivers/virtio/virtio_mmio.c           | 26 ++++++++++
+ drivers/virtio/virtio_pci_modern_dev.c |  2 -
+ drivers/virtio/virtio_ring.c           | 89 +++++++++++++++++++++++-----------
+ include/linux/virtio_config.h          |  2 +
+ kernel/time/tick-sched.c               |  1 -
+ 13 files changed, 187 insertions(+), 70 deletions(-)
+Merging fixes/fixes (d06c942efea4 Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging mm-hotfixes/mm-hotfixes-unstable (e2d407440437 Revert "ocfs2: mount shared volume without ha stack")
+$ git merge -m Merge branch 'mm-hotfixes-unstable' of git://git.kernel.org/pub/scm/linux/kernel/git/akpm/mm mm-hotfixes/mm-hotfixes-unstable
+Merge made by the 'ort' strategy.
+ arch/riscv/Kconfig       |  2 +-
+ arch/sh/include/asm/io.h |  8 ++++++--
+ fs/nilfs2/nilfs.h        |  3 +++
+ fs/ocfs2/ocfs2.h         |  4 +---
+ fs/ocfs2/slot_map.c      | 46 +++++++++++++++++++---------------------------
+ fs/ocfs2/super.c         | 21 ---------------------
+ include/linux/highmem.h  | 18 +++++++++---------
+ mm/damon/vaddr.c         |  3 +--
+ mm/memory.c              | 27 ++++++++++++++-------------
+ mm/rmap.c                | 27 +++++++++++++++++----------
+ mm/sparse-vmemmap.c      |  8 ++++++++
+ mm/userfaultfd.c         |  5 ++++-
+ 12 files changed, 83 insertions(+), 89 deletions(-)
+Merging kbuild-current/fixes (03c765b0e3b4 Linux 5.19-rc4)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/masahiroy/linux-kbuild.git kbuild-current/fixes
+Already up to date.
+Merging arc-current/for-curr (952deecb065e arc: dts: Harmonize EHCI/OHCI DT nodes name)
+$ git merge -m Merge branch 'for-curr' of git://git.kernel.org/pub/scm/linux/kernel/git/vgupta/arc.git arc-current/for-curr
+Merge made by the 'ort' strategy.
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20220628
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2191c00855b03aa59c20e698be713d952d51fc18

### Commit Message
```
[PATCH] USB: gadget: Fix use-after-free Read in usb_udc_uevent()

The syzbot fuzzer found a race between uevent callbacks and gadget
driver unregistration that can cause a use-after-free bug:

---------------------------------------------------------------
BUG: KASAN: use-after-free in usb_udc_uevent+0x11f/0x130
drivers/usb/gadget/udc/core.c:1732
Read of size 8 at addr ffff888078ce2050 by task udevd/2968

CPU: 1 PID: 2968 Comm: udevd Not tainted 5.19.0-rc4-next-20220628-syzkaller #0
Hardware name: Google Google Compute Engine/Google Compute Engine, BIOS Google
06/29/2022
Call Trace:
 <TASK>
 __dump_stack lib/dump_stack.c:88 [inline]
 dump_stack_lvl+0xcd/0x134 lib/dump_stack.c:106
 print_address_description mm/kasan/report.c:317 [inline]
 print_report.cold+0x2ba/0x719 mm/kasan/report.c:433
 kasan_report+0xbe/0x1f0 mm/kasan/report.c:495
 usb_udc_uevent+0x11f/0x130 drivers/usb/gadget/udc/core.c:1732
 dev_uevent+0x290/0x770 drivers/base/core.c:2424
---------------------------------------------------------------

The bug occurs because usb_udc_uevent() dereferences udc->driver but
does so without acquiring the udc_lock mutex, which protects this
field.  If the gadget driver is unbound from the udc concurrently with
uevent processing, the driver structure may be accessed after it has
been deallocated.

To prevent the race, we make sure that the routine holds the mutex
around the racing accesses.

Link: <https://lore.kernel.org/all/0000000000004de90405a719c951@google.com>
CC: stable@vger.kernel.org # fc274c1e9973
Reported-and-tested-by: syzbot+b0de012ceb1e2a97891b@syzkaller.appspotmail.com
Signed-off-by: Alan Stern <stern@rowland.harvard.edu>
Link: https://lore.kernel.org/r/YtlrnhHyrHsSky9m@rowland.harvard.edu
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/gadget/udc/core.c | 11 ++++++-----
 1 file changed, 6 insertions(+), 5 deletions(-)
```

### File: `drivers/usb/gadget/udc/core.c`

**Changed lines:**
```diff
-	if (udc->driver) {
+	mutex_lock(&udc_lock);
+	if (udc->driver)
-		if (ret) {
-			dev_err(dev, "failed to add uevent USB_UDC_DRIVER\n");
-			return ret;
-		}
+	mutex_unlock(&udc_lock);
+	if (ret) {
+		dev_err(dev, "failed to add uevent USB_UDC_DRIVER\n");
+		return ret;
```
