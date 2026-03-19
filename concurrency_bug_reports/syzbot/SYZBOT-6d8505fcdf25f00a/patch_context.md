# Patch Context: SYZBOT-6d8505fcdf25f00a

## Section 1
- **Source**: https://github.com/google/kasan/commit/ff6409a6ec3581d8431f4c592570cdd5e95f921f

### Commit Message
```
[PATCH] usb-fuzzer: main usb gadget fuzzer driver

---
 drivers/usb/gadget/Kconfig         |    2 +
 drivers/usb/gadget/Makefile        |    2 +-
 drivers/usb/gadget/fuzzer/Kconfig  |    4 +
 drivers/usb/gadget/fuzzer/Makefile |   10 +
 drivers/usb/gadget/fuzzer/fuzzer.c | 1354 ++++++++++++++++++++++++++++
 include/uapi/linux/usb/fuzzer.h    |   69 ++
 6 files changed, 1440 insertions(+), 1 deletion(-)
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
+#define DEBUG 0
+
+#if DEBUG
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
... (truncated)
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

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=93ddb1f56ae102f14f9e46a9a9c8017faa970003

### Commit Message
```
[PATCH] USB: chaoskey: fix use-after-free on release

The driver was accessing its struct usb_interface in its release()
callback without holding a reference. This would lead to a
use-after-free whenever the device was disconnected while the character
device was still open.

Fixes: 66e3e591891d ("usb: Add driver for Altus Metrum ChaosKey device (v2)")
Cc: stable <stable@vger.kernel.org>     # 4.1
Signed-off-by: Johan Hovold <johan@kernel.org>
Link: https://lore.kernel.org/r/20191009153848.8664-3-johan@kernel.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/misc/chaoskey.c | 5 +++--
 1 file changed, 3 insertions(+), 2 deletions(-)
```

### File: `drivers/usb/misc/chaoskey.c`

**Changed lines:**
```diff
+		usb_put_intf(dev->interface);
+	dev->interface = usb_get_intf(interface);
+
-	dev->interface = interface;
-
```
