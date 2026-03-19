# Patch Context: SYZBOT-9e04e2df4a32fb66

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=5e5ff0b4b6bcb4d17b7a26ec8bcfc7dd4651684f

### Commit Message
```
[PATCH] USB: cdc-wdm: Fix use after free in
 service_outstanding_interrupt().

syzbot is reporting UAF at usb_submit_urb() [1], for
service_outstanding_interrupt() is not checking WDM_DISCONNECTING
before calling usb_submit_urb(). Close the race by doing same checks
wdm_read() does upon retry.

Also, while wdm_read() checks WDM_DISCONNECTING with desc->rlock held,
service_interrupt_work() does not hold desc->rlock. Thus, it is possible
that usb_submit_urb() is called from service_outstanding_interrupt() from
service_interrupt_work() after WDM_DISCONNECTING was set and kill_urbs()
 from wdm_disconnect() completed. Thus, move kill_urbs() in
wdm_disconnect() to after cancel_work_sync() (which makes sure that
service_interrupt_work() is no longer running) completed.

Although it seems to be safe to dereference desc->intf->dev in
service_outstanding_interrupt() even if WDM_DISCONNECTING was already set
because desc->rlock or cancel_work_sync() prevents wdm_disconnect() from
reaching list_del() before service_outstanding_interrupt() completes,
let's not emit error message if WDM_DISCONNECTING is set by
wdm_disconnect() while usb_submit_urb() is in progress.

[1] https://syzkaller.appspot.com/bug?extid=9e04e2df4a32fb661daf

Reported-by: syzbot <syzbot+9e04e2df4a32fb661daf@syzkaller.appspotmail.com>
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Cc: stable <stable@vger.kernel.org>
Link: https://lore.kernel.org/r/620e2ee0-b9a3-dbda-a25b-a93e0ed03ec5@i-love.sakura.ne.jp
Signed-off-by: Greg Kroah-Hartman <gregkh@linuxfoundation.org>
---
 drivers/usb/class/cdc-wdm.c | 16 +++++++++++++---
 1 file changed, 13 insertions(+), 3 deletions(-)
```

### File: `drivers/usb/class/cdc-wdm.c`

**Changed lines:**
```diff
+	if (test_bit(WDM_DISCONNECTING, &desc->flags)) {
+		rv = -ENODEV;
+		goto out;
+	}
+	if (test_bit(WDM_RESETTING, &desc->flags)) {
+		rv = -EIO;
+		goto out;
+	}
+
-		dev_err(&desc->intf->dev,
-			"usb_submit_urb failed with result %d\n", rv);
+		if (!test_bit(WDM_DISCONNECTING, &desc->flags))
+			dev_err(&desc->intf->dev,
+				"usb_submit_urb failed with result %d\n", rv);
-	kill_urbs(desc);
+	kill_urbs(desc);
```

## Section 2
- **Source**: https://github.com/google/kasan/commit/5e60366d56c630e32befce7ef05c569e04391ca3

### Commit Message
```
[PATCH 1/4] powerpc: boot: include compiler_attributes.h

The kernel uses `-include` to include include/linux/compiler_types.h
into all translation units (see scripts/Makefile.lib), which #includes
compiler_attributes.h.

arch/powerpc/boot/ uses different compiler flags from the rest of the
kernel. As such, it doesn't contain the definitions from these headers,
and redefines a few that it needs.

For the purpose of enabling -Wimplicit-fallthrough for ppc, include
compiler_attributes.h via `-include`.

It was also noted in 6a9dc5fd6170 that we could -D__KERNEL__ and
-include compiler_types.h like the main kernel does, though testing that
produces a whole sea of warnings to cleanup. This approach is minimally
invasive. And it also helps to entice a cleanup.

Signed-off-by: Nick Desaulniers <ndesaulniers@google.com>
Tested-by: Nathan Chancellor <natechancellor@gmail.com>
Reviewed-by: Nathan Chancellor <natechancellor@gmail.com>
Acked-by: Gustavo A. R. Silva <gustavoars@kernel.org>
Acked-by: Miguel Ojeda <ojeda@kernel.org>
Acked-by: Michael Ellerman <mpe@ellerman.id.au>
Link: https://github.com/ClangBuiltLinux/linux/issues/236
[ Gustavo: Massage a bit as per Miguel's suggestion. ]
Signed-off-by: Gustavo A. R. Silva <gustavoars@kernel.org>
---
 arch/powerpc/boot/Makefile     | 1 +
 arch/powerpc/boot/decompress.c | 1 -
 2 files changed, 1 insertion(+), 1 deletion(-)
```

### File: `arch/powerpc/boot/Makefile`

**Changed lines:**
```diff
+		 -include $(srctree)/include/linux/compiler_attributes.h \
```

### File: `arch/powerpc/boot/decompress.c`

