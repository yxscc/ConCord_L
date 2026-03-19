# Patch Context: SYZBOT-915a8416bf15895b

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/davem/net.git/commit/?id=3d7cb6b04c3f3115719235cc6866b10326de34cd

### Commit Message
```
[PATCH] Linux 5.19

---
 Makefile | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### File: `Makefile`

**Changed lines:**
```diff
-EXTRAVERSION = -rc8
+EXTRAVERSION =
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/netdev/net.git/commit/?id=40b4ac880e21d917da7f3752332fa57564a4c202

### Commit Message
```
[PATCH] net: lan966x: fix checking for return value of
 platform_get_irq_byname()

The platform_get_irq_byname() returns non-zero IRQ number
or negative error number. "if (irq)" always true, chang it
to "if (irq > 0)"

Signed-off-by: Li Qiong <liqiong@nfschina.com>
Signed-off-by: David S. Miller <davem@davemloft.net>
---
 drivers/net/ethernet/microchip/lan966x/lan966x_main.c | 8 ++++----
 1 file changed, 4 insertions(+), 4 deletions(-)
```

### File: `drivers/net/ethernet/microchip/lan966x/lan966x_main.c`

**Changed lines:**
```diff
-	if (lan966x->ana_irq) {
+	if (lan966x->ana_irq > 0) {
-	if (lan966x->ptp_irq)
+	if (lan966x->ptp_irq > 0)
-	if (lan966x->ptp_ext_irq)
+	if (lan966x->ptp_ext_irq > 0)
-	if (lan966x->ana_irq) {
+	if (lan966x->ana_irq > 0) {
```

## Section 3
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=3cfbc6ac22d62d0a06be9ce2996ba9fed75436cd

### Commit Message
```
[PATCH] Bluetooth: hci_sync: fix double mgmt_pending_free() in
 remove_adv_monitor()

syzbot is reporting double kfree() at remove_adv_monitor() [1], for
commit 7cf5c2978f23fdbb ("Bluetooth: hci_sync: Refactor remove Adv
Monitor") forgot to remove duplicated mgmt_pending_remove() when
merging "if (err) {" path and "if (!pending) {" path.

Link: https://syzkaller.appspot.com/bug?extid=915a8416bf15895b8e07 [1]
Reported-by: syzbot <syzbot+915a8416bf15895b8e07@syzkaller.appspotmail.com>
Fixes: 7cf5c2978f23fdbb ("Bluetooth: hci_sync: Refactor remove Adv Monitor")
Signed-off-by: Tetsuo Handa <penguin-kernel@I-love.SAKURA.ne.jp>
Signed-off-by: Luiz Augusto von Dentz <luiz.von.dentz@intel.com>
---
 net/bluetooth/mgmt.c | 1 -
 1 file changed, 1 deletion(-)
```

### File: `net/bluetooth/mgmt.c`

**Changed lines:**
```diff
-		mgmt_pending_remove(cmd);
```
