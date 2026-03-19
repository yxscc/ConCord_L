# Comments for MOZILLA-1015409

## Comment 0 by docfaraday@gmail.com
*2014-05-23T20:47:47Z*

When we generate a local description, we fetch the current list of gathered candidates, and connect to a signal for further gathered candidates here:

http://dxr.mozilla.org/mozilla-central/source/media/webrtc/signaling/src/media/VcmSIPCCBinding.cpp#601

In the case where we are the answerer, once we set the remote offer, we remain in HAVE_REMOTE_OFFER until we set the local answer (no state change occurs when we create our answer, and attach to the trickle candidate signal). The state machine tables in sipcc discard any local trickle candidates while in this state, which means they can be lost if they are discovered between the time where the local answer is created, and when it is set:

http://dxr.mozilla.org/mozilla-central/source/media/webrtc/signaling/src/sipcc/core/gsm/fsmdef.c?from=fsmdef_ev_default&case=true#768

In the case that we are the offerer, the trickle candidate signal is not ignored, but it can cause local trickle candidates to be sent to content _before_ the local offer is even set.

---

## Comment 1 by ekr@rtfm.com
*2014-05-26T03:41:27Z*

Created attachment 8428492
Fix trickle between CreateOffer() and SetLocal()

---

## Comment 2 by ekr@rtfm.com
*2014-05-26T03:48:17Z*

Comment on attachment 8428492
Fix trickle between CreateOffer() and SetLocal()

Review of attachment 8428492:
-----------------------------------------------------------------

Byron,

Here is a WIP patch. LMK what you think?

---

## Comment 3 by docfaraday@gmail.com
*2014-05-27T17:06:22Z*

Comment on attachment 8428492
Fix trickle between CreateOffer() and SetLocal()

Review of attachment 8428492:
-----------------------------------------------------------------

r+ with nit

::: media/webrtc/signaling/src/sipcc/core/gsm/fsmdef.c
@@ +4288,5 @@
> +			       (sll_lite_node_t *)buffered_cand) != SLL_LITE_RET_SUCCESS)
> +	    return SM_RC_END;
> +
> +	/* Don't notify upward */
> +	return SM_RC_END;

My only gripe is that you've mixed tabs/spaces in this block of code.

---

## Comment 4 by ekr@rtfm.com
*2014-05-27T20:14:48Z*

Created attachment 8429503
Fix trickle between CreateOffer() and SetLocal().

---

## Comment 5 by ekr@rtfm.com
*2014-05-27T20:15:57Z*

Comment on attachment 8429503
Fix trickle between CreateOffer() and SetLocal().

Review of attachment 8429503:
-----------------------------------------------------------------

carry forward r+ from bwc

---

## Comment 6 by adam@nostrum.com
*2014-05-27T21:05:48Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/8797e572b395

---

## Comment 7 by cbook@mozilla.com
*2014-05-28T12:26:49Z*

https://hg.mozilla.org/mozilla-central/rev/8797e572b395

---

## Comment 8 by docfaraday@gmail.com
*2014-05-28T16:25:35Z*

Comment on attachment 8429503
Fix trickle between CreateOffer() and SetLocal().

[Approval Request Comment]
Bug caused by (feature/regressing bug #): 

   Bug 842549

User impact if declined: 

   Intermittent failed connectivity establishment, especially when the main thread is busy and experiencing queuing delay.

Testing completed (on m-c, etc.): 

   Hand-testing, unit-testing, and CI testing.

Risk to taking this patch (and alternatives if risky): 

   Very low.

String or IDL/UUID changes made by this patch:

   None.

---

## Comment 9 by lukasblakk+bugs@gmail.com
*2014-05-28T18:31:09Z*

Comment on attachment 8429503
Fix trickle between CreateOffer() and SetLocal().

We are too close to final 30 Beta to take this when it's not a blocker for release, approving for Aurora though so it can get the next full Beta cycle for more bake time.

---

## Comment 10 by adam@nostrum.com
*2014-05-28T19:29:34Z*

I will point out that, even with its meager size, the change in this patch is radically smaller than it appears. Most of the changes highlighted in the diff are due to a change in indent width. The only functional changes are an update to the FSM table, plus one additional clause on a conditional.

---

## Comment 11 by gal@uci.edu
*2014-05-28T19:55:54Z*

Without this fix WebRTC takes a massive regression to the point of it being unusable for 20% of calls according to reports we got from the vendor. The patch is very unlikely to break anything but WebRTC. Do we really want to break 20% of WebRTC users?

---

## Comment 12 by ekr@rtfm.com
*2014-05-28T20:01:13Z*

Just for clarity:
We are already seeing the regression in FF 29. We don't know that this fixes the issue,
but we do know that this is a defect (see the attached test case in signaling_unittest
which demonstrates the problem w/o this patch) and we have some hope that this will have
an impact on the failure rate. I agree with Andreas's assessment that this is unlikely
to have any real impact outside of WebRTC.

---

## Comment 13 by ryanvm@gmail.com
*2014-05-28T21:11:59Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/4c2feb08ebbe

---

## Comment 14 by lukasblakk+bugs@gmail.com
*2014-05-29T20:00:04Z*

Comment on attachment 8429503
Fix trickle between CreateOffer() and SetLocal().

Since it only affects WEbRTC and of course we do not want 20% of users to not be able to use this excellent technology - we'll go ahead and take this in our final beta.

---

## Comment 15 by ryanvm@gmail.com
*2014-05-29T20:04:02Z*

https://hg.mozilla.org/releases/mozilla-beta/rev/971b045d6755

---

## Comment 16 by ryanvm@gmail.com
*2014-05-29T22:19:32Z*

https://hg.mozilla.org/releases/mozilla-b2g30_v1_4/rev/971b045d6755

---