**Changed lines:**
```diff
-#define __always_inline inline
```

### File: `lib/asn1_decoder.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
```

### File: `lib/assoc_array.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
```

### File: `lib/bootconfig.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/cmdline.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
```

### File: `lib/dim/net_dim.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
```

### File: `lib/dim/rdma_dim.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-		/* fall through */
+		fallthrough;
```

### File: `lib/glob.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
```

### File: `lib/siphash.c`

**Changed lines:**
```diff
-	case 7: b |= ((u64)end[6]) << 48; /* fall through */
-	case 6: b |= ((u64)end[5]) << 40; /* fall through */
-	case 5: b |= ((u64)end[4]) << 32; /* fall through */
+	case 7: b |= ((u64)end[6]) << 48; fallthrough;
+	case 6: b |= ((u64)end[5]) << 40; fallthrough;
+	case 5: b |= ((u64)end[4]) << 32; fallthrough;
-	case 3: b |= ((u64)end[2]) << 16; /* fall through */
+	case 3: b |= ((u64)end[2]) << 16; fallthrough;
-	case 7: b |= ((u64)end[6]) << 48; /* fall through */
-	case 6: b |= ((u64)end[5]) << 40; /* fall through */
-	case 5: b |= ((u64)end[4]) << 32; /* fall through */
+	case 7: b |= ((u64)end[6]) << 48; fallthrough;
+	case 6: b |= ((u64)end[5]) << 40; fallthrough;
+	case 5: b |= ((u64)end[4]) << 32; fallthrough;
-	case 3: b |= ((u64)end[2]) << 16; /* fall through */
+	case 3: b |= ((u64)end[2]) << 16; fallthrough;
-	case 7: b |= ((u64)end[6]) << 48; /* fall through */
-	case 6: b |= ((u64)end[5]) << 40; /* fall through */
-	case 5: b |= ((u64)end[4]) << 32; /* fall through */
+	case 7: b |= ((u64)end[6]) << 48; fallthrough;
+	case 6: b |= ((u64)end[5]) << 40; fallthrough;
+	case 5: b |= ((u64)end[4]) << 32; fallthrough;
-	case 3: b |= ((u64)end[2]) << 16; /* fall through */
+	case 3: b |= ((u64)end[2]) << 16; fallthrough;
-	case 7: b |= ((u64)end[6]) << 48; /* fall through */
-	case 6: b |= ((u64)end[5]) << 40; /* fall through */
-	case 5: b |= ((u64)end[4]) << 32; /* fall through */
+	case 7: b |= ((u64)end[6]) << 48; fallthrough;
+	case 6: b |= ((u64)end[5]) << 40; fallthrough;
+	case 5: b |= ((u64)end[4]) << 32; fallthrough;
-	case 3: b |= ((u64)end[2]) << 16; /* fall through */
+	case 3: b |= ((u64)end[2]) << 16; fallthrough;
-	case 3: b |= ((u32)end[2]) << 16; /* fall through */
+	case 3: b |= ((u32)end[2]) << 16; fallthrough;
-	case 3: b |= ((u32)end[2]) << 16; /* fall through */
+	case 3: b |= ((u32)end[2]) << 16; fallthrough;
```

### File: `lib/ts_fsm.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
```

### File: `lib/vsprintf.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/xz/xz_dec_lzma2.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/xz/xz_dec_stream.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/zstd/bitstream.h`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/zstd/compress.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
```

### File: `lib/zstd/decompress.c`

**Changed lines:**
```diff
-			/* fall through */
+			fallthrough;
-		/* fall through */
+		fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
-			/* fall through */
+			fallthrough;
```

### File: `lib/zstd/huf_compress.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
-		/* fall through */
+		fallthrough;
```

### File: `arch/powerpc/kernel/prom_init.c`

**Changed lines:**
```diff
+		break;
```

### File: `arch/powerpc/kernel/uprobes.c`

**Changed lines:**
```diff
+		break;
```

### File: `arch/powerpc/perf/imc-pmu.c`

**Changed lines:**
```diff
+		break;
```

### File: `lib/cmdline.c`

**Changed lines:**
```diff
+		fallthrough;
```

### File: `lib/kstrtox.c`

**Changed lines:**
```diff
+		break;
```

### File: `lib/nlattr.c`

**Changed lines:**
```diff
-		/* fall through */
+		fallthrough;
```

### File: `lib/vsprintf.c`

**Changed lines:**
```diff
+		break;
```

### File: `lib/zlib_inflate/inflate.c`

**Changed lines:**
```diff
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
-	    /* fall through */
+	    fallthrough;
```

### File: `lib/zstd/bitstream.h`

**Changed lines:**
```diff
+			fallthrough;
```

### File: `lib/zstd/huf_compress.c`

**Changed lines:**
```diff
+		fallthrough;
```
