# SYZBOT-3168625f36f4a539 - Syzbot Bug Report

## Title
KASAN: slab-use-after-free Read in bch2_copygc

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 19
- **Bisect**: C
- **Crash Count**: done

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=3168625f36f4a539237e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c02b943f7d127caf43f49ab6c9eaf8e1b082b9af (bcachefs: Fix reference to invalid bucket in copygc)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=82067c916994dd1bfec65496144dc16e17899e36 (bcachefs: buckets_in_flight on stack)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n87 (mm/kasan/generic.c:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n104 (mm/kasan/generic.c:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n129 (mm/kasan/generic.c:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n161 (mm/kasan/generic.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n180 (mm/kasan/generic.c:180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n189 (mm/kasan/generic.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/instrumented.h?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n68 (include/linux/instrumented.h:68)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/asm-generic/bitops/instrumented-non-atomic.h?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n141 (include/asm-generic/bitops/instrumented-non-atomic.h:141)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/backpointers.h?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n194 (fs/bcachefs/backpointers.h:194)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/movinggc.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n78 (fs/bcachefs/movinggc.c:78)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/movinggc.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n157 (fs/bcachefs/movinggc.c:157)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/movinggc.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n221 (fs/bcachefs/movinggc.c:221)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/bcachefs/movinggc.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n409 (fs/bcachefs/movinggc.c:409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/kthread.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n464 (kernel/kthread.c:464)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/kernel/process.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n148 (arch/x86/kernel/process.c:148)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/entry_64.S?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n245 (arch/x86/entry/entry_64.S:245)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n87 (mm/kasan/generic.c:87)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n104 (mm/kasan/generic.c:104)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n129 (mm/kasan/generic.c:129)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n161 (mm/kasan/generic.c:161)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n180 (mm/kasan/generic.c:180)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/generic.c?id=d006330be3f782ff3fb7c3ed51e617e01f29a465#n189 (mm/kasan/generic.c:189)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d006330be3f782ff3fb7c3ed51e617e01f29a465 (d006330be3f7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=7482bb149b9f4e2c9f195a3fcb2af2f2b5aa8307 (7482bb149b9f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b9a10f876409bf3768178f4aded199e193ddbe33 (b9a10f876409)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fb679c832b6497f19fffb8274c419783909c0912 (fb679c832b64)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=fab1beda7597fac1cecc01707d55eadb6bbe773c (fab1beda7597)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=b6add54ba61890450fa54fd9327d10fdfd653439 (b6add54ba618)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8d084337a32fde0ffa59d5f70d07a54987911ba1 (8d084337a32f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2b38afce25c4e1b8f943ff4f0a2b51d6c40f2ed2 (2b38afce25c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=2b38afce25c4e1b8f943ff4f0a2b51d6c40f2ed2 (2b38afce25c4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=c30a13538d9f8b2a60b2f6b26abe046dea10aa12 (c30a13538d9f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=89748acdf226fd1a8775ff6fa2703f8412b286c8 (89748acdf226)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=302f88ff3584a4ed7a169e534ba5c75d9ca92048 (302f88ff3584)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=5f33ebd2018ced2600b3fad2f8e2052498eb4072 (5f33ebd2018c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=e2291551827fe5d2d3758c435c191d32b6d1350e (e2291551827f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=4c06e63b92038fadb566b652ec3ec04e228931e8 (4c06e63b9203)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=aaf724ed69264719550ec4f194d3ab17b886af9a (aaf724ed6926)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=52da431bf03b5506203bca27fe14a97895c80faf (52da431bf03b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=18531f4d1c8c47c4796289dbbc1ab657ffa063d2 (18531f4d1c8c)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=8f5ae30d69d7543eee0d70083daf4de8fe15d585 (8f5ae30d69d7)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/arm64/linux.git/log/?id=7482bb149b9f4e2c9f195a3fcb2af2f2b5aa8307 (7482bb149b9f)