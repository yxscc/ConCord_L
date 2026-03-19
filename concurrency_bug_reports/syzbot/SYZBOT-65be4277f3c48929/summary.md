# SYZBOT-65be4277f3c48929 - Syzbot Bug Report

## Title
KASAN: use-after-free Write in rtl_fw_do_work (2)

- **Crash Type**: KASAN
- **Subsystem**: 
- **Reproducer**: 22
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=65be4277f3c489293939
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=4dfde294b9792dcf8615b55c58f093d544f472f0 (rtlwifi: rise completion at the last step of firmware callback)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/drivers/net/wireless/realtek/rtlwifi/core.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n93 (drivers/net/wireless/realtek/rtlwifi/core.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/lib/dump_stack.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n77 (lib/dump_stack.c:77)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/lib/dump_stack.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n118 (lib/dump_stack.c:118)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/mm/kasan/report.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n385 (mm/kasan/report.c:385)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/mm/kasan/report.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n545 (mm/kasan/report.c:545)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/mm/kasan/report.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n562 (mm/kasan/report.c:562)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/drivers/net/wireless/realtek/rtlwifi/core.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n93 (drivers/net/wireless/realtek/rtlwifi/core.c:93)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/drivers/base/firmware_loader/main.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n1079 (drivers/base/firmware_loader/main.c:1079)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/kernel/workqueue.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n2272 (kernel/workqueue.c:2272)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/kernel/workqueue.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n2418 (kernel/workqueue.c:2418)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/kernel/kthread.c?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n292 (kernel/kthread.c:292)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/tree/arch/x86/entry/entry_64.S?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2#n296 (arch/x86/entry/entry_64.S:296)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/log/?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2 (a256e24021bf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/log/?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2 (a256e24021bf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/log/?id=a256e24021bf7ceedd29fe65eb45c7adfffffad2 (a256e24021bf)
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/gregkh/usb.git/log/?id=b175d273d4e4100b66e68f0675fef7a3c07a7957 (b175d273d4e4)