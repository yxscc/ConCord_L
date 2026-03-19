# SYZBOT-27771d4abcd9b7a1 - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in wiphy_apply_custom_regulatory

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=27771d4abcd9b7a1f5d3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=51d62f2f2c501a93d9a6a46f43731f984e227764 (cfg80211: Save the regulatory domain with a lock)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=beee246951571cc5452176f3dbfe9aa5a10ba2b9 (cfg80211: Save the regulatory domain when setting custom regulatory)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/reg.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n144 (net/wireless/reg.c:144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n810 (net/netlink/genetlink.c:810)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n33 (net/netlink/genetlink.c:33)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n798 (net/netlink/genetlink.c:798)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n79 (lib/dump_stack.c:79)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n120 (lib/dump_stack.c:120)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/reg.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n144 (net/wireless/reg.c:144)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/wireless/reg.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n2574 (net/wireless/reg.c:2574)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireless/mac80211_hwsim.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n3247 (drivers/net/wireless/mac80211_hwsim.c:3247)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/drivers/net/wireless/mac80211_hwsim.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n3822 (drivers/net/wireless/mac80211_hwsim.c:3822)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n739 (net/netlink/genetlink.c:739)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n783 (net/netlink/genetlink.c:783)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n800 (net/netlink/genetlink.c:800)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n2494 (net/netlink/af_netlink.c:2494)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/genetlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n811 (net/netlink/genetlink.c:811)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n1304 (net/netlink/af_netlink.c:1304)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n1330 (net/netlink/af_netlink.c:1330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/netlink/af_netlink.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n1919 (net/netlink/af_netlink.c:1919)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n652 (net/socket.c:652)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n672 (net/socket.c:672)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n2336 (net/socket.c:2336)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n2390 (net/socket.c:2390)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n2423 (net/socket.c:2423)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=d635a69dd4981cc51f90293f5f64268620ed1565#n46 (arch/x86/entry/common.c:46)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d635a69dd4981cc51f90293f5f64268620ed1565 (d635a69dd498)