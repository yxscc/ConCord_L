# Comments for MOZILLA-806822

## Comment 0 by cdiehl@mozilla.com
*2012-10-30T13:07:17Z*

Created attachment 676564
callstack

media/webrtc/signaling/src/sipcc/cpr/linux/cpr_linux_ipc.c:505
    msgq->currentCount--;

media/webrtc/signaling/src/sipcc/cpr/linux/cpr_linux_ipc.c:729
        msgq->maxCount = msgq->currentCount;

This race was confirmed by race verifier.

Tested with m-c changeset: 111684:e19e170d2f6d

---

## Comment 1 by cdiehl@mozilla.com
*2012-11-05T22:04:45Z*

This is a definite race but I am not sure how important this one might be.

---

## Comment 2 by rjesup@jesup.org
*2012-12-09T14:36:47Z*

Created attachment 690189
avoid race condition in gathering stats

---

## Comment 3 by rjesup@jesup.org
*2012-12-09T14:38:09Z*

True race, but non-problematic - at most the stats are wrong, and we ignore the stats.

---

## Comment 4 by ethanhugg@gmail.com
*2012-12-10T04:22:02Z*

Comment on attachment 690189
avoid race condition in gathering stats

Review of attachment 690189:
-----------------------------------------------------------------

lgtm.  Even though we don't currently take advantage of these stats, I'm hesitant take them out yet.

---

## Comment 5 by rjesup@jesup.org
*2012-12-11T13:17:30Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/13da8dc7b474

---

## Comment 6 by emorley@mozilla.com
*2012-12-12T10:13:21Z*

https://hg.mozilla.org/mozilla-central/rev/13da8dc7b474

---
