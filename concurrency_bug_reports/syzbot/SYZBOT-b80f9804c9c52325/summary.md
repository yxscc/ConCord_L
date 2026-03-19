# SYZBOT-b80f9804c9c52325 - Syzbot Bug Report

## Title
possible deadlock (2)

- **Crash Type**: 
- **Subsystem**: 
- **Reproducer**: -1
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?id=b80f9804c9c52325a0fd34df04f5c05bc238a23d
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=2b4f27c36bcd46e820ddb9a8e6fe6a63fa4250b8 (crypto: skcipher - set walk.iv for zero-length inputs)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/uapi/linux/byteorder/little_endian.h?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n58 (include/uapi/linux/byteorder/little_endian.h:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n19 (crypto/chacha20_generic.c:19)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n58 (crypto/chacha20_generic.c:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n91 (crypto/chacha20_generic.c:91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/crypto/chacha20_glue.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n78 (arch/x86/crypto/chacha20_glue.c:78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/crypto/skcipher.h?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n463 (include/crypto/skcipher.h:463)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/algif_skcipher.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n126 (crypto/algif_skcipher.c:126)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/algif_skcipher.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n165 (crypto/algif_skcipher.c:165)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n809 (net/socket.c:809)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n816 (net/socket.c:816)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n893 (net/socket.c:893)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/fs.h?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1766 (include/linux/fs.h:1766)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1501 (fs/aio.c:1501)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1611 (fs/aio.c:1611)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1682 (fs/aio.c:1682)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1707 (fs/aio.c:1707)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/aio.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n1704 (fs/aio.c:1704)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/uapi/linux/byteorder/little_endian.h?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n58 (include/uapi/linux/byteorder/little_endian.h:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n19 (crypto/chacha20_generic.c:19)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n58 (crypto/chacha20_generic.c:58)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/chacha20_generic.c?id=d39a01eff9af1045f6e30ff9db40310517c4b45f#n91 (crypto/chacha20_generic.c:91)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d39a01eff9af1045f6e30ff9db40310517c4b45f (d39a01eff9af)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=50c4c4e268a2d7a3e58ebb698ac74da0de40ae36 (50c4c4e268a2)