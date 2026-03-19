# Patch Context: SYZBOT-200d4bb11b23d929

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=6e41e2257f1094acc37618bf6c856115374c6922

### Commit Message
```
[PATCH] p54usb: Fix race between disconnect and firmware loading

The syzbot fuzzer found a bug in the p54 USB wireless driver.  The
issue involves a race between disconnect and the firmware-loader
callback routine, and it has several aspects.

One big problem is that when the firmware can't be loaded, the
callback routine tries to unbind the driver from the USB _device_ (by
calling device_release_driver) instead of from the USB _interface_ to
which it is actually bound (by calling usb_driver_release_interface).

The race involves access to the private data structure.  The driver's
disconnect handler waits for a completion that is signalled by the
firmware-loader callback routine.  As soon as the completion is
signalled, you have to assume that the private data structure may have
been deallocated by the disconnect handler -- even if the firmware was
loaded without errors.  However, the callback routine does access the
private data several times after that point.

Another problem is that, in order to ensure that the USB device
structure hasn't been freed when the callback routine runs, the driver
takes a reference to it.  This isn't good enough any more, because now
that the callback routine calls usb_driver_release_interface, it has
to ensure that the interface structure hasn't been freed.

Finally, the driver takes an unnecessary reference to the USB device
structure in the probe function and drops the reference in the
disconnect handler.  This extra reference doesn't accomplish anything,
because the USB core already guarantees that a device structure won't
be deallocated while a driver is still bound to any of its interfaces.

To fix these problems, this patch makes the following changes:

	Call usb_driver_release_interface() rather than
	device_release_driver().

	Don't signal the completion until after the important
	information has been copied out of the private data structure,
	and don't refer to the private data at all thereafter.

	Lock udev (the interface's
```

### File: `drivers/net/wireless/intersil/p54/p54usb.c`

**Changed lines:**
```diff
+static struct usb_driver p54u_driver;
+
+	struct usb_interface *intf = priv->intf;
-	complete(&priv->fw_wait_load);
-	if (err) {
-		struct device *parent = priv->udev->dev.parent;
-
-		dev_err(&udev->dev, "failed to initialize device (%d)\n", err);
-
-		if (parent)
-			device_lock(parent);
+	complete(&priv->fw_wait_load);
+	/*
+	 * At this point p54u_disconnect may have already freed
+	 * the "priv" context. Do not use it anymore!
+	 */
+	priv = NULL;
-		device_release_driver(&udev->dev);
-		/*
-		 * At this point p54u_disconnect has already freed
-		 * the "priv" context. Do not use it anymore!
-		 */
-		priv = NULL;
+	if (err) {
+		dev_err(&intf->dev, "failed to initialize device (%d)\n", err);
-		if (parent)
-			device_unlock(parent);
+		usb_lock_device(udev);
+		usb_driver_release_interface(&p54u_driver, intf);
+		usb_unlock_device(udev);
-	usb_put_dev(udev);
+	usb_put_intf(intf);
-	usb_get_dev(udev);
+	usb_get_intf(intf);
-		usb_put_dev(udev);
+		usb_put_intf(intf);
-	usb_get_dev(udev);
-
-	if (err) {
-		usb_put_dev(udev);
+	if (err)
-	}
-	usb_put_dev(interface_to_usbdev(intf));
```

## Section 2
- **Source**: https://github.com/google/kasan/commit/43151d6c3fce20cd862b37e3e67b6075ab8befcb

### Commit Message
```
[PATCH] usb-fuzzer: main usb gadget fuzzer driver

---
 drivers/usb/gadget/Kconfig         |    2 +
 drivers/usb/gadget/Makefile        |    2 +-
 drivers/usb/gadget/fuzzer/Kconfig  |    4 +
 drivers/usb/gadget/fuzzer/Makefile |   10 +
 drivers/usb/gadget/fuzzer/fuzzer.c | 1190 ++++++++++++++++++++++++++++
 drivers/usb/gadget/udc/dummy_hcd.c |    2 +-
 include/uapi/linux/usb/fuzzer.h    |   67 ++
 7 files changed, 1275 insertions(+), 2 deletions(-)
 create mode 100644 drivers/usb/gadget/fuzzer/Kconfig
 create mode 100644 drivers/usb/gadget/fuzzer/Makefile
 create mode 100644 drivers/usb/gadget/fuzzer/fuzzer.c
 create mode 100644 include/uapi/linux/usb/fuzzer.h
```

### File: `drivers/usb/gadget/Kconfig`

**Changed lines:**
```diff
+source "drivers/usb/gadget/fuzzer/Kconfig"
+
```

### File: `drivers/usb/gadget/Makefile`

