# SYZBOT-d82643ba80bf6937 - Syzbot Bug Report

## Title
KASAN: use-after-free Read in crypto_morus640_decrypt_chunk

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=d82643ba80bf6937cd44
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a81ae8095712d1513fe8d58527c92c439b43233e (crypto: morus640 - Fix out-of-bounds access)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n111 (crypto/morus640.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n278 (crypto/morus640.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n432 (mm/kasan/report.c:432)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n111 (crypto/morus640.c:111)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n278 (crypto/morus640.c:278)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n376 (crypto/morus640.c:376)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n442 (crypto/morus640.c:442)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/morus640.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n485 (crypto/morus640.c:485)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/crypto/aead.h?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n370 (include/crypto/aead.h:370)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/algif_aead.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n315 (crypto/algif_aead.c:315)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/crypto/algif_aead.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n334 (crypto/algif_aead.c:334)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n818 (net/socket.c:818)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n825 (net/socket.c:825)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n2323 (net/socket.c:2323)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n2372 (net/socket.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n2382 (net/socket.c:2382)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n2379 (net/socket.c:2379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n2379 (net/socket.c:2379)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f5b7769eb0400ec5217a47e41148a9f816ca1f9f (f5b7769eb040)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f0dc7f9c6dd99891611fca5849cbc4c6965b690e (f0dc7f9c6dd9)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=f0dc7f9c6dd99891611fca5849cbc4c6965b690e (f0dc7f9c6dd9)