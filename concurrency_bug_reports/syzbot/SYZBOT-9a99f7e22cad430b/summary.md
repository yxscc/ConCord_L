# SYZBOT-9a99f7e22cad430b - Syzbot Bug Report

## Title
WARNING: suspicious RCU usage in corrupted (2)

- **Crash Type**: WARNING
- **Subsystem**: 
- **Reproducer**: 4
- **Bisect**: C
- **Crash Count**: unreliable

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=9a99f7e22cad430b87fc8d22f31138a994396435
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4e43e64d0f1332fcc503babad4dc31aead7131ca (ipv6: fix lockdep splat in in6_dump_addrs())
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=b9fc8b4a591811546fec2dbef7e9f809362100c9 (bpf: Add kernel/modules BTF presence checks to bpftool feature command)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/addrconf.c?id=f0ec9c65a8d67e50a16745e62a336355ddf5d03e#n5175 (net/ipv6/addrconf.c:5175)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f0ec9c65a8d67e50a16745e62a336355ddf5d03e (f0ec9c65a8d6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f0ec9c65a8d67e50a16745e62a336355ddf5d03e (f0ec9c65a8d6)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b13baccc3850ca8b8cccbf8ed9912dbaa0fdf7f3 (b13baccc3850)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=5d04b0b634bb4739f421a1a1a62d666a69cefb10 (5d04b0b634bb)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7e5e8ec7dbd8504fdd04b5f6c9b6a207e54c4c6c (7e5e8ec7dbd8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=7e5e8ec7dbd8504fdd04b5f6c9b6a207e54c4c6c (7e5e8ec7dbd8)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=6d0c806803170f120f8cb97b321de7bd89d3a791 (6d0c80680317)