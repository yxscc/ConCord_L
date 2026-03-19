# Patch Context: SYZBOT-c2f1558d49e25cc3

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=37f96694cf73ba116993a9d2d99ad6a75fa7fdb0

### Commit Message
```
[PATCH] crypto: af_alg - Use bh_lock_sock in sk_destruct

As af_alg_release_parent may be called from BH context (most notably
due to an async request that only completes after socket closure,
or as reported here because of an RCU-delayed sk_destruct call), we
must use bh_lock_sock instead of lock_sock.

Reported-by: syzbot+c2f1558d49e25cc36e5e@syzkaller.appspotmail.com
Reported-by: Eric Dumazet <eric.dumazet@gmail.com>
Fixes: c840ac6af3f8 ("crypto: af_alg - Disallow bind/setkey/...")
Cc: <stable@vger.kernel.org>
Signed-off-by: Herbert Xu <herbert@gondor.apana.org.au>
---
 crypto/af_alg.c | 6 ++++--
 1 file changed, 4 insertions(+), 2 deletions(-)
```

### File: `crypto/af_alg.c`

**Changed lines:**
```diff
-	lock_sock(sk);
+	local_bh_disable();
+	bh_lock_sock(sk);
-	release_sock(sk);
+	bh_unlock_sock(sk);
+	local_bh_enable();
```
