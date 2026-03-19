# Patch Context: SYZBOT-d4b38c802ea425cc

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=9104fc1928704ee5708ec7f43ab8dfbdc66e2ce8

### Commit Message
```
[PATCH] bcachefs: Fix accounting read + device removal

accounting read was checking if accounting replicas entries were marked
in the superblock prior to applying accounting from the journal,
which meant that a recently removed device could spuriously trigger a
"not marked in superblocked" error (when journal entries zero out the
offending counter).

Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/disk_accounting.c | 47 +++++++++++++++++++++--------------
 1 file changed, 29 insertions(+), 18 deletions(-)
```

### File: `fs/bcachefs/disk_accounting.c`

**Changed lines:**
```diff
-	if (accounting_to_replicas(&r.e, a.k->p) &&
+	if (mode != BCH_ACCOUNTING_read &&
+	    accounting_to_replicas(&r.e, a.k->p) &&
-	struct printbuf buf = PRINTBUF;
-
-	if (bch2_accounting_key_is_zero(bkey_s_c_to_accounting(k)) &&
-	    ret == -BCH_ERR_btree_insert_need_mark_replicas)
-		ret = 0;
-
-	struct disk_accounting_pos acc;
-	bpos_to_disk_accounting_pos(&acc, k.k->p);
-
-	if (fsck_err_on(ret == -BCH_ERR_btree_insert_need_mark_replicas,
-			trans, accounting_replicas_not_marked,
-			"accounting not marked in superblock replicas\n  %s",
-			(bch2_accounting_key_to_text(&buf, &acc),
-			 buf.buf)))
-		ret = bch2_accounting_update_sb_one(c, k.k->p);
-fsck_err:
-	printbuf_exit(&buf);
+	struct printbuf buf = PRINTBUF;
+	for (unsigned i = 0; i < acc->k.nr; i++) {
+		u64 v[BCH_ACCOUNTING_MAX_COUNTERS];
+		bch2_accounting_mem_read_counters(acc, i, v, ARRAY_SIZE(v), false);
+
+		if (bch2_is_zero(v, sizeof(v[0]) * acc->k.data[i].nr_counters))
+			continue;
+
+		struct bch_replicas_padded r;
+
+		if (!accounting_to_replicas(&r.e, acc->k.data[i].pos))
+			continue;
+
+		struct disk_accounting_pos k;
+		bpos_to_disk_accounting_pos(&k, acc->k.data[i].pos);
+
+		if (fsck_err_on(!bch2_replicas_marked_locked(c, &r.e),
+				trans, accounting_replicas_not_marked,
+				"accounting not marked in superblock replicas\n  %s",
+				(printbuf_reset(&buf),
+				 bch2_accounting_key_to_text(&buf, &k),
+				 buf.buf)))
+			ret = bch2_accounting_update_sb_one(c, acc->k.data[i].pos);
+	}
+
+fsck_err:
+	printbuf_exit(&buf);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=49fd90b2cc332b8607a616d99d4bb792f18208b9

### Commit Message
```
[PATCH] bcachefs: Fix unlocked access to c->disk_sb.sb in
 bch2_replicas_entry_validate()

Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/journal_io.c |  2 +-
 fs/bcachefs/replicas.c   | 18 ++++++++++++++----
 fs/bcachefs/replicas.h   |  2 +-
 3 files changed, 16 insertions(+), 6 deletions(-)
