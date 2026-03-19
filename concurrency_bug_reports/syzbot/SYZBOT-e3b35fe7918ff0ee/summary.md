# SYZBOT-e3b35fe7918ff0ee - Syzbot Bug Report

## Title
KCSAN: data-race in sctp_assoc_migrate / sctp_hash_obj

- **Crash Type**: KCSAN
- **Subsystem**: 
- **Reproducer**: 6
- **Bisect**: 
- **Crash Count**: 

## References
- Syzbot: https://syzkaller.appspot.com/bug?extid=e3b35fe7918ff0ee474e
- Fix: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=312434617cb16be5166316cf9d08ba760b1042a1 (sctp: cache netns in sctp_ep_common)