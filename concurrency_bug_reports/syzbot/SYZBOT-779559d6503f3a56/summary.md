# SYZBOT-779559d6503f3a56 - Syzbot Bug Report

## Title
WARNING: ODEBUG bug in net_dm_cmd_trace

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: syz
- **Crash Count**: unreliable

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=779559d6503f3a56213d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=9398e9c0b1d44eeb700e9e766c02bcc765c82570 (drop_monitor: Perform cleanup upon probe registration failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/commit/?id=4192f7b5768912ceda82be2f83c87ea7181f9980 (drm/amdgpu: unmap register bar on device init failure)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/linux/list.h?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n135 (include/linux/list.h:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/debugobjects.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n505 (lib/debugobjects.c:505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/debugobjects.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n505 (lib/debugobjects.c:505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/debugobjects.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n505 (lib/debugobjects.c:505)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/lib/debugobjects.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n588 (lib/debugobjects.c:588)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/time/timer.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n722 (kernel/time/timer.c:722)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/time/timer.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n770 (kernel/time/timer.c:770)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/kernel/time/timer.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n814 (kernel/time/timer.c:814)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/drop_monitor.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1111 (net/core/drop_monitor.c:1111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/drop_monitor.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1188 (net/core/drop_monitor.c:1188)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/drop_monitor.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1295 (net/core/drop_monitor.c:1295)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/core/drop_monitor.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1339 (net/core/drop_monitor.c:1339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/genetlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n739 (net/netlink/genetlink.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/genetlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n783 (net/netlink/genetlink.c:783)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/genetlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n800 (net/netlink/genetlink.c:800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n2502 (net/netlink/af_netlink.c:2502)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/genetlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n811 (net/netlink/genetlink.c:811)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1312 (net/netlink/af_netlink.c:1312)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1338 (net/netlink/af_netlink.c:1338)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/netlink/af_netlink.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n1927 (net/netlink/af_netlink.c:1927)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n652 (net/socket.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n672 (net/socket.c:672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n2348 (net/socket.c:2348)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n2402 (net/socket.c:2402)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n2435 (net/socket.c:2435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/arch/x86/entry/common.c?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0 (d310ec03a34e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=d310ec03a34e92a77302edb804f7d68ee4f01ba0 (d310ec03a34e)