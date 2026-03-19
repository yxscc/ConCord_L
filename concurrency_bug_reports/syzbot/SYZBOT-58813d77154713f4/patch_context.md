# Patch Context: SYZBOT-58813d77154713f4

## Section 1
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/commit/?id=df55531b8b0eea9d2473f5697ae4f38d0df6bec7

### Commit Message
```
[PATCH] ALSA: timer: Revert active callback sync check at close

This is essentially a revert of the commit a7588c896b05 ("ALSA: timer:
Check ack_list emptiness instead of bit flag").  The intended change
by the commit turns out to be insufficient, as snd_timer_close*()
always calls snd_timer_stop() that deletes the ack_list beforehand.

In theory, we can change the behavior of snd_timer_stop() to sync the
pending ack_list, but this will become a deadlock for the callback
like sequencer that calls again snd_timer_stop() from itself.  So,
reverting the change is a more straightforward solution.

Fixes: a7588c896b05 ("ALSA: timer: Check ack_list emptiness instead of bit flag")
Reported-by: syzbot+58813d77154713f4de15@syzkaller.appspotmail.com
Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 include/sound/timer.h |  1 +
 sound/core/timer.c    | 11 ++++++-----
 2 files changed, 7 insertions(+), 5 deletions(-)
```

### File: `include/sound/timer.h`

**Changed lines:**
```diff
+#define SNDRV_TIMER_IFLG_CALLBACK 0x00000020	/* timer callback is active */
```

### File: `sound/core/timer.c`

**Changed lines:**
```diff
-		while (!list_empty(&timeri->ack_list)) {
+		while (timeri->flags & SNDRV_TIMER_IFLG_CALLBACK) {
+		/* remove from ack_list and make empty */
+		list_del_init(&ti->ack_list);
+
-
+			ti->flags |= SNDRV_TIMER_IFLG_CALLBACK;
+			ti->flags &= ~SNDRV_TIMER_IFLG_CALLBACK;
-
-		/* remove from ack_list and make empty */
-		list_del_init(&ti->ack_list);
```

## Section 2
- **Source**: https://git.kernel.org/pub/scm/linux/kernel/git/next/linux-next.git/commit/?id=a7588c896b05444929ecb3d0115481988720abf6

### Commit Message
```
[PATCH] ALSA: timer: Check ack_list emptiness instead of bit flag

For checking the pending timer instance that is still left on the
timer object that is being closed, we set/clear a bit flag
SNDRV_TIMER_IFLG_CALLBACK around the call of callbacks.  This can be
simplified by replace with the list_empty() call for ti->ack_list.
This covers the existence more comprehensively and safely.

A gratis bonus is that we can get rid of SNDRV_TIMER_IFLG_CALLBACK bit
flag definition as well.

Signed-off-by: Takashi Iwai <tiwai@suse.de>
---
 include/sound/timer.h |  1 -
 sound/core/timer.c    | 10 ++++------
 2 files changed, 4 insertions(+), 7 deletions(-)
```

### File: `include/sound/timer.h`

**Changed lines:**
```diff
-#define SNDRV_TIMER_IFLG_CALLBACK 0x00000020	/* timer callback is active */
```

### File: `sound/core/timer.c`

**Changed lines:**
```diff
-		while (timeri->flags & SNDRV_TIMER_IFLG_CALLBACK) {
+		while (!list_empty(&timeri->ack_list)) {
-		/* remove from ack_list and make empty */
-		list_del_init(&ti->ack_list);
-
-		ti->flags |= SNDRV_TIMER_IFLG_CALLBACK;
-		ti->flags &= ~SNDRV_TIMER_IFLG_CALLBACK;
+
+		/* remove from ack_list and make empty */
+		list_del_init(&ti->ack_list);
```
