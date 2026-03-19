# Patch Context: SYZBOT-8f4e2dcfcb3209ac

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=95637d91fefdb94d6e7389222ba9ddab0e9f5abe

### Commit Message
```
[PATCH] net: openvswitch: release vport resources on failure

A recent commit introducing upcall packet accounting failed to properly
release the vport object when the per-cpu stats struct couldn't be
allocated.  This can cause dangling pointers to dp objects long after
they've been released.

Cc: wangchuanlei <wangchuanlei@inspur.com>
Fixes: 1933ea365aa7 ("net: openvswitch: Add support to count upcall packets")
Reported-by: syzbot+8f4e2dcfcb3209ac35f9@syzkaller.appspotmail.com
Signed-off-by: Aaron Conole <aconole@redhat.com>
Acked-by: Eelco Chaudron <echaudro@redhat.com>
Reviewed-by: Michal Swiatkowski <michal.swiatkowski@linux.intel.com>
Link: https://lore.kernel.org/r/20221220212717.526780-1-aconole@redhat.com
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/openvswitch/datapath.c | 8 ++++++--
 1 file changed, 6 insertions(+), 2 deletions(-)
```

### File: `net/openvswitch/datapath.c`

**Changed lines:**
```diff
-		goto err_destroy_portids;
+		goto err_destroy_vport;
+err_destroy_vport:
+	ovs_dp_detach_port(vport);
-		goto exit_unlock_free;
+		goto exit_unlock_free_vport;
+exit_unlock_free_vport:
+	ovs_dp_detach_port(vport);
```
