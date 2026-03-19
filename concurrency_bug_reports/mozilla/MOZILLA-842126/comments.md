# Comments for MOZILLA-842126

## Comment 0 by cdiehl@mozilla.com
*2013-02-17T13:24:19Z*

Created attachment 714897
testcase

Load the attached testcase.

Tested with m-i changeset: 121983:ce7ef6d06439

---

## Comment 1 by cdiehl@mozilla.com
*2013-02-17T13:25:45Z*

2011824512[1037e9e80]: PeerConnectionImpl Transportflow[2] = 0
2011824512[1037e9e80]: PeerConnectionImpl Transportflow[1] = 0
2011824512[1037e9e80]: PeerConnectionImpl Transportflow[0] = 0
2011824512[1037e9e80]: PeerConnectionImpl ConnectDataConnection DataConnection already connected
2011824512[1037e9e80]: PeerConnectionImpl ConnectDataConnection DataConnection already connected
2011824512[1037e9e80]: PeerConnectionImpl ConnectDataConnection DataConnection already connected
2011824512[1037e9e80]: PeerConnectionImpl ConnectDataConnection DataConnection already connected
###!!! ERROR: Potential deadlock detected:
=== Cyclical dependency starts at
--- Mutex : netwerk::sctp::DataChannelConnection (currently acquired)
 calling context
  [stack trace unavailable]

=== Cycle completed at
--- Mutex : netwerk::sctp::DataChannelConnection (currently acquired)
 calling context
  [stack trace unavailable]

###!!! Deadlock may happen NOW!

###!!! ASSERTION: Potential deadlock detected:
Cyclical dependency starts at
Mutex : netwerk::sctp::DataChannelConnection (currently acquired)
Cycle completed at
Mutex : netwerk::sctp::DataChannelConnection (currently acquired)

###!!! Deadlock may happen NOW!

: 'Error', file /Users/cdiehl/Code/Mozilla/mc-inbound-asan/objdir/xpcom/build/BlockingResourceBase.cpp, line 128

---

## Comment 2 by rjesup@jesup.org
*2013-02-17T15:33:37Z*

The problem is caused by an open of a Channel before onConnection fires. If can't send the Open, so tries to return nullptr with a comment in the code that this is safe to do with the lock held - but the code for deleting a DataChannel changed and no longer checks for an unopened channel before grabbing the lock.

---

## Comment 3 by rjesup@jesup.org
*2013-02-17T17:32:54Z*

Created attachment 714929
Avoid deadlock if we can't send an Open message

test written, but doesn't fail when the patch isn't applied...  I can reproduce this easily running the testcase by hand.

---

## Comment 4 by rjesup@jesup.org
*2013-02-17T17:45:59Z*

Created attachment 714931
non-working crashtest - perhaps better would be an API mochitest

---

## Comment 5 by rjesup@jesup.org
*2013-02-18T03:58:16Z*

Comment on attachment 714929
Avoid deadlock if we can't send an Open message

This is just state-handling and locks and the like, no real network code here, so r? to derf

---

## Comment 6 by rjesup@jesup.org
*2013-02-18T21:33:11Z*

Comment on attachment 714929
Avoid deadlock if we can't send an Open message

Ignore this line, I forgot to remove it.

+  // re-test since it may have closed before the lock was grabbed

---

## Comment 7 by rjesup@jesup.org
*2013-02-18T21:34:24Z*

Comment on attachment 714929
Avoid deadlock if we can't send an Open message

Review of attachment 714929:
-----------------------------------------------------------------

::: netwerk/sctp/datachannel/DataChannel.cpp
@@ +2093,5 @@
>  
>    MutexAutoLock lock(mLock);
>    LOG(("Connection %p/Channel %p: Closing stream %d",
>         channel->mConnection.get(), channel.get(), channel->mStreamOut));
> +  // re-test since it may have closed before the lock was grabbed

ignore this line; cruft

---

## Comment 8 by rjesup@jesup.org
*2013-02-19T03:07:33Z*

Created attachment 715307
Avoid deadlock if we can't send an Open message

---

## Comment 9 by rjesup@jesup.org
*2013-02-21T05:48:50Z*

Created attachment 716359
Avoid deadlock if we can't send an Open message

now handles all the SendDeferredMessages cases

---

## Comment 10 by rjesup@jesup.org
*2013-02-21T16:27:01Z*

Created attachment 716575
Avoid deadlock if we can't send an Open message

---

## Comment 11 by rjesup@jesup.org
*2013-02-21T16:29:53Z*

Created attachment 716576
Avoid deadlock if we can't send an Open message

---

## Comment 12 by rjesup@jesup.org
*2013-02-21T16:32:17Z*

Comment on attachment 716576
Avoid deadlock if we can't send an Open message

A bunch of cleanup fell into this patch for the bug...
Covers more edge cases and reports channel closures for them.

The actual bug was solved by fixing OpenFinish and OpenResponseFinish and ~DataChannel(): it can't safely call Close() due to deadlock concerns.

---

## Comment 13 by mcmanus@ducksong.com
*2013-03-01T22:14:47Z*

Comment on attachment 716576
Avoid deadlock if we can't send an Open message

Review of attachment 716576:
-----------------------------------------------------------------

progress suitable to backport :)

Apologies for the review lag. I was just off vacation and my backlog was deeper than it looked.

---

## Comment 14 by hskupin@gmail.com
*2013-03-14T22:01:30Z*

Randell, I can see this a lot recently while working on the datachannel mochitests. Given that the patch has been reviewed can we get it landed in the near future or what's missing? Thanks.

---

## Comment 15 by rjesup@jesup.org
*2013-03-27T23:49:03Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/2ab3b6ef0786

---

## Comment 16 by ryanvm@gmail.com
*2013-03-28T12:39:36Z*

https://hg.mozilla.org/mozilla-central/rev/2ab3b6ef0786

---
