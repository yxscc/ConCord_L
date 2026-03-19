# Comments for MOZILLA-1735972

## Comment 0 by drno@ohlmeier.org
*2021-10-15T05:55:08Z*

Created attachment 9246083
datachannel_logs.tar.gz

I'm able to reproduce content process hangs (100% CPU usage) when keeping https://test-network.callstats.io/ open for a few minutes.

Here is a Firefox profiler run for it https://share.firefox.dev/3BJLwLq

This reproduces for me on Nightly 95 and Release 93. Both running on macOS 11.6.

I was able to capture logs with DataChannel:5 for it. Unfortunately the logs get truncated. And as soon as I add 'sync' to the MOZ_LOG setting the bug no longer reproduces.

---

## Comment 1 by docfaraday@gmail.com
*2021-10-15T12:58:24Z*

So, we're deadlocking because we're going reentrant while firing a "closed" event. Looking at webrtc-pc, I actually don't see any "queue a task" step that would protect from this. We might be able to fix the deadlock fairly easily, but other reentrancy bugs may remain.

jib, is there something in the spec I missed that would protect from this if we implemented it?

---

## Comment 2 by rjesup@jesup.org
*2021-10-16T01:20:33Z*

[Tracking Requested - why for this release]:  Can cause any page using datachannels to lock up, chewing a core.

We're not deadlocked, we're i-looping with a lock held.

It's i-looping with the lock held on Socket Thread. It's a regression from bug 1556795 - a rework of the channel allocation logic. We're in a threshold event, and call SendDeferredMessages(). We have the lock. We call Channels::Get(0) (i = 0, end = 1). We don't get a channel (returns nullptr), so we call UpdateCurrentStreamIndex(), which calls Channels::GetNextChannel(), but the channel array is empty, so we return nullptr, and we return 0 and loop. So i never gets above 0, and we don't find a channel 0, so we never stop looping.

Probably it's a race condition with a close that modified the channel array.  Since end=1, GetCurrentStreamIndex() must have returned 1, and i was 1 for the first iteration.

There might still be a spec issue, but that would be a separate bug.  We do dispatch an event for the close stuff.

---

## Comment 3 by release-mgmt-account-bot@mozilla.tld
*2021-10-18T12:17:25Z*

Set release status flags based on info from the regressing bug 1556795

---

## Comment 4 by docfaraday@gmail.com
*2021-10-18T13:11:17Z*

(In reply to Randell Jesup [:jesup] (needinfo me) from comment #2)
> [Tracking Requested - why for this release]:  Can cause any page using datachannels to lock up, chewing a core.
> 
> We're not deadlocked, we're i-looping with a lock held.
> 
> It's i-looping with the lock held on Socket Thread. It's a regression from bug 1556795 - a rework of the channel allocation logic. We're in a threshold event, and call SendDeferredMessages(). We have the lock. We call Channels::Get(0) (i = 0, end = 1). We don't get a channel (returns nullptr), so we call UpdateCurrentStreamIndex(), which calls Channels::GetNextChannel(), but the channel array is empty, so we return nullptr, and we return 0 and loop. So i never gets above 0, and we don't find a channel 0, so we never stop looping.
> 
> Probably it's a race condition with a close that modified the channel array.  Since end=1, GetCurrentStreamIndex() must have returned 1, and i was 1 for the first iteration.
> 
> There might still be a spec issue, but that would be a separate bug.  We do dispatch an event for the close stuff.

Hmm, the profile did not have the socket thread, so did not see this happening. We're still going reentrant on main, which is a huge problem I think. I'll look into this.

---

## Comment 5 by rjesup@jesup.org
*2021-10-18T13:17:19Z*

Created attachment 9246425
Bug 1735972: reset current channel if that channel is closed r=bwc



Depends on D128738

---

## Comment 6 by docfaraday@gmail.com
*2021-10-18T13:36:50Z*

Oh, you were working a patch for this already.

---

## Comment 7 by jib@mozilla.com
*2021-10-18T18:11:04Z*

(In reply to Byron Campen [:bwc] from comment #1)
> So, we're deadlocking because we're going reentrant while firing a "closed" event. Looking at webrtc-pc, I actually don't see any "queue a task" step that would protect from this. ... jib, is there something in the spec I missed that would protect from this if we implemented it?

If you mean the `"close"` event, the spec [says](https://w3c.github.io/webrtc-pc/#data-transport-closed): *"the user agent MUST **queue a task** to run the following steps: ... Fire an event named `close` at channel."*.

---

## Comment 8 by pulsebot@bmo.tld
*2021-10-20T00:01:44Z*

Pushed by rjesup@wgate.com:
https://hg.mozilla.org/integration/autoland/rev/aadf149cc1c8
reset current channel if that channel is closed r=bwc

---

## Comment 9 by imoraru@mozilla.com
*2021-10-21T03:34:28Z*

https://hg.mozilla.org/mozilla-central/rev/aadf149cc1c8

---

## Comment 10 by ryanvm@gmail.com
*2021-11-10T18:01:17Z*

Is this something you wanted to nominate for ESR91 approval?

---

## Comment 11 by rjesup@jesup.org
*2021-11-18T04:26:40Z*

Comment on attachment 9246425
Bug 1735972: reset current channel if that channel is closed r=bwc

### ESR Uplift Approval Request
* **If this is not a sec:{high,crit} bug, please state case for ESR consideration**: Can cause a core to get chewed forever
* **User impact if declined**: A datachannel may lock up randomly, chewing a core, slowing down the machine and wasting battery if mobile/laptop.
* **Fix Landed on Version**: 95
* **Risk to taking this patch**: Low
* **Why is the change risky/not risky? (and alternatives if risky)**: Extremely simple patch.   Just resets the current stream value if it's been deleted
* **String or UUID changes made by this patch**: None

---

## Comment 12 by ryanvm@gmail.com
*2021-11-18T16:19:45Z*

Comment on attachment 9246425
Bug 1735972: reset current channel if that channel is closed r=bwc

Approved for 91.4esr.

---

## Comment 13 by ryanvm@gmail.com
*2021-11-18T16:27:55Z*

https://hg.mozilla.org/releases/mozilla-esr91/rev/5124138abc28

---
