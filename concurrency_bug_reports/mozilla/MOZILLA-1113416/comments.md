# Comments for MOZILLA-1113416

## Comment 0 by jimnchen+bmo@gmail.com
*2014-12-19T00:09:17Z*

I believe this is the real cause behind bug 1059797.

Basically when a thread hangs, the hang monitor triggers a sighandler and reads the thread's profiler pseudostack, which may contain string constants in static storage.

However, if the page containing the constant hasn't been decompressed yet, on-demand decompression will kick in to load the string constant.

If the original hang signal happened during a memory allocation, on-demand decompression will try to allocate memory again, and cause a deadlock when trying to take a lock that's already taken.

---

## Comment 1 by jimnchen+bmo@gmail.com
*2015-01-06T20:11:24Z*

Created attachment 8544767
Bug 1113416 - Don't read stack labels inside hang monitor sighandler;

When we're inside the hang monitor's signal handler, we must not read any string labels. Doing so may result in on-demand decompression kicking in on Android, which may result in a deadlock.

---

## Comment 2 by snorp@snorp.net
*2015-01-06T20:15:02Z*

Comment on attachment 8544767
Bug 1113416 - Don't read stack labels inside hang monitor sighandler;

Review of attachment 8544767:
-----------------------------------------------------------------

This is some crazy stuff.

---

## Comment 3 by mh+mozilla@glandium.org
*2015-01-06T22:19:04Z*

This makes so much more sense :)

---

## Comment 4 by mh+mozilla@glandium.org
*2015-01-06T22:20:37Z*

Comment on attachment 8544767
Bug 1113416 - Don't read stack labels inside hang monitor sighandler;

That said, this should be reviewed by a peer of the xpcom module.

---

## Comment 5 by froydnj+bz@gmail.com
*2015-01-07T12:35:11Z*

Comment on attachment 8544767
Bug 1113416 - Don't read stack labels inside hang monitor sighandler;

Review of attachment 8544767:
-----------------------------------------------------------------

I don't know what the stacks in BHM usually look like, so I'm curious about your thoughts on the comment below.

::: xpcom/threads/BackgroundHangMonitor.cpp
@@ +362,5 @@
>  
> +  // Remove unwanted "js::RunScript" frame from the stack
> +  for (const char** f = &mHangStack.back(); f >= mHangStack.begin(); f--) {
> +    if (!mHangStack.IsInBuffer(*f) && !strcmp(*f, "js::RunScript")) {
> +      mHangStack.erase(f);

My only concern is that we now have this O(N^2)-ish algorithm here.  Maybe it doesn't matter that much, as we *probably* won't have many RunScript entries and those that we do are likely to be close to the end, so the copying is minimal?

---

## Comment 6 by jimnchen+bmo@gmail.com
*2015-01-10T00:47:38Z*

(In reply to Nathan Froyd [:froydnj] [:nfroyd] from comment #5)
> Comment on attachment 8544767
> Bug 1113416 - Don't read stack labels inside hang monitor sighandler;
> 
> Review of attachment 8544767:
> -----------------------------------------------------------------
> 
> I don't know what the stacks in BHM usually look like, so I'm curious about
> your thoughts on the comment below.
> 
> ::: xpcom/threads/BackgroundHangMonitor.cpp
> @@ +362,5 @@
> >  
> > +  // Remove unwanted "js::RunScript" frame from the stack
> > +  for (const char** f = &mHangStack.back(); f >= mHangStack.begin(); f--) {
> > +    if (!mHangStack.IsInBuffer(*f) && !strcmp(*f, "js::RunScript")) {
> > +      mHangStack.erase(f);
> 
> My only concern is that we now have this O(N^2)-ish algorithm here.  Maybe
> it doesn't matter that much, as we *probably* won't have many RunScript
> entries and those that we do are likely to be close to the end, so the
> copying is minimal?

Right, stacks are usually less than 10 entries and RunScript only appears for JS entries near the end of the stack. And this block only runs infrequently because it only runs when there is a hang happening on a thread.

---

## Comment 7 by jimnchen+bmo@gmail.com
*2015-01-10T17:45:26Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/6cbf0b1ec001

---

## Comment 8 by cbook@mozilla.com
*2015-01-12T10:49:25Z*

https://hg.mozilla.org/mozilla-central/rev/6cbf0b1ec001

---
