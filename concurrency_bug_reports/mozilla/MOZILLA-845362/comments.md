# Comments for MOZILLA-845362

## Comment 0 by cdiehl@mozilla.com
*2013-02-26T16:25:53Z*

Created attachment 718450
trace

During initial tests with ThreadSanitizer (LLVM version), we get a data race reported as described in the attached log. Trace was created on mozilla-central with changeset 122820:c233837cce08.

According to the TSan devs, most of the reported traces should be real data races, even though they can be "benign". We need to determine if the race can/should be fixed, or put on the ignore list. Even for benign races, TSan devs suggest to fix them (second priority), as they can also cause problems [1].

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by rjesup@jesup.org
*2013-03-12T18:30:02Z*

This looks like a real race, though it may not be an issue in practice (would need to understand this code better to say)

---

## Comment 2 by rjesup@jesup.org
*2013-03-15T18:29:34Z*

Note that it's a real race, but we may not be making use of this.

---

## Comment 3 by ethanhugg@gmail.com
*2013-04-02T21:12:42Z*

Created attachment 732519
Signaling - Remove max calls per line

---

## Comment 4 by ethanhugg@gmail.com
*2013-04-02T21:16:20Z*

Comment on attachment 732519
Signaling - Remove max calls per line

Review of attachment 732519:
-----------------------------------------------------------------

I recommend just removing the max-calls-per-line concept altogether.

---

## Comment 5 by adam@nostrum.com
*2013-04-08T22:01:10Z*

Comment on attachment 732519
Signaling - Remove max calls per line

Review of attachment 732519:
-----------------------------------------------------------------

Except for the format string issue I mention below, this all looks good to me.

::: media/webrtc/signaling/src/sipcc/core/common/config_api.c
@@ +301,5 @@
>          }
>          table++;
>      }
>  
> +    debugif_printf("%s %s %s %s %s %s %s %s %s %s %s %s %s %s %s %s %s\n",

I count seventeen "%s" but only sixteen parameters.

---

## Comment 6 by ethanhugg@gmail.com
*2013-04-09T00:03:54Z*


https://hg.mozilla.org/integration/mozilla-inbound/rev/ba80ed4de343

---

## Comment 7 by emorley@mozilla.com
*2013-04-09T09:27:08Z*

https://hg.mozilla.org/mozilla-central/rev/ba80ed4de343

---

## Comment 8 by rjesup@jesup.org
*2013-04-12T00:19:48Z*

Comment on attachment 732519
Signaling - Remove max calls per line

[Approval Request Comment]
Bug caused by (feature/regressing bug #): N/A

User impact if declined: TSAN bugs are inherently risky and compiler/optimizer and runtime timing dependent.  Nuclear missiles could be launched (to borrow a phrase from the "there are no such things as benign data races" article.

Testing completed (on m-c, etc.): On m-c for a while.

Risk to taking this patch (and alternatives if risky): Minimal risk; it removes a feature of the imported signaling library we weren't using and had no intention to use.


String or IDL/UUID changes made by this patch: only debug log message format strings

---

## Comment 9 by akeybl@mozilla.com
*2013-04-12T21:52:12Z*

Comment on attachment 732519
Signaling - Remove max calls per line

We won't track these unknown-criticality webrtc security issues, but will take the fixes up to Aurora.

---

## Comment 10 by rjesup@jesup.org
*2013-04-14T05:48:49Z*

https://hg.mozilla.org/releases/mozilla-aurora/rev/97a210433b0c

---
