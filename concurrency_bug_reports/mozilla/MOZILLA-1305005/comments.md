# Comments for MOZILLA-1305005

## Comment 0 by jseward@acm.org
*2016-09-23T10:13:50Z*

This is a new race that has appeared within the past two weeks,
and is now the most frequently TSan-reported JS related race
when running m-c.

TypeSet::TypeString(TypeSet::Type type) uses a global variable |which|
to cycle through a 4-entry buffer |bufs[4][40]|, selecting one of the
four entries for use for that call.  Unfortunately TypeSet::TypeString
is called from multiple threads, so TSan reports a race on |which|.

Even if we made |which| be atomic, there would still be a race on
|bufs[.]|.  Imagine 5 threads calling this function simultaneously.
Two of them are going to wind up with the same |which| value and so
they will have a write-write race on |bufs[which][.]|.

What purpose does this circular buffer mechanism serve?  At least
from a quick scan of the rest of TypeInference.cpp, the strings returned
by this function are handed on immediately to various kinds of logging
or printing functions.  I didn't check uses outside TypeInference.cpp, though.

---

## Comment 1 by jseward@acm.org
*2016-09-23T10:21:21Z*

Created attachment 8794134
TSan complaint

---

## Comment 2 by jseward@acm.org
*2016-09-23T10:42:21Z*

Created attachment 8794143
TSan complaints for the w-w race on |bufs[which][.]|

TSan also detects the write-write race on |bufs[which][.]|.

---

## Comment 3 by nfitzgerald@mozilla.com
*2016-09-26T16:55:58Z*

sfink, you touched this stuff on September 13th (the most recent blame on the function :P), do you have any idea what's up with this?

---

## Comment 4 by sphink@gmail.com
*2017-10-02T21:18:42Z*

(In reply to Nick Fitzgerald [:fitzgen] [⏰PST; UTC-8] from comment #3)
> sfink, you touched this stuff on September 13th (the most recent blame on
> the function :P), do you have any idea what's up with this?

Ugh, this looks to be some kind of cheap hack to avoid heap-allocation for a temporary string, where a couple of strings' lifespans overlap. It looks like I moved the code in bug 1301764, but it dates back to bug 637674. It appears to intended to be DEBUG-only, though it is now enabled unconditionally now. Ah, it's used for InferSpew.

These should probably be fixed to pass in stack-allocated buffers or something.

---

## Comment 5 by sphink@gmail.com
*2017-10-02T21:21:18Z*

Oh, I see. Most of the time, these stringifying functions can get away with simply returning a const char* to a string literal. So the API is kind of built around that, and properly handling buffers is a little clunky for a debugging feature.

---

## Comment 6 by sphink@gmail.com
*2017-10-02T21:34:35Z*

Ugh. And when taking a quick stab at it, I'm nervous about passing through stack allocated buffers everywhere, because it would bloat up the frame size of several hot type inference functions, and for all I know that might be a big deal.

---

## Comment 7 by sphink@gmail.com
*2017-10-02T22:15:04Z*

Created attachment 8914528
Remove race on TypeString() char buffers

This is the mindless, mechanical way of fixing it. But as I mentioned, it bloats up a bunch of stack frames, I'm ambivalent as to whether it's a good idea to land this and see whether it regresses anything. It would be better to do something fancy with returning a UniqueChars or something and discarding it at the right time, but I didn't want to take the time right now to design that out.

---

## Comment 8 by jcoppeard@mozilla.com
*2017-10-03T09:55:55Z*

Comment on attachment 8914528
Remove race on TypeString() char buffers

Review of attachment 8914528:
-----------------------------------------------------------------

::: js/src/vm/TypeInference.cpp
@@ -131,5 @@
>          return NonObjectTypeString(type);
>  
> -    static char bufs[4][40];
> -    static unsigned which = 0;
> -    which = (which + 1) & 3;

Wow, that's pretty bad!  I sure hope this doesn't get used more than four times in single expression.

I don't really like having to allocate stack buffers in advance though.

How about allocating and returning a UniqueChars from these?  As I understand it, the rules around temporary objects mean that the returned temporary will live long enough (until the end of the complete expression containing it) so you won't have to do anything fancy.  You may need to call .get() to get the char pointer out.

---

## Comment 9 by sphink@gmail.com
*2017-10-03T19:29:07Z*

Aw man, I was being lazy. That is indeed what I was considering doing, but was scared off from figuring out the rules around temporary objects. But ok:

"All temporary objects are destroyed as the last step in evaluating the full-expression that (lexically) contains the point where they were created, and if multiple temporary objects were created, they are destroyed in the order opposite to the order of creation. This is true even if that evaluation ends in throwing an exception."

That sounds fine, then. And way cleaner and simpler than the stupid char buf[100]'s that I scattered everywhere.

---

## Comment 10 by sphink@gmail.com
*2017-10-03T19:31:28Z*

It's a little ugly, because it creates a bunch of heap churn -- most things are returning a static constant string, but UniqueChars doesn't have a non-owning variant, so I guess I'll have to strdup them.

---

## Comment 11 by sphink@gmail.com
*2017-10-04T19:07:14Z*

Created attachment 8915252
Remove race on TypeString() char buffers

The get() is unfortunate, but I guess it's fine.

---

## Comment 12 by jcoppeard@mozilla.com
*2017-10-05T09:56:47Z*

Comment on attachment 8915252
Remove race on TypeString() char buffers

Review of attachment 8915252:
-----------------------------------------------------------------

Great, thanks for making the updates.

---

## Comment 13 by pulsebot@bmo.tld
*2017-10-10T04:54:02Z*

Pushed by sfink@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/3d4353f7c8b7
Remove race on TypeString() char buffers, r=jonco

---

## Comment 14 by philringnalda@gmail.com
*2017-10-10T05:36:09Z*

Backed out in https://hg.mozilla.org/integration/mozilla-inbound/rev/2ffd7a34aa10 for https://treeherder.mozilla.org/logviewer.html#?job_id=135865769&repo=mozilla-inbound

---

## Comment 15 by pulsebot@bmo.tld
*2017-10-13T16:16:54Z*

Pushed by sfink@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/1470a3142fad
Remove race on TypeString() char buffers, r=jonco

---

## Comment 16 by aryx.bugmail@gmx-topmail.de
*2017-10-13T22:00:10Z*

https://hg.mozilla.org/mozilla-central/rev/1470a3142fad

---
