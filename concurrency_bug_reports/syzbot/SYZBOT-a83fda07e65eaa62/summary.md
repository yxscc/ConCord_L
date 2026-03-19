# SYZBOT-a83fda07e65eaa62 - Syzbot Bug Report

## Title
KCSAN: data-race in dccp_connect / dccp_sendmsg (3)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=a83fda07e65eaa6247ec2d529bc336c046c70c22
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a47e598fbd8617967e49d85c49c22f9fc642704c (dccp: fix data-race around dp->dccps_mss_cache)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/dccp/output.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n190 (net/dccp/output.c:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/dccp/output.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n551 (net/dccp/output.c:551)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/dccp/ipv4.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n135 (net/dccp/ipv4.c:135)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n666 (net/ipv4/af_inet.c:666)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n730 (net/ipv4/af_inet.c:730)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n1992 (net/socket.c:1992)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2009 (net/socket.c:2009)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2019 (net/socket.c:2019)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2016 (net/socket.c:2016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2016 (net/socket.c:2016)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/dccp/proto.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n742 (net/dccp/proto.c:742)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n830 (net/ipv4/af_inet.c:830)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n725 (net/socket.c:725)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n748 (net/socket.c:748)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2134 (net/socket.c:2134)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2146 (net/socket.c:2146)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2142 (net/socket.c:2142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n2142 (net/socket.c:2142)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ec351c8f2e6211054e51e661589cddd1fe856425#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ec351c8f2e6211054e51e661589cddd1fe856425 (ec351c8f2e62)