**Changed lines:**
```diff
-obj-$(CONFIG_USB_GADGET)	+= udc/ function/ legacy/
+obj-$(CONFIG_USB_GADGET)	+= udc/ function/ legacy/ fuzzer/
```

### File: `drivers/usb/gadget/fuzzer/Kconfig`

**Changed lines:**
```diff
+config USB_FUZZER
+	tristate "USB Gadget Fuzzer"
+	help
+	  USB Gadget Fuzzer
```

### File: `drivers/usb/gadget/fuzzer/Makefile`

**Changed lines:**
```diff
+# SPDX-License-Identifier: GPL-2.0
+#
+# USB gadget fuzzer
+#
+
+ccflags-y			:= -I$(srctree)/drivers/usb/gadget/
+ccflags-y			+= -I$(srctree)/drivers/usb/gadget/udc/
+ccflags-y			+= -I$(srctree)/drivers/usb/gadget/function/
+
+obj-$(CONFIG_USB_FUZZER)	+= fuzzer.o
```

### File: `drivers/usb/gadget/fuzzer/fuzzer.c`

**Changed lines:**
```diff
+#include <linux/compiler.h>
+#include <linux/debugfs.h>
+#include <linux/delay.h>
+#include <linux/module.h>
+#include <linux/refcount.h>
+#include <linux/semaphore.h>
+#include <linux/sched.h>
+#include <linux/slab.h>
+#include <linux/uaccess.h>
+#include <linux/wait.h>
+
+#include <linux/usb/ch9.h>
+#include <linux/usb/ch11.h>
+#include <linux/usb/cdc.h>
+#include <linux/hid.h>
+
+#include <linux/usb/gadgetfs.h>
+#include <linux/usb/gadget.h>
+
+#include <uapi/linux/usb/fuzzer.h>
+
+#define	DRIVER_DESC "USB fuzzer"
+#define DRIVER_NAME "usb-fuzzer-gadget"
+
+MODULE_DESCRIPTION(DRIVER_DESC);
+MODULE_AUTHOR("Andrey Konovalov");
+MODULE_LICENSE("GPL");
+
+#if 0
+#define print_debug(fmt, args...) pr_err(fmt, ##args)
+#else
+#define print_debug(fmt, args...)
+#endif
+
+/*----------------------------------------------------------------------*/
+
+#define FUZZER_EVENT_QUEUE_SIZE 5
+
+struct fuzzer_event_queue {
+	spinlock_t		lock;
+	struct semaphore	sema;
+	struct usb_fuzzer_event	*events[FUZZER_EVENT_QUEUE_SIZE];
+	int			size;
+};
+
+static void fuzzer_event_queue_init(struct fuzzer_event_queue *queue)
+{
+	spin_lock_init(&queue->lock);
+	sema_init(&queue->sema, 0);
+	queue->size = 0;
... (truncated)
```

### File: `drivers/usb/gadget/udc/dummy_hcd.c`

**Changed lines:**
```diff
-#define MAX_NUM_UDC	2
+#define MAX_NUM_UDC	32
```

### File: `include/uapi/linux/usb/fuzzer.h`

**Changed lines:**
```diff
+#ifndef _UAPI__LINUX_USB_FUZZER_H
+#define _UAPI__LINUX_USB_FUZZER_H
+
+#include <asm/ioctl.h>
+#include <linux/types.h>
+#include <linux/usb/ch9.h>
+
+enum usb_fuzzer_event_type {
+	USB_FUZZER_EVENT_INVALID,
+	USB_FUZZER_EVENT_CONNECT,
+	USB_FUZZER_EVENT_DISCONNECT,
+	USB_FUZZER_EVENT_SUSPEND,
+	USB_FUZZER_EVENT_RESUME,
+	USB_FUZZER_EVENT_CONTROL,
+};
+
+struct usb_fuzzer_event {
+	uint32_t	type;
+	uint32_t	length;
+	char		data[0];
+};
+
+struct usb_fuzzer_init {
+	uint64_t	speed;
+	const char	*driver_name;
+	const char	*device_name;
+};
+
+#define USB_FUZZER_IO_FLAGS_ZERO	0x0001
+#define USB_FUZZER_IO_FLAGS_MASK	0x0001
+
+static int usb_fuzzer_io_flags_valid(uint16_t flags)
+{
+	return (flags & ~USB_FUZZER_IO_FLAGS_MASK) == 0;
+}
+
+static int usb_fuzzer_io_flags_zero(uint16_t flags)
+{
+	return (flags & USB_FUZZER_IO_FLAGS_ZERO);
+}
+
+struct usb_fuzzer_ep_io {
+	uint16_t	ep;
+	uint16_t	flags;
+	uint32_t	length;
+	char		data[0];
+};
+
+
+#define USB_FUZZER_IOCTL_INIT		_IOW('U', 0, struct usb_fuzzer_init)
... (truncated)
```
