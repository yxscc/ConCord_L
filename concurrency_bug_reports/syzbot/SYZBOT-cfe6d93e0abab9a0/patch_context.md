# Patch Context: SYZBOT-cfe6d93e0abab9a0

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=edc4746f253d907d048de680a621e121517f484b

### Commit Message
```
[PATCH] USB: iowarrior: fix use-after-free on disconnect

A recent fix addressing a deadlock on disconnect introduced a new bug
by moving the present flag out of the critical section protected by the
driver-data mutex. This could lead to a racing release() freeing the
driver data before disconnect() is done with it.

Due to insufficient locking a related use-after-free could be triggered
also before the above mentioned commit. Specifically, the driver needs
to hold the driver-data mutex also while checking the opened flag at
disconnect().

Fixes: c468a8aa790e ("usb: iowarrior: fix deadlock on disconnect")
Fixes: 946b960d13c1 ("USB: add driver for iowarrior devices.")
Cc: stable <stable@vger.kernel.org>	# 2.6.21
Reported-by: syzbot+0761012cebf7bdb38137@syzkaller.appspotmail.com
Signed-off-by: Johan Hovold <johan@kernel.org>
Link: https://lore.kernel.org/r/20191009104846.5925-2-johan@kernel.org
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/misc/iowarrior.c | 7 +++----
 1 file changed, 3 insertions(+), 4 deletions(-)
```

### File: `drivers/usb/misc/iowarrior.c`

**Changed lines:**
```diff
-	/* prevent device read, write and ioctl */
-	dev->present = 0;
-
-	mutex_unlock(&dev->mutex);
+	dev->present = 0;
+		mutex_unlock(&dev->mutex);
+		mutex_unlock(&dev->mutex);
```

## Section 2
- **Source**: https://github.com/google/kasan/commit/d0847550e22d1edb42968581dfc2633edbeeb054

### Commit Message
```
[PATCH] usb-fuzzer: main usb gadget fuzzer driver

---
 drivers/usb/gadget/Kconfig         |    2 +
 drivers/usb/gadget/Makefile        |    2 +-
 drivers/usb/gadget/fuzzer/Kconfig  |    4 +
 drivers/usb/gadget/fuzzer/Makefile |   10 +
 drivers/usb/gadget/fuzzer/fuzzer.c | 1269 ++++++++++++++++++++++++++++
 drivers/usb/gadget/udc/dummy_hcd.c |    2 +-
 include/uapi/linux/usb/fuzzer.h    |   69 ++
 7 files changed, 1356 insertions(+), 2 deletions(-)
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
