# SYZBOT-709f2810a6a05f11 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in tls_push_record

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: C
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=709f2810a6a05f11d4d3
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=a447da7d00410278c90d3576782a43f8b675d7be (tls: fix use-after-free in tls_push_record)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/tls.h?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n339 (include/net/tls.h:339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tls/tls_sw.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n239 (net/tls/tls_sw.c:239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/lib/dump_stack.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n113 (lib/dump_stack.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n256 (mm/kasan/report.c:256)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n354 (mm/kasan/report.c:354)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n412 (mm/kasan/report.c:412)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/mm/kasan/report.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n435 (mm/kasan/report.c:435)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/net/tls.h?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n339 (include/net/tls.h:339)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tls/tls_sw.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n239 (net/tls/tls_sw.c:239)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tls/tls_sw.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n276 (net/tls/tls_sw.c:276)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tls/tls_main.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n164 (net/tls/tls_main.c:164)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/tls/tls_main.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n264 (net/tls/tls_main.c:264)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv4/af_inet.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n427 (net/ipv4/af_inet.c:427)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/ipv6/af_inet6.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n459 (net/ipv6/af_inet6.c:459)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n599 (net/socket.c:599)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/net/socket.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n1150 (net/socket.c:1150)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n209 (fs/file_table.c:209)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/fs/file_table.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n243 (fs/file_table.c:243)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/task_work.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n113 (kernel/task_work.c:113)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/include/linux/task_work.h?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n22 (include/linux/task_work.h:22)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n865 (kernel/exit.c:865)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n968 (kernel/exit.c:968)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n979 (kernel/exit.c:979)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n977 (kernel/exit.c:977)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/kernel/exit.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n977 (kernel/exit.c:977)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/arch/x86/entry/common.c?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226#n290 (arch/x86/entry/common.c:290)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ca04b3cca11acbaf904f707f2d9ca9654d7cc226 (ca04b3cca11a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ba4dbdedd3edc2798659bcd8b1a184ea8bdd04dc (ba4dbdedd3ed)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=be779f03d563981c65cc7417cc5e0dbbc5b89d30 (be779f03d563)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=843789f6dd6ae1651a77ac99c13bcaf191ebe05c (843789f6dd6a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=005c1c0eac82d76214581e9698ee183c2df9f3c6 (005c1c0eac82)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=3a979e8c07e3ee9933016368db0a55943b00a089 (3a979e8c07e3)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=13405468f49d4b6e014fdf376f46393f9590769d (13405468f49d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/log/?id=526674536360a4c508e84f67314c2028e45e1bf2 (526674536360)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=d0fbad0aec1df29717fab736eb24c8a49cf2c70b (d0fbad0aec1d)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1904148a361a07fb2d7cba1261d1d2c2f33c8d2e (1904148a361a)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=f57494321cbf5b1e7769b6135407d2995a369e28 (f57494321cbf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=1abd8a8f39cd9a2925149000056494523c85643a (1abd8a8f39cd)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=ba4dbdedd3edc2798659bcd8b1a184ea8bdd04dc (ba4dbdedd3ed)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=410feb75de245664d66bc05ab2e2412751d10acf (410feb75de24)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/log/?id=dd52cb879063ca5470d5a093c32180ba74fa528e (dd52cb879063)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/log/?id=70ba5b6db96ff7324b8cfc87e0d0383cf59c9677 (70ba5b6db96f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=4cd328f83916ce1df69bed43c84af75e0c3d6f2d (4cd328f83916)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=eaf47b17a77fda841a1102d76c15161ee438b347 (eaf47b17a77f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=1ffdd8e1643f6ce28792edd3314be84167faabf1 (1ffdd8e1643f)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=21ad1173589ef63a93f94e05c879393e2c27588c (21ad1173589e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=21ad1173589ef63a93f94e05c879393e2c27588c (21ad1173589e)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=9c5904904b8844edb3ce8f8185b55c8e268b9e18 (9c5904904b88)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net-next.git/log/?id=13405468f49d4b6e014fdf376f46393f9590769d (13405468f49d)