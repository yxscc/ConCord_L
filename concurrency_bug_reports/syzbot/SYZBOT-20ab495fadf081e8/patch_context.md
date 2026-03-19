# Patch Context: SYZBOT-20ab495fadf081e8

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7c32ae35fbf9cffb7aa3736f44dec10c944ca18e

### Commit Message
```
[PATCH] ALSA: seq: Cover unsubscribe_port() in list_mutex

The call of unsubscribe_port() which manages the group count and
module refcount from delete_and_unsubscribe_port() looks racy; it's
not covered by the group list lock, and it's likely a cause of the
reported unbalance at port deletion.  Let's move the call inside the
group list_mutex to plug the hole.

Reported-by: syzbot+e4c8abb920efa77bace9@syzkaller.appspotmail.com
Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 sound/core/seq/seq_ports.c | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `sound/core/seq/seq_ports.c`

**Changed lines:**
```diff
-	up_write(&grp->list_mutex);
+	up_write(&grp->list_mutex);
```
