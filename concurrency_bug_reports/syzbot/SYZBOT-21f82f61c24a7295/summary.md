# SYZBOT-21f82f61c24a7295 - Syzbot Bug Report

## Title
linux-next test error: WARNING: suspicious RCU usage in ipmr_device_event

- **Crash Type**: linux-next test error
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=21f82f61c24a7295edf5
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a14fbcd4f157a5a97b6013289205559d246c5021 (ipmr: Fix RCU list debugging warning)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ipmr.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1757 (net/ipv4/ipmr.c:1757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/compiler.h?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n250 (include/linux/compiler.h:250)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/include/asm/atomic64_64.h?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n34 (arch/x86/include/asm/atomic64_64.h:34)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/asm-generic/atomic-instrumented.h?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n856 (include/asm-generic/atomic-instrumented.h:856)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/asm-generic/atomic-long.h?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n41 (include/asm-generic/atomic-long.h:41)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n615 (kernel/workqueue.c:615)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n642 (kernel/workqueue.c:642)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n2239 (kernel/workqueue.c:2239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n2243 (kernel/workqueue.c:2243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n565 (net/core/net_namespace.c:565)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv6/ip6_gre.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1602 (net/ipv6/ip6_gre.c:1602)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/dump_stack.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv4/ipmr.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1757 (net/ipv4/ipmr.c:1757)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/notifier.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n83 (kernel/notifier.c:83)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1948 (net/core/dev.c:1948)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1933 (net/core/dev.c:1933)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1960 (net/core/dev.c:1960)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1974 (net/core/dev.c:1974)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n8835 (net/core/dev.c:8835)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n10000 (net/core/dev.c:10000)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/dev.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n9999 (net/core/dev.c:9999)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/ipv6/ip6_gre.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n1605 (net/ipv6/ip6_gre.c:1605)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n189 (net/core/net_namespace.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/net/core/net_namespace.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n603 (net/core/net_namespace.c:603)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n2268 (kernel/workqueue.c:2268)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/workqueue.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n2414 (kernel/workqueue.c:2414)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/kthread.c?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n274 (kernel/kthread.c:274)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/entry_64.S?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c#n352 (arch/x86/entry/entry_64.S:352)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=8bdabd09ec86a993419c8c98a4f34c12bc902c6c (8bdabd09ec86)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aefe184e814492e36b2ca350c1522bd71b09b520 (aefe184e8144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aefe184e814492e36b2ca350c1522bd71b09b520 (aefe184e8144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=aefe184e814492e36b2ca350c1522bd71b09b520 (aefe184e8144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a5840f9618a90ecbe1617f7632482563c0ee307e (a5840f9618a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a5840f9618a90ecbe1617f7632482563c0ee307e (a5840f9618a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a5840f9618a90ecbe1617f7632482563c0ee307e (a5840f9618a9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=39a314cd1168cbcb05ebcd973098c8f1440a3064 (39a314cd1168)