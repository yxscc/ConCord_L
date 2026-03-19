# Patch Context: SYZBOT-f6e95af74472292a

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=8c70521238b7863c2af607e20bcba20f974c969b

### Commit Message
```
[PATCH] tcp: annotate data-race around challenge_timestamp

challenge_timestamp can be read an written by concurrent threads.

This was expected, but we need to annotate the race to avoid potential issues.

Following patch moves challenge_timestamp and challenge_count
to per-netns storage to provide better isolation.

Fixes: 354e4aa391ed ("tcp: RFC 5961 5.2 Blind Data Injection Attack Mitigation")
Reported-by: syzbot <syzkaller@googlegroups.com>
Signed-off-by: Eric Dumazet <edumazet@google.com>
Acked-by: Neal Cardwell <ncardwell@google.com>
Signed-off-by: Jakub Kicinski <kuba@kernel.org>
---
 net/ipv4/tcp_input.c | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

### File: `net/ipv4/tcp_input.c`

**Changed lines:**
```diff
-	if (now != challenge_timestamp) {
+	if (now != READ_ONCE(challenge_timestamp)) {
-		challenge_timestamp = now;
+		WRITE_ONCE(challenge_timestamp, now);
```
