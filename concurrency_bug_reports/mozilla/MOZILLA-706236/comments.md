# Comments for MOZILLA-706236

## Comment 0 by cdiehl@mozilla.com
*2011-11-29T21:02:34Z*

Created attachment 577729
callstack

This happens usually every time when sending single RST_STREAM frames as a response back to Firefox after SYN_STREAM requests. Please look at Thread 4 in the attached callstack.

RST_FRAME: 80 02 00 03 00 00 00 08 00 00 00 00 01

I will try to attach a separate testcase as soon as I am successful in reproducing the bug outside of Peach.

Marked as a security bug because I am currently not sure in how far a deadlock condition can be exploited in a Browser environment.

---

## Comment 1 by cdiehl@mozilla.com
*2011-11-30T16:01:07Z*

Created attachment 577963
NSPR_LOG/SpdySession

---

## Comment 2 by cdiehl@mozilla.com
*2011-11-30T16:59:18Z*

Created attachment 577986
testcase

Attaching a small testcase which works for me.

The testcase requires a patched TLSLite with NPN support:
http://xophdware.com/mozilla/3rdParty/tlslite-npn.tar.gz

---

## Comment 3 by dveditz@mozilla.com
*2011-12-01T00:30:09Z*

call it [sg:dos] unless someone can think of something more clever to do with a deadlock.

---

## Comment 4 by mcmanus@ducksong.com
*2011-12-01T15:17:08Z*

(In reply to Christoph Diehl [:cdiehl] from comment #0)
> Created attachment 577729 [details]
> callstack
> 
> This happens usually every time when sending single RST_STREAM frames as a
> response back to Firefox after SYN_STREAM requests. Please look at Thread 4
> in the attached callstack.
> 
> RST_FRAME: 80 02 00 03 00 00 00 08 00 00 00 00 01
> 

just to be clear, you're testing something different than a rst_stream frame.

This is an incomplete frame. It has a length of 8 + 8 for the frame header - that's 16 and there are only 13 bytes here. It is being sent against stream 0 (which never exists) and the error code is incomplete, but it has a bit set in its MSB so it is going to be way out of range for a defined error code.

And then you're sending a close.

All of which is fair game for a fuzz test, of course, just wanted to be clear on what was being tested.

So far the test is WFM - it throws an error and life goes on without a deadlock. I'll look harder at your log to try and see what you saw, but its probably a timing issue related to a unexpected disconnect.

can you clear the security flag?

---

## Comment 5 by cdiehl@mozilla.com
*2011-12-01T15:37:04Z*

The forth byte is 03h, the spec says 03h is defined to be the type a RST_STREAM frame.
The NSPR logfile says: Control Frame Identified type 3 version 2

https://sites.google.com/a/chromium.org/dev/spdy/spdy-protocol/spdy-protocol-draft2#TOC-RST_STREAM

---

## Comment 6 by mcmanus@ducksong.com
*2011-12-01T15:49:02Z*

(In reply to Christoph Diehl [:cdiehl] from comment #5)
> The forth byte is 03h, the spec says 03h is defined to be the type a
> RST_STREAM frame.

Yes it is the right opcode. But the remainder of the frame is not valid for that opcode which is why I say this is not a valid RST_STREAM frame. the log message indicates that it is trying to parse one because the frame header (the first 8 bytes) are legit.

The length field is 8 (which it always must be for RST_STREAM, so that is correct). The interpretation of that is length + an implicit 8 for the control frame header for a total of 16. You send only 13 bytes and an EOF, so this isn't a complete frame.

Further the stream ID field is set to 0 (four bytes of 0 after the length field) - so it isn't addressing any valid stream. And the reason code field is the final 4 bytes, of which only 1 is present before the EOF. No valid reason code has a 1 in the MSB.

again, its a fuzz test so I have no problem with any of that. I'm just trying to put in the comment log for this bug that this isn't testing what happens when a during rst processing - it is testing a hangup during control frame parsing.

---

## Comment 7 by mcmanus@ducksong.com
*2011-12-01T16:16:46Z*

The log shows this:

183005184[10037b5c0]: SpdySession::LogIO 10fc64c00 stream=0 id=0x0 [Reading Control Frame]
183005184[10037b5c0]: 00000000: 00 00 00 00 01 
183005184[10037b5c0]: nsSocketInputStream::Read [this=19928990 count=3]
183005184[10037b5c0]:   calling PR_Read [count=3]
183005184[10037b5c0]:   PR_Read returned [n=-1]
183005184[10037b5c0]: ErrorAccordingToNSPR [in=-5961 out=804b0014]

804b0014 is NS_ERROR_NET_RESET.. 

it probably means your server generated a TCP RST instead of (or in addition to) the TCP FIN. It will do that if you close a socket with data unconsumed - in this case that's the request for "/" which the server never reads.

That kinda explains why this is WFM - timing associated with RST is pretty variable (if I process the close before the RST arrives, I won't see it). A tcpdump shows that the rst is generated for me but I bet I've already cleaned up everything by then.. hmm.

---

## Comment 8 by cdiehl@mozilla.com
*2011-12-01T16:32:23Z*

Thank you for the additional information!
Yes, it may work on the first request but if you repeat it a few more times Firefox crashes constantly here.

---

## Comment 9 by mcmanus@ducksong.com
*2011-12-01T17:51:14Z*

Created attachment 578291
patch 0

Christoph, I was able to sorta-reproduce by hardcoding a few things to match what you were seeing in your log.

Can you test the attached patch before I ask for a code review of it, to make sure it really addresses the issue you identified?

---

## Comment 10 by cdiehl@mozilla.com
*2011-12-01T20:17:08Z*

Looks good, doesn't crash anymore. :)

---

## Comment 11 by mcmanus@ducksong.com
*2011-12-05T15:21:39Z*

*** Bug 707668 has been marked as a duplicate of this bug. ***

---

## Comment 12 by honzab.moz@firemni.cz
*2011-12-06T11:07:01Z*

Comment on attachment 578291
patch 0

Review of attachment 578291:
-----------------------------------------------------------------

r=honzab

::: netwerk/protocol/http/SpdySession.cpp
@@ +1507,5 @@
>                                mFrameDataSize - mFrameDataRead,
>                                countWritten);
>    if (NS_FAILED(rv)) {
> +    LOG3(("SpdySession %p buffering control frame read failure %x\n",
> +          this, rv));

BTW: adding a single \n at the end of the message log has no affect.

---

## Comment 13 by mcmanus@ducksong.com
*2011-12-06T18:26:43Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/3204b70435fe

---

## Comment 14 by emorley@mozilla.com
*2011-12-07T10:48:06Z*

https://hg.mozilla.org/mozilla-central/rev/3204b70435fe

---

## Comment 15 by emorley@mozilla.com
*2011-12-10T23:34:29Z*

Backed out (along with the rest of the SPDY landing) in order to stop us hitting the MSVC virtual address limit, so we can reopen the trees (bug 709193).

Sucks, but we don't really have any other choice here :-(

https://hg.mozilla.org/integration/mozilla-inbound/rev/dc48c0992358

---

## Comment 16 by emorley@mozilla.com
*2011-12-14T19:14:31Z*

Relanded on mozilla-central :-)

https://hg.mozilla.org/mozilla-central/rev/cf0b31ff2b6d

---
