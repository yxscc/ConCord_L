# Comments for MOZILLA-1049051

## Comment 0 by ericrahm+bz@gmail.com
*2014-08-05T18:47:40Z*

DeadlockDetector is currently templatized on it's entry. I'm sure there was a reason, but it's not being used in a useful way AFAICT. There is currently only one user [1] of the DeadlockDetector and one entry type [2].

This change would gain us a few benefits:
  * Cleaner code
  * We would be able to just forward decl it in BlockingResourceBase and hide the implementation details
  * Changes to DeadlockDetector would no longer require nearly full rebuilds

[1] http://hg.mozilla.org/mozilla-central/annotate/71497ed2e0db/xpcom/glue/BlockingResourceBase.h#l60
[2] http://hg.mozilla.org/mozilla-central/annotate/71497ed2e0db/xpcom/glue/BlockingResourceBase.h#l71

---

## Comment 1 by ericrahm+bz@gmail.com
*2014-08-07T19:54:16Z*

Full detemplatization probably isn't worth the effort.

Instead just do a subset of the work:
  * Just forward declare the DeadlockDetector and move implementation details into BlockingResourceBase
  * Remove DeadlockDetectorEntry and just use BlockingResourceBase directly
  * We can also remove ResourceAcquisition and just use BlockingResourceBase

---

## Comment 2 by ericrahm+bz@gmail.com
*2014-08-07T23:11:05Z*

Created attachment 8469668
Part 1: Remove ResourceAcquisition

This removes the ResourceAcquisition type which was only wrapping a T*.

---

## Comment 3 by ericrahm+bz@gmail.com
*2014-08-07T23:19:14Z*

Created attachment 8469671
Part 2: Remove DeadlockDetectorEntry

This removes a layer of indirection that is not needed and maybe saves a bit of memory. DeadlockDetector's members are merged into BlockingResourceBase, BRB is used as the entry type in DeadlockDetector, and DeadlockDetector no longer takes ownership of the entry.

---

## Comment 4 by ericrahm+bz@gmail.com
*2014-08-07T23:20:27Z*

Created attachment 8469674
Part 3: DeadlockDetector Add/Remove can take a const param

This just clarifies that DeadlockDetector does not mess with the entry type.

---

## Comment 5 by ericrahm+bz@gmail.com
*2014-08-07T23:24:02Z*

Created attachment 8469676
Part 4: Make PrintCycle internal

PrintCycle is moved to be a file scope static. This helps in the goal of just forward declaring DeadlockDetector in the header.

---

## Comment 6 by ericrahm+bz@gmail.com
*2014-08-07T23:25:40Z*

Created attachment 8469677
Part 5: Make sDeadlockDetector access internal

All access of sDeadlockDetector is moved to the implementation file and DeadlockDetector is forward declared.

---

## Comment 7 by ericrahm+bz@gmail.com
*2014-08-08T01:57:57Z*

https://tbpl.mozilla.org/?tree=Try&rev=922888572b83

---

## Comment 8 by froydnj+bz@gmail.com
*2014-08-11T14:29:17Z*

Comment on attachment 8469668
Part 1: Remove ResourceAcquisition

Review of attachment 8469668:
-----------------------------------------------------------------

I'm going to trust that you have a plan that doesn't require re-introducing a lot of this stuff when callstack support is added back in.

---

## Comment 9 by froydnj+bz@gmail.com
*2014-08-11T14:34:47Z*

Comment on attachment 8469676
Part 4: Make PrintCycle internal

Review of attachment 8469676:
-----------------------------------------------------------------

::: xpcom/glue/BlockingResourceBase.cpp
@@ +52,5 @@
> + * contexts into strings, all info is written to stderr, but only
> + * some info is written into |aOut|
> + */
> +bool
> +PrintCycle(const BlockingResourceBase::DDT::ResourceAcquisitionArray* aCycle, nsACString& aOut)

Is this in an anonymous namespace?  If not, this function should be |static|.

You may want to typedef |BlockingResourceBase::DDT::ResourceAcquisitionArray| outside this function and use the typedef within the function; would help the function stay within the 80-char line-length limit.

---

## Comment 10 by froydnj+bz@gmail.com
*2014-08-11T14:36:42Z*

Comment on attachment 8469677
Part 5: Make sDeadlockDetector access internal

Review of attachment 8469677:
-----------------------------------------------------------------

::: xpcom/glue/BlockingResourceBase.cpp
@@ +160,5 @@
> +void
> +BlockingResourceBase::Shutdown()
> +{
> +  delete sDeadlockDetector;
> +  sDeadlockDetector = 0;

Might consider making |sDeadlockDetector| a StaticAutoPtr so we don't need the explicit |delete|.

---

## Comment 11 by ryanvm@gmail.com
*2014-08-11T19:20:25Z*

Backed out for B2G mochitest leaks. Don't forget to add the r= to these patches when they re-land too :)
https://hg.mozilla.org/integration/mozilla-inbound/rev/4d90a2cce157

https://tbpl.mozilla.org/php/getParsedLog.php?id=45684150&tree=Mozilla-Inbound

---

## Comment 12 by ryanvm@gmail.com
*2014-08-11T19:43:33Z*

In case you didn't see the comment I made in-channel, B2G mochitests aren't leak-free yet in normal runs, so this could be an instance where you introduced a small leak that pushed us over the allowable threshold. You might want to go through the list of leaked objects and see if there's anything sensible in there vs. looking at the list as a whole.

The dependencies filed against bug 1038943 may help in that effort too.

---

## Comment 13 by ericrahm+bz@gmail.com
*2014-08-12T18:26:03Z*

Created attachment 8471748
Part 6: Adjust leak threshold

---

## Comment 14 by ericrahm+bz@gmail.com
*2014-08-13T00:39:05Z*

remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/b9df58cfd576
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/3e0ac45f3e0c
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/c1c9c9e41892
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/fd1cbf66a170
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/0dcb703c7ad2
remote:   https://hg.mozilla.org/integration/mozilla-inbound/rev/ffd3e8a2cd09

---

## Comment 15 by emorley@mozilla.com
*2014-08-13T14:40:23Z*

https://hg.mozilla.org/mozilla-central/rev/b9df58cfd576
https://hg.mozilla.org/mozilla-central/rev/3e0ac45f3e0c
https://hg.mozilla.org/mozilla-central/rev/c1c9c9e41892
https://hg.mozilla.org/mozilla-central/rev/fd1cbf66a170
https://hg.mozilla.org/mozilla-central/rev/0dcb703c7ad2
https://hg.mozilla.org/mozilla-central/rev/ffd3e8a2cd09

---

## Comment 16 by gps@mozilla.com
*2014-10-28T18:46:05Z*

https://hg.mozilla.org/projects/metro/rev/c4649e6ddd22
https://hg.mozilla.org/projects/metro/rev/f4fdedef6297
https://hg.mozilla.org/projects/metro/rev/96b54c1771b6
https://hg.mozilla.org/projects/metro/rev/06dd873bb3e9
https://hg.mozilla.org/projects/metro/rev/4a283d42050c

---
