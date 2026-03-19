# SYZBOT-2f807f4d3a2a4e87 - Syzbot Bug Report

## Title
general protection fault in trace_probe_unlink

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: 2
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=2f807f4d3a2a4e87f18f
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=d59fae6fea39efe65bb3d3310aaa2a54b5f55c0d (tracing/kprobe: Fix NULL pointer access in trace_porbe_unlink())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=ca89bc071d5e4e981dcc52e0ca90f4500d332e42 (tracing/kprobe: Add multi-probe per event support)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/list_debug.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n51 (lib/list_debug.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/list.h?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n131 (include/linux/list.h:131)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/include/linux/list.h?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n190 (include/linux/list.h:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_probe.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n959 (kernel/trace/trace_probe.c:959)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_probe.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n973 (kernel/trace/trace_probe.c:973)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_probe.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n1011 (kernel/trace/trace_probe.c:1011)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_uprobe.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n353 (kernel/trace/trace_uprobe.c:353)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_uprobe.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n1508 (kernel/trace/trace_uprobe.c:1508)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/trace/trace_event_perf.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n314 (kernel/trace/trace_event_perf.c:314)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n8898 (kernel/events/core.c:8898)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10184 (kernel/events/core.c:10184)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10228 (kernel/events/core.c:10228)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10505 (kernel/events/core.c:10505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10887 (kernel/events/core.c:10887)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10989 (kernel/events/core.c:10989)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10871 (kernel/events/core.c:10871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/kernel/events/core.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n10871 (kernel/events/core.c:10871)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/arch/x86/entry/common.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/tree/lib/list_debug.c?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68#n51 (lib/list_debug.c:51)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68 (2015a28f2cd5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=eb2f12732f67eea9914f1c37c1f10d27127063c6 (eb2f12732f67)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=a4b5b2e06e424454b690b31a9a965990b9eb60c1 (a4b5b2e06e42)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f84e1c16f08d7d1d6955f8f1c2e6cc0587d6d14c (f84e1c16f08d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=f84e1c16f08d7d1d6955f8f1c2e6cc0587d6d14c (f84e1c16f08d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68 (2015a28f2cd5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=2015a28f2cd57fc46ad14d1a763ca658d82ebc68 (2015a28f2cd5)