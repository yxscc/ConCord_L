# SYZBOT-ebe648a84e878476 - Syzbot Bug Report

## Title
KCSAN: data-race in __bpf_lru_list_rotate / __htab_lru_percpu_map_update_elem (5)

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=ebe648a84e8784763f82
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=ee9fd0ac3017c4313be91a220a9ac4c99dde7ad4 (bpf: Address KCSAN report on bpf_lru_list)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.h?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n71 (kernel/bpf/bpf_lru_list.h:71)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/hashtab.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n1351 (kernel/bpf/hashtab.c:1351)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/hashtab.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n2372 (kernel/bpf/hashtab.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n204 (kernel/bpf/syscall.c:204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n1702 (kernel/bpf/syscall.c:1702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n4568 (kernel/bpf/syscall.c:4568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5176 (kernel/bpf/syscall.c:5176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5174 (kernel/bpf/syscall.c:5174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5174 (kernel/bpf/syscall.c:5174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n44 (kernel/bpf/bpf_lru_list.c:44)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n190 (kernel/bpf/bpf_lru_list.c:190)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n242 (kernel/bpf/bpf_lru_list.c:242)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n412 (kernel/bpf/bpf_lru_list.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/bpf_lru_list.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n497 (kernel/bpf/bpf_lru_list.c:497)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/hashtab.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n301 (kernel/bpf/hashtab.c:301)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/hashtab.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n1335 (kernel/bpf/hashtab.c:1335)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/hashtab.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n2372 (kernel/bpf/hashtab.c:2372)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n204 (kernel/bpf/syscall.c:204)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n1702 (kernel/bpf/syscall.c:1702)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n4568 (kernel/bpf/syscall.c:4568)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5176 (kernel/bpf/syscall.c:5176)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5174 (kernel/bpf/syscall.c:5174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/bpf/syscall.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n5174 (kernel/bpf/syscall.c:5174)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n50 (arch/x86/entry/common.c:50)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15#n80 (arch/x86/entry/common.c:80)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=547cc9be86f4c51c51fd429ace6c2e1ef9050d15 (547cc9be86f4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dad9774deaf1cf8e8f7483310dfb2690310193d2 (dad9774deaf1)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=99ec1ed7c2ed358280588ab1d013387e8c7a9333 (99ec1ed7c2ed)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=7877cb91f1081754a1487c144d85dc0d2e2e7fc4 (7877cb91f108)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=9d646009f65d62d32815f376465a3b92d8d9b046 (9d646009f65d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=27e462c8fad4bf04ec4f81f8539ce6fa947ead3a (27e462c8fad4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ae8373a5add4ea39f032563cf12a02946d1e3546 (ae8373a5add4)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=421ca22e313871d4104617bab077b275b30950ae (421ca22e3138)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=105131df9c3b27673392a6b7ff356360188dc869 (105131df9c3b)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1dc3731daf1f350cfd631b5559aac865ab2fbb4c (1dc3731daf1f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=17784de648be93b4eef0ef8fe28a16ff04feecc7 (17784de648be)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1a5304fecee523060f26e2778d9d8e33c0562df3 (1a5304fecee5)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=6a66fdd29ea1695d615fcc93dccfb6dbe2f53b1d (6a66fdd29ea1)