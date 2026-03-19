# Patch Context: SYZBOT-9cd6f6d80e1a5205

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=46eb14a6e1585d99c1b9f58d0e7389082a5f466b

### Commit Message
```
[PATCH] USB: fix usbmon BUG trigger

Automated tests triggered this by opening usbmon and accessing the
mmap while simultaneously resizing the buffers. This bug was with
us since 2006, because typically applications only size the buffers
once and thus avoid racing. Reported by Kirill A. Shutemov.

Reported-by: <syzbot+f9831b881b3e849829fc@syzkaller.appspotmail.com>
Signed-off-by: Pete Zaitcev <zaitcev@redhat.com>
Cc: stable <stable@vger.kernel.org>
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/mon/mon_bin.c | 8 +++++++-
 1 file changed, 7 insertions(+), 1 deletion(-)
```

### File: `drivers/usb/mon/mon_bin.c`

**Changed lines:**
```diff
+		mutex_lock(&rp->fetch_lock);
+		mutex_unlock(&rp->fetch_lock);
+	mutex_lock(&rp->fetch_lock);
-	if (offset >= rp->b_size)
+	if (offset >= rp->b_size) {
+		mutex_unlock(&rp->fetch_lock);
+	}
+	mutex_unlock(&rp->fetch_lock);
```
