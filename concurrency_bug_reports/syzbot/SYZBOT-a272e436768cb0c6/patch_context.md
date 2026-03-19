# Patch Context: SYZBOT-a272e436768cb0c6

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=7a759197974894213621aa65f0571b51904733d6

### Commit Message
```
[PATCH] USB: usblp: fix use-after-free on disconnect

A recent commit addressing a runtime PM use-count regression, introduced
a use-after-free by not making sure we held a reference to the struct
usb_interface for the lifetime of the driver data.

Fixes: 9a31535859bf ("USB: usblp: fix runtime PM after driver unbind")
Cc: stable <stable@vger.kernel.org>
Reported-by: syzbot+cd24df4d075c319ebfc5@syzkaller.appspotmail.com
Signed-off-by: Johan Hovold <johan@kernel.org>
Link: https://lore.kernel.org/r/20191015175522.18490-1-johan@kernel.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/class/usblp.c | 4 +++-
 1 file changed, 3 insertions(+), 1 deletion(-)
```

### File: `drivers/usb/class/usblp.c`

**Changed lines:**
```diff
+	usb_put_intf(usblp->intf);
-	usblp->intf = intf;
+	usblp->intf = usb_get_intf(intf);
+	usb_put_intf(usblp->intf);
```
