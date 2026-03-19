# SYZBOT-cda34bd663228efd - Syzbot Bug Report

## Title
KASAN: use-after-free in aead_recvmsg

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=cda34bd663228efdb6334c4c3eaf9b7af771a9b6
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b32a7dc8aef1882fbf983eb354837488cc9d54dc (crypto: algif_aead - fix reference counting of null skcipher)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/crypto/aead.h?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n198 (include/crypto/aead.h:198)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/include/crypto/aead.h?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n330 (include/crypto/aead.h:330)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/algif_aead.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n308 (crypto/algif_aead.c:308)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/crypto/algif_aead.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n329 (crypto/algif_aead.c:329)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n805 (net/socket.c:805)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n812 (net/socket.c:812)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n2207 (net/socket.c:2207)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n2252 (net/socket.c:2252)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n2264 (net/socket.c:2264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/tree/net/socket.c?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4#n2259 (net/socket.c:2259)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4 (5e54b3c12027)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5e54b3c1202765ae62de24a160f1eaf6b0ebf9d4 (5e54b3c12027)