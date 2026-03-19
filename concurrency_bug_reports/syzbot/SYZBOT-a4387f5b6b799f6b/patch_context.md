# Patch Context: SYZBOT-a4387f5b6b799f6b

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c666355e60ddb4748ead3bdd983e3f7f2224aaf0

### Commit Message
```
[PATCH] media: radio-raremono: change devm_k*alloc to k*alloc

Change devm_k*alloc to k*alloc to manually allocate memory

The manual allocation and freeing of memory is necessary because when
the USB radio is disconnected, the memory associated with devm_k*alloc
is freed. Meaning if we still have unresolved references to the radio
device, then we get use-after-free errors.

This patch fixes this by manually allocating memory, and freeing it in
the v4l2.release callback that gets called when the last radio device
exits.

Reported-and-tested-by: syzbot+a4387f5b6b799f6becbf@syzkaller.appspotmail.com

Signed-off-by: Luke Nowakowski-Krijger <lnowakow@eng.ucsd.edu>
Signed-off-by: Hans Verkuil <hverkuil-cisco@xs4all.nl>
[hverkuil-cisco@xs4all.nl: cleaned up two small checkpatch.pl warnings]
[hverkuil-cisco@xs4all.nl: prefix subject with driver name]
Signed-off-by: Mauro Carvalho Chehab <mchehab+samsung@kernel.org>
---
 drivers/media/radio/radio-raremono.c | 30 +++++++++++++++++++++-------
 1 file changed, 23 insertions(+), 7 deletions(-)
```

### File: `drivers/media/radio/radio-raremono.c`

**Changed lines:**
```diff
+static void raremono_device_release(struct v4l2_device *v4l2_dev)
+{
+	struct raremono_device *radio = to_raremono_dev(v4l2_dev);
+
+	kfree(radio->buffer);
+	kfree(radio);
+}
+
-	radio = devm_kzalloc(&intf->dev, sizeof(struct raremono_device), GFP_KERNEL);
-	if (radio)
-		radio->buffer = devm_kmalloc(&intf->dev, BUFFER_LENGTH, GFP_KERNEL);
-
-	if (!radio || !radio->buffer)
+	radio = kzalloc(sizeof(*radio), GFP_KERNEL);
+	if (!radio)
+		return -ENOMEM;
+	radio->buffer = kmalloc(BUFFER_LENGTH, GFP_KERNEL);
+	if (!radio->buffer) {
+		kfree(radio);
+	}
-		return -ENODEV;
+		retval = -ENODEV;
+		goto free_mem;
-		return retval;
+		goto free_mem;
+	radio->v4l2_dev.release = raremono_device_release;
+
+free_mem:
+	kfree(radio->buffer);
+	kfree(radio);
```

## Section 2
- **Source**: https://github.com/google/kasan/commit/69bbe8c72e6f78d30efd42abefc2b49e0dfa2ac9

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
