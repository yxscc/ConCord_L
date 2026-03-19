# Patch Context: SYZBOT-bbc3a11c4da63c1b

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=c75d1d5248c0c97996051809ad0e9f154ba5d76e

### Commit Message
```
[PATCH] bonding: check return value of register_netdevice() in
 bond_newlink()

Very similar to commit 544f287b8495
("bonding: check error value of register_netdevice() immediately"),
we should immediately check the return value of register_netdevice()
before doing anything else.

Fixes: 005db31d5f5f ("bonding: set carrier off for devices created through netlink")
Reported-and-tested-by: syzbot+bbc3a11c4da63c1b74d6@syzkaller.appspotmail.com
Cc: Beniamino Galvani <bgalvani@redhat.com>
Cc: Taehee Yoo <ap420073@gmail.com>
Cc: Jay Vosburgh <j.vosburgh@gmail.com>
Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/bonding/bond_netlink.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `drivers/net/bonding/bond_netlink.c`

**Changed lines:**
```diff
-
-	netif_carrier_off(bond_dev);
+		netif_carrier_off(bond_dev);
```

## Section 2
- **Source**: https://github.com/congwang/linux/commit/0c4730899d74907fdcf1c64da6add2c70407fef1

### Commit Message
```
[PATCH] bonding: fix register_netdevice() in bond_newlink()

Signed-off-by: Cong Wang <xiyou.wangcong@gmail.com>
---
 drivers/net/bonding/bond_netlink.c | 3 +--
 1 file changed, 1 insertion(+), 2 deletions(-)
```

### File: `drivers/net/bonding/bond_netlink.c`

**Changed lines:**
```diff
-
-	netif_carrier_off(bond_dev);
+		netif_carrier_off(bond_dev);
```
