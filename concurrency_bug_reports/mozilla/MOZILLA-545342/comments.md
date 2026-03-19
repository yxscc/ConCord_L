# Comments for MOZILLA-545342

## Comment 0 by cjones.bugs@gmail.com
*2010-02-10T07:25:03Z*

And this race condition can lead to a use-after-free error if the following happens, for example

 worker                IO 
-----------           -----------
      (RPC stack.size() == 0)
 [process event]       [receive Message]
 ...                   enqueue MaybeDequeueOne()
 ...
 ...                   [connection error]
 CallFoo()
   return false
 Close()
 delete channel
 [return to event loop]

 [process MaybeDequeueOne()]
 use-after-free

I think it's possible for this to occur in existing dom/plugins code.

It's relatively easy to write a deterministic IPDL/C++ that forces this to happen.  I think the fix is to store a single CancelableTask in RPCChannel to do the MaybeDequeOne(), and cancel it like we do for the also possibly-orphaned IO-thread error task when Close() is called.

This is another regression caused by the fix for bug 538586.

---

## Comment 1 by josh@joshmatthews.net
*2010-02-11T03:31:17Z*

Created attachment 426422
Cancel dequeue task on channel error

Here's my stab at it.

---

## Comment 2 by cjones.bugs@gmail.com
*2010-02-11T18:55:14Z*

Josh, there are two main problems with this patch.  First is that because you're allocating a new OnMaybeDequeueOne() runnable with each PostTask(), but only have a single pointer to the most recent allocation, you can lose track of K-1 OnMaybeDequeueOne()s Post()d before a connection-error+Close()+delete.  All K of those need to be canceled.

The second problem isn't really the fault of this patch, it's the interface of MessageLoop::PostTask(Task* t): the MessageLoop takes ownership of |t|, so what I proposed in comment 0, creating one Task* for all PostTask(OnMaybeDequeueOne), doesn't quite work without more effort.  I think instead what we need to do is

 (1) create one "real" Task for OnMaybeDequeueOne, in the RPCChannel ctor
 (2) when PostTask()ing OnMaybeDequeueOne to the worker thread, allocate a new wrapper Task around the "real" task
 (3) when the wrapper task is run, have it just run the "real" task
 (4) override AsyncChannel::Clear(), and Cancel() the "real" task there.  Probably want to override cancel in the "real" task, and have it NULL out the channel pointer there too, for safety.

Memory management is a little tricky here.  Probably easiest to make the "real" task refcounted, and have both RPCChannel and the wrapper tasks hold strong references to it.

---

## Comment 3 by josh@joshmatthews.net
*2010-02-16T03:17:36Z*

Created attachment 427046
Cancel dequeue task on channel error

I believe this addresses all points.

---

## Comment 4 by josh@joshmatthews.net
*2010-02-16T03:58:22Z*

Comment on attachment 427046
Cancel dequeue task on channel error

Cancelling the review for now; I'm hitting some issues running locally.

---

## Comment 5 by josh@joshmatthews.net
*2010-02-16T04:47:17Z*

Created attachment 427052
Cancel dequeue task on channel error

Now with 100% fewer crashes.

---

## Comment 6 by cjones.bugs@gmail.com
*2010-02-16T17:53:19Z*

Created attachment 427146
IPDL/C++ test that forces an orphaned OnMaybeDequeueOne task

Nearly deterministic; there's a small race condition worked around with a PR_Sleep(), but the "failure" mode allows the test to spuriously succeed.  It fails locally every time.

---

## Comment 7 by cjones.bugs@gmail.com
*2010-02-16T18:11:30Z*

Comment on attachment 427052
Cancel dequeue task on channel error

Fails the attached test.  I didn't review this because of the test failure.

---

## Comment 8 by cjones.bugs@gmail.com
*2010-02-16T20:10:27Z*

Comment on attachment 427052
Cancel dequeue task on channel error

Crap, this test is now failing for an unrelated reason.  Let me fix it up and double check that it was originally failing for the "right" reason.

---

## Comment 9 by cjones.bugs@gmail.com
*2010-02-16T21:08:33Z*

Created attachment 427183
IPDL/C++ test that forces an orphaned OnMaybeDequeueOne task, v2

Un-broken on e10s latest.

Josh, unfortunately your patch has bitrotted on e10s latest, so I couldn't check if it's still failing my test.  Would you please post an updated patch?

---

## Comment 10 by josh@joshmatthews.net
*2010-02-17T04:02:08Z*

Created attachment 427267
Cancel dequeue task on channel error (v2)

Now unbitrotted and passing all tests.  Turns out that I forgot to make AsyncChannel::Clear() virtual.

---

