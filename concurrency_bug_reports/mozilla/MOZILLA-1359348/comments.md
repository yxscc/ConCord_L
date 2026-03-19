# Comments for MOZILLA-1359348

## Comment 0 by jcoppeard@mozilla.com
*2017-04-25T09:58:56Z*

At the moment data structures that hold pointers to GC things (e.g. JSCompartment) implement a trace method and a sweep method (in simple cases).  The former is used  to mark strongly held pointers, and the latter to clear weak pointers if their referents die (and also for moving GC updates).  

For tracing we have the JSTracer abstraction and there are implementations for major GC marking, minor GC tenuring and compacting GC moving.  The data structure's trace method calls TraceEdge for every edge, passing the tracer and the edge pointer.  So we have a generic TraceEdge function and the behaviour required is selected by the tracer passed in.

For sweeping, we call IsAboutToBeFinalized on every edge (except when we call EdgeNeedsSweep or JS_UpdateWeakPointerAfterGC which end up calling into that).

If you look at the definition of IsAboutToBeFinalized, if checks the zone state to decide what to do.  If we're minor collecting it can tenure, if we're compacting it can update or if we're sweeping it can sweep.  So here we select the behaviour in a different way.  Note that for minor GC and compacting GC the behaviour is the same as the tracer for those operations!

If we added a 'sweeping tracer' that nulled out edges to unmarked GC things we could replace calls IsAboutToBeFinalized with TraceEdge.  The sweep methods could be renamed traceWeak and take a tracer argument.

This would have the following advantages:
 - consistency with trace method
 - fewer concepts for callers to understand
 - fewer assumptions in the caller about what the sweep method does
 - removal of several different names for the same thing

This might have an impact on performance as adding another kind of tracer could make tracer dispatch slower.

---

## Comment 1 by sphink@gmail.com
*2017-04-25T19:49:28Z*

+1 from me. I'm tempted to suggest a different words than trace/tracer -- traverse/traverser, or visit/visitor -- since trace to me already implies things that aren't true (eg I expect it to automatically recurse into children.) But on second thought, "trace" really isn't bad, and I'd rather avoid more churn.

The dispatching perf is a potential concern, but I like the idea of unifying the concepts enough that I'd vote for going ahead and then resolving any perf problems, by eg tagging calls with a dummy parameter that says in what contexts it will be used, so that overload resolution can specialize on simpler-to-dispatch versions. Or something.

Excellent idea.

---

## Comment 2 by continuation@gmail.com
*2017-04-25T20:01:37Z*

FWIW, we already use "traverse" in the CC, so that may be confusing.

---

## Comment 3 by allstars.chh@gmail.com
*2019-04-26T12:47:51Z*

Created attachment 9060955
Bug 1359348 - wip draft

---

## Comment 4 by allstars.chh@gmail.com
*2019-05-15T09:35:39Z*

Created attachment 9065003
callers of IsAboutToBeFinalized

I've listed the callers of IsAboutToBeFinalzied.
So the plan is to get the result from CallbackTracer, see bug 1551810
Then we integrate compacting into the tracing framework, will be fixed in bug 1551813 (since for compacting there's only 1 caller so it would be much easier than sweeping)

Once compacting is done I'll prepare to deliver SweepingTracer implementations, 
and fix the sweeping-only (possibly in another bug)

Finally, I'll prepare the patches to fix the callers of IATBF that will be used by both sweeping and compacting.

About the callers of IATBF those are not in sweeping, compacting, nor tenuring, (listed in the last part in the document), would be NOT in the scope of this bug.

---

## Comment 5 by allstars.chh@gmail.com
*2019-05-15T09:46:38Z*

Created attachment 9065007
callers of IsAboutToBeFinalized

---

## Comment 6 by jcoppeard@mozilla.com
*2019-06-26T17:19:42Z*

Attempting to make the title of this bug more descriptive.

---

## Comment 7 by jcoppeard@mozilla.com
*2021-08-26T12:50:44Z*

Work on this got about half way through and then stalled.  We added traceWeak() methods to containers and TraceWeakEdge for edges.  This turned up a couple of things:

1. TraceWeakEdge is not the right API for updating weak pointers.

Often we will need to detect that something is going to be finalized and then perform some cleanup on it. If TraceWeakEdge nulls out the pointer though, we don't have it any more so we will have to resort to taking a temporary copy first.  This is pretty clunky.

2. traceWeak/TraceWeakEdge is not the right name for these operations.

IMO this is too similar to TraceEdge.  It's not obvious that this must be called in a different phase of GC (after all marking is done; you can't intermingle TraceEdge and TraceWeakEdge).  It's not obvious that it can null out the pointer (even though TraceEdge can already update it).

~~Currently I think we should revert to using the name 'sweep' for this operation.  While not perfectly aligned with general GC terminology it does convey that it will remove things and that it happens after marking.~~

There's no perfect answer here, but something based on 'trace' makes more sense than something based on 'sweep'.

---
