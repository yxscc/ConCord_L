# Comments for MOZILLA-772643

## Comment 0 by khuey@kylehuey.com
*2012-07-10T21:04:17Z*

The chrome hang monitor suspends the hung thread, walks its stack, and then resumes the thread (http://mxr.mozilla.org/mozilla-central/source/xpcom/threads/HangMonitor.cpp#122).

This falls down if the suspended thread holds the allocator lock.  When the stack walker tries to malloc at http://mxr.mozilla.org/mozilla-central/source/xpcom/threads/HangMonitor.cpp#114, we deadlock.  I hit this on my local machine today.

---

## Comment 1 by vladan.bugzilla@gmail.com
*2012-07-10T22:03:09Z*

Created attachment 640811
Don't allocate memory while a thread is suspended

---

## Comment 2 by ehsan.akhgari@gmail.com
*2012-07-10T22:09:35Z*

Comment on attachment 640811
Don't allocate memory while a thread is suspended

Review of attachment 640811:
-----------------------------------------------------------------

::: xpcom/threads/HangMonitor.cpp
@@ +123,5 @@
>    MOZ_ASSERT(winMainThreadHandle);
> +
> +  // The thread we're about to suspend might have the alloc lock
> +  // so allocate ahead of time
> +  callStack.SetCapacity(400);

Nit: Please make this a static const with a sensible name and put it perhaps after line 23.

---

## Comment 3 by vladan.bugzilla@gmail.com
*2012-07-10T22:34:07Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/45c7c796fd81

---

## Comment 4 by ryanvm@gmail.com
*2012-07-11T03:30:58Z*

https://hg.mozilla.org/mozilla-central/rev/45c7c796fd81

---
