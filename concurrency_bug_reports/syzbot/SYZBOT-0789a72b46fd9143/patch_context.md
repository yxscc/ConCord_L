# Patch Context: SYZBOT-0789a72b46fd9143

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5797e861e402fff2bedce4ec8b7c89f4248b6073

### Commit Message
```
[PATCH] tomoyo: ignore data race while checking quota

syzbot is reporting that tomoyo's quota check is racy [1]. But this check
is tolerant of some degree of inaccuracy. Thus, teach KCSAN to ignore
this data race.

[1] https://syzkaller.appspot.com/bug?id=999533deec7ba6337f8aa25d8bd1a4d5f7e50476

Reported-by: syzbot <syzbot+0789a72b46fd91431bd8@syzkaller.appspotmail.com>
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
---
 security/tomoyo/file.c    | 16 ++++++++--------
 security/tomoyo/network.c |  8 ++++----
 security/tomoyo/util.c    | 24 ++++++++++++------------
 3 files changed, 24 insertions(+), 24 deletions(-)
```

### File: `security/tomoyo/file.c`

**Changed lines:**
```diff
-	u16 perm = *a_perm;
+	u16 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
-	u8 perm = *a_perm;
+	u8 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
-	u8 perm = *a_perm;
+	u8 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
-	u8 perm = *a_perm;
+	u8 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
```

### File: `security/tomoyo/network.c`

**Changed lines:**
```diff
-	u8 perm = *a_perm;
+	u8 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
-	u8 perm = *a_perm;
+	u8 perm = READ_ONCE(*a_perm);
-	*a_perm = perm;
+	WRITE_ONCE(*a_perm, perm);
```

### File: `security/tomoyo/util.c`

**Changed lines:**
```diff
+		/*
+		 * Reading perm bitmap might race with tomoyo_merge_*() because
+		 * caller does not hold tomoyo_policy_lock mutex. But exceeding
+		 * max_learning_entry parameter by a few entries does not harm.
+		 */
-			perm = container_of(ptr, struct tomoyo_path_acl, head)
-				->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_path_acl, head)->perm);
-			perm = container_of(ptr, struct tomoyo_path2_acl, head)
-				->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_path2_acl, head)->perm);
-			perm = container_of(ptr, struct tomoyo_path_number_acl,
-					    head)->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_path_number_acl, head)
+				  ->perm);
-			perm = container_of(ptr, struct tomoyo_mkdev_acl,
-					    head)->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_mkdev_acl, head)->perm);
-			perm = container_of(ptr, struct tomoyo_inet_acl,
-					    head)->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_inet_acl, head)->perm);
-			perm = container_of(ptr, struct tomoyo_unix_acl,
-					    head)->perm;
+			data_race(perm = container_of(ptr, struct tomoyo_unix_acl, head)->perm);
```