```

### File: `fs/bcachefs/journal_io.c`

**Changed lines:**
```diff
-	if (journal_entry_err_on(bch2_replicas_entry_validate(&u->r, c->disk_sb.sb, &err),
+	if (journal_entry_err_on(bch2_replicas_entry_validate(&u->r, c, &err),
```

### File: `fs/bcachefs/replicas.c`

**Changed lines:**
```diff
-int bch2_replicas_entry_validate(struct bch_replicas_entry_v1 *r,
-				 struct bch_sb *sb,
-				 struct printbuf *err)
+static int bch2_replicas_entry_validate_locked(struct bch_replicas_entry_v1 *r,
+					       struct bch_sb *sb,
+					       struct printbuf *err)
+int bch2_replicas_entry_validate(struct bch_replicas_entry_v1 *r,
+				 struct bch_fs *c,
+				 struct printbuf *err)
+{
+	mutex_lock(&c->sb_lock);
+	int ret = bch2_replicas_entry_validate_locked(r, c->disk_sb.sb, err);
+	mutex_unlock(&c->sb_lock);
+	return ret;
+}
+
-		int ret = bch2_replicas_entry_validate(e, sb, err);
+		int ret = bch2_replicas_entry_validate_locked(e, sb, err);
```

### File: `fs/bcachefs/replicas.h`

**Changed lines:**
```diff
-				 struct bch_sb *, struct printbuf *);
+				 struct bch_fs *, struct printbuf *);
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=74741a050b79d31d8d2eeee12c77736596d0a6b2

### Commit Message
```
[PATCH] Add linux-next specific files for 20241107

Signed-off-by: Stephen Rothwell <sfr@canb.auug.org.au>
---
 Next/SHA1s        |   390 ++
 Next/Trees        |   392 ++
 Next/merge.log    | 16387 ++++++++++++++++++++++++++++++++++++++++++++
 localversion-next |     1 +
 4 files changed, 17170 insertions(+)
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
+origin		f43b15692129904ccc064180fa2dd796ba3843a5
+fixes		87d6aab2389e5ce0197d8257d5f8ee965a67c4cd
+ext4-fixes	b2ef7a39bcafa75a161a1da41a0acc424688b44e
+vfs-brauner-fixes	c749d9b7ebbc5716af7a95f7768634b30d9446ec
+fscrypt-current	8e929cb546ee42c9a61d24fae60605e9e3192354
+fsverity-current	8e929cb546ee42c9a61d24fae60605e9e3192354
+btrfs-fixes	3ab734e6329530c84b488c59e333a74d264959eb
+vfs-fixes	678379e1d4f7443b170939525d3312cfc37bf86b
+erofs-fixes	ae54567eaa87fd863ab61084a3828e1c36b0ffb0
+nfsd-fixes	ceab7b45c1f31b073b0a3554d31a142d54a6c118
+v9fs-fixes	684a64bf32b6e488004e0ad7f0d7e922798f65b6
+overlayfs-fixes	77a28aa476873048024ad56daf8f4f17d58ee48e
+bcachefs	2b17c05f331d04cd49111b36ab6a544ab194e978
+fscrypt		8e929cb546ee42c9a61d24fae60605e9e3192354
+afs		abcbd3bfbbfe97a8912d0c929d4aa18f50d9bc52
+btrfs		7a7053f5c21fe7c080bd92c6b7e7e8ea2ce2994d
+ceph		515f493a1ce5446f9974b4afa3d5ed4197ec51da
+cifs		159588869a5c668a181228ec89a26daf804ee354
+configfs	4425c1d9b44ded655d2668e1ce95a62bccf7b21b
+ecryptfs	fba133a3411847db49297c965218400c49571ebd
+dlm		dfe5a6cc42043d8a9433aea6d2e49887b72bf3ed
+erofs		2f831c82ddc2b31359209953dfa7ce0f386b6fdb
+exfat		a1d37a0236e9bfee3159e83859742945f997fdac
+exportfs	98f7e32f20d28ec452afb208f9cffc08448a2652
+ext3		ad55df0d52f6091400456f795a82883043f343f5
+ext4		b2ef7a39bcafa75a161a1da41a0acc424688b44e
+f2fs		43563069e1c1df417d2eed6eca8a22fc6b04691d
+fsverity	8e929cb546ee42c9a61d24fae60605e9e3192354
+fuse		68bfb7eb7f7de355d5b3812c25a2a36e9eead97b
+gfs2		b6900ce15191ff9e219f1974b5db107ae02bb387
+jfs		a174706ba4dad895c40b1d2277bade16dfacdcd9
+ksmbd		5662e1337c7ce36ee98f2dcb17ec3ea5e334a4ae
+nfs		42f7652d3eb527d03665b09edac47f85fb600924
+nfs-anna	867da60d463bb2a3e28c9235c487e56e96cffa00
+nfsd		16c70563cec2d9ea5f727e8104a189cee5184af2
+ntfs3		bac89bb33d91cdd75092e15cf59fe6be34571142
+orangefs	96319dacaf15f666bcba7275953d780e23fe9e75
+overlayfs	6fe9070902003389d8e95bc08333e9484c1534e4
+ubifs		92a286e90203ce3e6c3a6d945fa36da419c3671f
+v9fs		be2ca3825372085d669d322dccd0542a90e5b434
+v9fs-ericvh	684a64bf32b6e488004e0ad7f0d7e922798f65b6
+xfs		81a1e1c32ef474c20ccb9f730afe1ac25b1c62a4
+zonefs		c4b3c1332f55c48785e6661cebeb7269a92a45fd
+file-locks	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+iversion	e0152e7481c6c63764d6ea8ee41af5cf9dfac5e9
+vfs-brauner	26213e1a6caa5a7f508b919059b0122b451f4dfe
+vfs		d670523a0c973e9c9148aca5f2092c4d33ddcf6f
+mm-hotfixes	349c467922c3faf6ef5d325ac8526aee97958937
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
+ext4-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#fixes
+vfs-brauner-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.fixes
+fscrypt-current	git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-current
+fsverity-current	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-current
+btrfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#next-fixes
+vfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/viro/vfs.git#fixes
+erofs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#fixes
+nfsd-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-fixes
+v9fs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#fixes/next
+overlayfs-fixes	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#ovl-fixes
+bcachefs	git	git://evilpiepirate.org/bcachefs.git#for-next
+fscrypt		git	git://git.kernel.org/pub/scm/fs/fscrypt/linux.git#for-next
+afs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dhowells/linux-fs.git#afs-next
+btrfs		git	git://git.kernel.org/pub/scm/linux/kernel/git/kdave/linux.git#for-next
+ceph		git	git://github.com/ceph/ceph-client.git#master
+cifs		git	git://git.samba.org/sfrench/cifs-2.6.git#for-next
+configfs	git	git://git.infradead.org/users/hch/configfs.git#for-next
+ecryptfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/tyhicks/ecryptfs.git#next
+dlm		git	git://git.kernel.org/pub/scm/linux/kernel/git/teigland/linux-dlm.git#next
+erofs		git	git://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs.git#dev
+exfat		git	git://git.kernel.org/pub/scm/linux/kernel/git/linkinjeon/exfat.git#dev
+exportfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#exportfs-next
+ext3		git	git://git.kernel.org/pub/scm/linux/kernel/git/jack/linux-fs.git#for_next
+ext4		git	git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git#dev
+f2fs		git	git://git.kernel.org/pub/scm/linux/kernel/git/jaegeuk/f2fs.git#dev
+fsverity	git	git://git.kernel.org/pub/scm/fs/fsverity/linux.git#for-next
+fuse		git	git://git.kernel.org/pub/scm/linux/kernel/git/mszeredi/fuse.git#for-next
+gfs2		git	git://git.kernel.org/pub/scm/linux/kernel/git/gfs2/linux-gfs2.git#for-next
+jfs		git	git://github.com/kleikamp/linux-shaggy.git#jfs-next
+ksmbd		git	https://github.com/smfrench/smb3-kernel.git#ksmbd-for-next
+nfs		git	git://git.linux-nfs.org/projects/trondmy/nfs-2.6.git#linux-next
+nfs-anna	git	git://git.linux-nfs.org/projects/anna/linux-nfs.git#linux-next
+nfsd		git	git://git.kernel.org/pub/scm/linux/kernel/git/cel/linux#nfsd-next
+ntfs3		git	https://github.com/Paragon-Software-Group/linux-ntfs3.git#master
+orangefs	git	git://git.kernel.org/pub/scm/linux/kernel/git/hubcap/linux#for-next
+overlayfs	git	git://git.kernel.org/pub/scm/linux/kernel/git/overlayfs/vfs.git#overlayfs-next
+ubifs		git	git://git.kernel.org/pub/scm/linux/kernel/git/rw/ubifs.git#next
+v9fs		git	git://github.com/martinetd/linux#9p-next
+v9fs-ericvh	git	git://git.kernel.org/pub/scm/linux/kernel/git/ericvh/v9fs.git#ericvh/for-next
+xfs		git	git://git.kernel.org/pub/scm/fs/xfs/xfs-linux.git#for-next
+zonefs		git	git://git.kernel.org/pub/scm/linux/kernel/git/dlemoal/zonefs.git#for-next
+file-locks	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#locks-next
+iversion	git	git://git.kernel.org/pub/scm/linux/kernel/git/jlayton/linux.git#iversion-next
+vfs-brauner	git	git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git#vfs.all
... (truncated)
```

### File: `Next/merge.log`

**Changed lines:**
```diff
+$ date -R
+Thu, 07 Nov 2024 09:14:56 +1100
+$ git checkout master
+Already on 'master'
+$ git reset --hard stable
+Updating files:  46% (5113/11004)
+HEAD is now at 2e1b3cc9d7f7 Merge tag 'arm-fixes-6.12-2' of git://git.kernel.org/pub/scm/linux/kernel/git/soc/soc
+Merging origin/master (f43b15692129 Merge tag 'keys-next-6.12-rc7' of git://git.kernel.org/pub/scm/linux/kernel/git/jarkko/linux-tpmdd)
+$ git merge -m Merge branch 'master' of git://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git origin/master
+Updating 2e1b3cc9d7f7..f43b15692129
+Fast-forward (no commit created; -m option ignored)
+ drivers/hid/hid-core.c                             |   2 +-
+ drivers/md/dm-cache-target.c                       |  59 ++++++------
+ drivers/md/dm-unstripe.c                           |   4 +-
+ drivers/md/dm-verity-target.c                      |   9 +-
+ drivers/md/dm-verity.h                             |   1 +
+ drivers/md/dm.c                                    |   4 +-
+ drivers/platform/x86/amd/pmc/pmc.c                 |   5 +
+ drivers/platform/x86/amd/pmf/core.c                |   1 +
+ drivers/platform/x86/amd/pmf/spc.c                 |   1 +
+ drivers/platform/x86/dell/dell-smbios-base.c       |   1 +
+ drivers/platform/x86/dell/dell-wmi-base.c          |   6 ++
+ drivers/platform/x86/ideapad-laptop.c              |   3 +
+ drivers/platform/x86/thinkpad_acpi.c               |  28 +++++-
+ fs/tracefs/inode.c                                 |  12 ++-
+ kernel/trace/trace.c                               |   4 +
+ security/keys/keyring.c                            |   7 +-
+ security/keys/trusted-keys/trusted_dcp.c           |   9 +-
+ .../ftrace/test.d/00basic/mount_options.tc         | 101 +++++++++++++++++++++
+ .../ftrace/test.d/00basic/test_ownership.tc        |  16 +---
+ tools/testing/selftests/ftrace/test.d/functions    |  25 +++++
+ 20 files changed, 237 insertions(+), 61 deletions(-)
+ create mode 100644 tools/testing/selftests/ftrace/test.d/00basic/mount_options.tc
+Merging fixes/fixes (87d6aab2389e Merge tag 'for_linus' of git://git.kernel.org/pub/scm/linux/kernel/git/mst/vhost)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/sfr/next-fixes.git fixes/fixes
+Already up to date.
+Merging ext4-fixes/fixes (b2ef7a39bcaf ext4: fix FS_IOC_GETFSMAP handling)
+$ git merge -m Merge branch 'fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/tytso/ext4.git ext4-fixes/fixes
+Merge made by the 'ort' strategy.
+ fs/ext4/file.c    |  7 ++-----
+ fs/ext4/fsmap.c   | 54 +++++++++++++++++++++++++++++++++++++++++++++++++++++-
+ fs/ext4/mballoc.c | 18 ++++++++++++++----
+ fs/ext4/mballoc.h |  1 +
+ fs/ext4/namei.c   | 14 ++++++++++++--
+ fs/ext4/super.c   | 22 +++++++++++++++-------
+ 6 files changed, 97 insertions(+), 19 deletions(-)
+Merging vfs-brauner-fixes/vfs.fixes (c749d9b7ebbc iov_iter: fix copy_page_from_iter_atomic() if KMAP_LOCAL_FORCE_MAP)
+$ git merge -m Merge branch 'vfs.fixes' of git://git.kernel.org/pub/scm/linux/kernel/git/vfs/vfs.git vfs-brauner-fixes/vfs.fixes
+Already up to date.
+Merging fscrypt-current/for-current (8e929cb546ee Linux 6.12-rc3)
... (truncated)
```

### File: `localversion-next`

**Changed lines:**
```diff
+-next-20241107
```

## Section 4
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2cd85fea49d850629404d4668e104466114598e3

### Commit Message
```
[PATCH] bcachefs: Don't recurse in check_discard_freespace_key

When calling check_discard_freeespace_key from the allocator, we can't
repair without recursing - run it asynchronously instead.

Signed-off-by: Kent Overstreet <kent.overstreet@linux.dev>
---
 fs/bcachefs/alloc_background.c | 72 ++++++++++++++++++++++++++++++----
 fs/bcachefs/alloc_background.h |  2 +-
 fs/bcachefs/alloc_foreground.c |  2 +-
 fs/bcachefs/bcachefs.h         |  1 +
 4 files changed, 67 insertions(+), 10 deletions(-)
```

### File: `fs/bcachefs/alloc_background.c`

**Changed lines:**
```diff
-int bch2_check_discard_freespace_key(struct btree_trans *trans, struct btree_iter *iter, u8 *gen)
+struct check_discard_freespace_key_async {
+	struct work_struct	work;
+	struct bch_fs		*c;
+	struct bbpos		pos;
+};
+
+static int bch2_recheck_discard_freespace_key(struct btree_trans *trans, struct bbpos pos)
+{
+	struct btree_iter iter;
+	struct bkey_s_c k = bch2_bkey_get_iter(trans, &iter, pos.btree, pos.pos, 0);
+	int ret = bkey_err(k);
+	if (ret)
+		return ret;
+
+	u8 gen;
+	ret = k.k->type != KEY_TYPE_set
+		? bch2_check_discard_freespace_key(trans, &iter, &gen, false)
+		: 0;
+	bch2_trans_iter_exit(trans, &iter);
+	return ret;
+}
+
+static void check_discard_freespace_key_work(struct work_struct *work)
+{
+	struct check_discard_freespace_key_async *w =
+		container_of(work, struct check_discard_freespace_key_async, work);
+
+	bch2_trans_do(w->c, bch2_recheck_discard_freespace_key(trans, w->pos));
+	bch2_write_ref_put(w->c, BCH_WRITE_REF_check_discard_freespace_key);
+	kfree(w);
+}
+
+int bch2_check_discard_freespace_key(struct btree_trans *trans, struct btree_iter *iter, u8 *gen,
+				     bool async_repair)
-	struct bkey_s_c alloc_k = bch2_bkey_get_iter(trans, &alloc_iter, BTREE_ID_alloc, bucket, BTREE_ITER_cached);
+	struct bkey_s_c alloc_k = bch2_bkey_get_iter(trans, &alloc_iter,
+						     BTREE_ID_alloc, bucket, BTREE_ITER_cached);
-	ret =   bch2_btree_bit_mod_iter(trans, iter, false) ?:
-		bch2_trans_commit(trans, NULL, NULL,
-			BCH_TRANS_COMMIT_no_enospc) ?:
-		-BCH_ERR_transaction_restart_commit;
-	goto out;
+	if (!async_repair) {
+		ret =   bch2_btree_bit_mod_iter(trans, iter, false) ?:
+			bch2_trans_commit(trans, NULL, NULL,
+				BCH_TRANS_COMMIT_no_enospc) ?:
+			-BCH_ERR_transaction_restart_commit;
+		goto out;
+	} else {
... (truncated)
```

### File: `fs/bcachefs/alloc_background.h`

**Changed lines:**
```diff
-int bch2_check_discard_freespace_key(struct btree_trans *, struct btree_iter *, u8 *);
+int bch2_check_discard_freespace_key(struct btree_trans *, struct btree_iter *, u8 *, bool);
```

### File: `fs/bcachefs/alloc_foreground.c`

**Changed lines:**
```diff
-	int ret = bch2_check_discard_freespace_key(trans, freespace_iter, &gen);
+	int ret = bch2_check_discard_freespace_key(trans, freespace_iter, &gen, true);
```

### File: `fs/bcachefs/bcachefs.h`

**Changed lines:**
```diff
+	x(check_discard_freespace_key)					\
```
