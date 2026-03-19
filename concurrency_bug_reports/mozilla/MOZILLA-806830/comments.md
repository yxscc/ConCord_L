# Comments for MOZILLA-806830

## Comment 0 by cdiehl@mozilla.com
*2012-10-30T13:10:44Z*

Created attachment 676571
callstack

media/webrtc/signaling/src/sipcc/core/src-common/string_lib.c:104
if ((temp->refcount < 0xffff) && (str != empty_str)) {
        temp->refcount++;
}

media/webrtc/signaling/src/sipcc/core/src-common/string_lib.c:374
        empty_str = strlib_malloc("", LEN_UNKNOWN, __FILE__, __LINE__);
        temp = STR_TO_STRUCT(empty_str);
        temp->refcount = 0xffff;

Marked as s-s because memory functions are involved, please downgrade if necessary.

Tested with m-c changeset: 111684:e19e170d2f6d

---

## Comment 1 by rjesup@jesup.org
*2012-10-31T21:07:53Z*

This looks like it's real unless we mandate that strlib_empty() is called during init, which is probably the best way to solve it.

---

## Comment 2 by dveditz@mozilla.com
*2012-11-07T21:53:25Z*

sec-moderate on the (possibly erroneous) assumption arranging such a race reliably enough to exploit would be hard.

---

## Comment 3 by rjesup@jesup.org
*2012-11-11T06:08:22Z*

Analysis is that strlib_empty() is called in the init of the signaling GSMTask:
GSMTask()->fsm_init->fsmdef_init_dcb->strlib_empty
GSMTask is started from thread_init(), which is called from ccInit() (initializing all of SipCC)

Since this will occur before any other uses of it, the mandate I mention above is already occurring, though not on purpose.

I'll add a patch that explicitly inits it, however there's no security risk with the current code, imo.

As there's no risk, removing sec-moderate (dan, if this is wrong please let me know).

---

## Comment 4 by rjesup@jesup.org
*2012-11-11T06:12:35Z*

Created attachment 680412
Enforce initializing strlib before using

---

## Comment 5 by ethanhugg@gmail.com
*2012-11-16T18:09:24Z*

Comment on attachment 680412
Enforce initializing strlib before using

Review of attachment 680412:
-----------------------------------------------------------------

This should work.

---

## Comment 6 by rjesup@jesup.org
*2012-11-16T19:38:59Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/b123de2b4109

All as unaffected as there's no actual security risk here

---

## Comment 7 by ryanvm@gmail.com
*2012-11-17T03:06:22Z*

https://hg.mozilla.org/mozilla-central/rev/b123de2b4109

---

## Comment 8 by hskupin@gmail.com
*2012-11-21T00:06:13Z*

Christoph, have you had any testcase for it?

---

## Comment 9 by cdiehl@mozilla.com
*2012-11-21T00:41:43Z*

Nope sorry, I was using the examples of the landing page and run https://developer.mozilla.org/en-US/docs/Thread_Sanitizer

---