## Comment 11 by cjones.bugs@gmail.com
*2010-02-17T17:06:24Z*

Comment on attachment 427267
Cancel dequeue task on channel error (v2)

>diff --git a/ipc/glue/RPCChannel.cpp b/ipc/glue/RPCChannel.cpp
>--- a/ipc/glue/RPCChannel.cpp
>+++ b/ipc/glue/RPCChannel.cpp
>@@ -97,24 +97,36 @@ RPCChannel::RPCChannel(RPCListener* aLis
>     mOutOfTurnReplies(),
>     mDeferred(),
>     mRemoteStackDepthGuess(0),
>     mRacePolicy(aPolicy),
>     mBlockedOnParent(false),
>     mCxxStackFrames(0)
> {
>     MOZ_COUNT_CTOR(RPCChannel);
>+
>+    mDequeueOneTask = new RefCountedTask(NewRunnableMethod(
>+                                                 this,
>+                                                 &RPCChannel::OnMaybeDequeueOne));

Nit: you're over 79 characters here.

> }
> 
> RPCChannel::~RPCChannel()
> {
>     MOZ_COUNT_DTOR(RPCChannel);
>     RPC_ASSERT(0 == mCxxStackFrames, "mismatched CxxStackFrame ctor/dtors");
> }
> 
>+void
>+RPCChannel::Clear()
>+{
>+    mDequeueOneTask->Cancel();
>+
>+    AsyncChannel::Clear();
>+}
>+
> #ifdef OS_WIN
> // static
> int RPCChannel::sInnerEventLoopDepth = 0;
> #endif
> 
> bool
> RPCChannel::EventOccurred()
> {
>@@ -318,25 +330,25 @@ RPCChannel::EnqueuePendingMessages()
>     AssertWorkerThread();
>     mMutex.AssertCurrentThreadOwns();
>     RPC_ASSERT(mDeferred.empty() || 1 == mDeferred.size(),
>                "expected mDeferred to have 0 or 1 items");
> 
>     if (!mDeferred.empty())
>         mWorkerLoop->PostTask(
>             FROM_HERE,
>-            NewRunnableMethod(this, &RPCChannel::OnMaybeDequeueOne));
>+            new DequeueTask(mDequeueOneTask));
> 
>     // XXX performance tuning knob: could process all or k pending
>     // messages here, rather than enqueuing for later processing
> 
>     for (size_t i = 0; i < mPending.size(); ++i)
>         mWorkerLoop->PostTask(
>             FROM_HERE,
>-            NewRunnableMethod(this, &RPCChannel::OnMaybeDequeueOne));
>+            new DequeueTask(mDequeueOneTask));
> }
> 
> void
> RPCChannel::OnMaybeDequeueOne()
> {
>     // XXX performance tuning knob: could process all or k pending
>     // messages here
> 
>@@ -619,21 +631,20 @@ RPCChannel::OnMessageReceived(const Mess
>         // wake up worker thread waiting at SyncChannel::Send
>         mRecvd = msg;
>         NotifyWorkerThread();
>         return;
>     }
> 
>     mPending.push(msg);
> 
>-    if (0 == StackDepth() && !mBlockedOnParent)
>+    if (0 == StackDepth() && !mBlockedOnParent) {
>         // the worker thread might be idle, make sure it wakes up
>-        mWorkerLoop->PostTask(
>-            FROM_HERE,
>-            NewRunnableMethod(this, &RPCChannel::OnMaybeDequeueOne));
>+        mWorkerLoop->PostTask(FROM_HERE, new DequeueTask(mDequeueOneTask));
>+    }
>     else if (!AwaitingSyncReply())
>         NotifyWorkerThread();

Nit: if you add braces around the |if|, you also need to add them
around the |else if|.

>diff --git a/ipc/glue/RPCChannel.h b/ipc/glue/RPCChannel.h
>--- a/ipc/glue/RPCChannel.h
>+++ b/ipc/glue/RPCChannel.h
>@@ -39,16 +39,17 @@
> #ifndef ipc_glue_RPCChannel_h
> #define ipc_glue_RPCChannel_h 1
> 
> // FIXME/cjones probably shouldn't depend on STL
> #include <queue>
> #include <stack>
> 
> #include "mozilla/ipc/SyncChannel.h"
>+#include "nsAutoPtr.h"
> 
> namespace mozilla {
> namespace ipc {
> //-----------------------------------------------------------------------------
> 
> class RPCChannel : public SyncChannel
> {
>     friend class CxxStackFrame;
>@@ -86,16 +87,19 @@ public:
>         RRPChildWins,
>         RRPParentWins
>     };
> 
>     RPCChannel(RPCListener* aListener, RacyRPCPolicy aPolicy=RRPChildWins);
> 
>     virtual ~RPCChannel();
> 
>+    NS_OVERRIDE
>+    void Clear();
>+

Nit: it's not strictly necessary, but we usually annotate overridden
virtuals with |virtual|.

>     // Make an RPC to the other side of the channel
>     bool Call(Message* msg, Message* reply);
> 
>     // RPCChannel overrides these so that the async and sync messages
>     // can be counted against mStackFrames
>     NS_OVERRIDE
>     virtual bool Send(Message* msg);
>     NS_OVERRIDE
>@@ -327,14 +331,57 @@ protected:
>     // C++ stack.  It can only be interpreted as the implication
>     //
>     //  mCxxStackDepth > 0 => RPCChannel code on C++ stack
>     //
>     // This member is only accessed on the worker thread, and so is
>     // not protected by mMutex.  It is managed exclusively by the
>     // helper |class CxxStackFrame|.
>     int mCxxStackFrames;
>+    
>+private:
>+
>+    //
>+    // All dequeuing tasks require a single point of cancellation,
>+    // which is handled via a reference-counted task.
>+    //
>+    class RefCountedTask
>+    {
>+      public:
>+        RefCountedTask(CancelableTask* aTask)
>+        : mTask(aTask)
>+        , mRefCnt(0) {}
>+        ~RefCountedTask() { delete mTask; }
>+        void Run() { mTask->Run(); }
>+        void Cancel() { mTask->Cancel(); }
>+        void AddRef() { ++mRefCnt; }
>+        void Release() {
>+            if (--mRefCnt == 0)
>+                delete this;
>+        }
>+
>+      private:
>+        CancelableTask* mTask;
>+        nsrefcnt mRefCnt;
>+    };
>+
>+    //
>+    // Wrap an existing task which can be cancelled at any time
>+    // without the wrapper's knowledge.
>+    //
>+    class DequeueTask : public Task
>+    {
>+      public:
>+        DequeueTask(RefCountedTask* aTask) : mTask(aTask) {}
>+        void Run() { mTask->Run(); }
>+        
>+      private:
>+        nsRefPtr<RefCountedTask> mTask;
>+    };
>+
>+    // A task encapsulating dequeuing one pending task
>+    nsRefPtr<RefCountedTask> mDequeueOneTask;

It'd be nice to have a comment here explaining why we go through the
trouble of refcounting this task; namely that this and its wrappers
can outlive the RPCChannel's lifetime.

Looks good!  Nice work.  r=me with nits picked.

---

## Comment 12 by cjones.bugs@gmail.com
*2010-03-11T07:37:17Z*

http://hg.mozilla.org/mozilla-central/rev/80f9f451e346
http://hg.mozilla.org/mozilla-central/rev/c84b3d7b3821

---

## Comment 13 by cjones.bugs@gmail.com
*2010-03-11T20:37:07Z*

Because of http://tinderbox.mozilla.org/showlog.cgi?log=Firefox/1268331559.1268332638.6389.gz&fulltext=1#err0 .

---

## Comment 14 by cjones.bugs@gmail.com
*2010-03-11T22:13:12Z*

So I identified one problem: we're addref'ing the dequeue task from the IO thread, but not using a thread-safe addref (my fault for missing that in review!).  That could certainly explain this crash: we can lose addrefs due to cache incoherency.

---

## Comment 15 by josh@joshmatthews.net
*2010-03-11T22:18:02Z*

Would taking the refcounting implementation from bug 551298 wholesale fix this?

---

## Comment 16 by cjones.bugs@gmail.com
*2010-03-11T22:20:19Z*

Created attachment 431975
Followup: atomically refcount the dequeue task

---

## Comment 17 by cjones.bugs@gmail.com
*2010-03-11T22:26:04Z*

Created attachment 431977
Export cset of above

---

## Comment 18 by cjones.bugs@gmail.com
*2010-03-11T22:38:54Z*

Looking over this again, we always AddRef()d the dequeue task within the channel mutex, but it was Release()d outside of the mutex.

---

## Comment 19 by cjones.bugs@gmail.com
*2010-03-11T22:44:00Z*

(In reply to comment #15)
> Would taking the refcounting implementation from bug 551298 wholesale fix this?

No, that impl isn't threadsafe either.

---

## Comment 20 by dwitte@gmail.com
*2010-03-12T06:32:50Z*

Comment on attachment 431977
Export cset of above

http://hg.mozilla.org/mozilla-central/rev/467c0623d275

---

## Comment 21 by cjones.bugs@gmail.com
*2010-03-12T06:37:02Z*

Oops, sorry --- forgot to do that.

---
