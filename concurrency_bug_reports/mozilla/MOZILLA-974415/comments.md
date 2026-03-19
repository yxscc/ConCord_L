# Comments for MOZILLA-974415

## Comment 0 by choller@mozilla.com
*2014-02-19T16:02:43Z*

Created attachment 8378323
Logfile with TSan trace

The attached logfile shows a thread/data race (mozilla-central revision file/tsan-trace100.txt) detected by TSan (ThreadSanitizer).

Typically, races reported by TSan are not false positives, but it is possible that the race is benign. Even in this case though, we should try to come up with a fix unless this would cause inacceptable performance issues. Also note that seemingly benign races can possibly be harmful (also depending on the compiler and the architecture) [1].

If the bug cannot be fixed, then this bug should be used to either make a compile-time annotation for blacklisting or add an entry to the runtime blacklist.

[1] http://software.intel.com/en-us/blogs/2013/01/06/benign-data-races-what-could-possibly-go-wrong

---

## Comment 1 by mail@lukewagner.name
*2014-02-21T17:56:29Z*

I was thinking about it a bit yesterday after Terrence pointed it out.  The race is that we access the nfixed bits of Shape::slotInfo while doing Ion backed compilation, at the same time, we increment the num-linear-searches bits of Shape::slotInfo from the main thread (doing normal prop-tree lookups).

One idea would be to move the num-linear-searches bits out of the slotSpan word and into the (attrs,flags) word, but we also access attrs/flags from masm.initGCThing too.  It might be enough to just have num-linear-searches in its own byte, but:
 1. will this be sufficient to give us the guarantees we need on all archs?
 2. with shortid removed (bug 797126), I was hoping we could actually squish attrs/flags into the slotInfo uint32 (we don't really need 8 bits for each) shrinking Shape from 6 to 5 words on 32-bit, so inflating the bits for num-linear-searches from 3 to 8 would get in the way.

OTOH, it's kinda creepy that we are accessing JSObjects from background compilation.  I was reading through MacroAssembler::initGCThing and we access quite a few other fields of Shapes.  A quick audit doesn't show any problems, but this is rather scary and a future hazard.

Instead: having a real JSObject for templateObj seems unnecessary.  Can we just have an ObjectTemplate struct that stores all the relevant measurements needed for masm.initGCThing/newGCThing?  This would be initialized during MIR-building (from a template object or just by doing it directly)?

---

## Comment 2 by mail@lukewagner.name
*2014-02-21T17:57:43Z*

A related question: are there any other places where anything in CompileBackEnd() can touch objects/shapes/scripts from a worker thread?

---

## Comment 3 by bhackett1024@gmail.com
*2014-02-21T18:17:29Z*

Bug 785905 had all sorts of checks for documenting and managing thread safety for VM things accessed during both IonBuilder and other compilation stages.  That's all been ripped out now so, well, I don't know?

This race was known and documented in 785905.  It's pretty unfortunate but attributes for it read from off thread are unchanging and reads and writes of the associated 32 bit field should happen atomically.

---

## Comment 4 by mail@lukewagner.name
*2014-02-21T19:13:08Z*

Ok, yeah, I guess you're right that this race is benign (assuming atomic 32-bit reads/writes).

What about the other question (are masm.initGCThing and newGCThing the only places we access a JSObject/TypeObject/Shape/JSScript from a worker thread)?  Quick grepping in IonMacroAssembler seems to indicate so.  I see a TypeWrapper::getSingleObject, but that's only using the identity and I assume the TypeSet is Ion-local?

---

## Comment 5 by bhackett1024@gmail.com
*2014-02-21T19:37:30Z*

There are, though not many and they're scattered around.  For example, CodeGenerator::emitLambdaInit reads some stuff off a JSFunction, though that's also related to object initialization.  CodeGenerator::visitOutOfLineCallPostWriteBarrier reads an object's type->clasp (obj->is<GlobalObject>) which is another benign race.

---

## Comment 6 by choller@mozilla.com
*2014-03-04T12:49:00Z*

(In reply to Luke Wagner [:luke] from comment #4)
> Ok, yeah, I guess you're right that this race is benign (assuming atomic
> 32-bit reads/writes).

Should we use mozilla::Atomic then?

---

## Comment 7 by froydnj+bz@gmail.com
*2015-04-27T15:03:34Z*

Still seeing this, and I am unable to find any documentation of this being a known race in bug 785905.

We've fixed up other problems mentioned comment 5, is there any way this one can be fixed?  I am unwilling to believe "it's a benign race" is a reasonable justification.

---

## Comment 8 by bhackett1024@gmail.com
*2015-04-27T15:24:03Z*

Bug 785905 added a numFixedSlotsForCompilation() API that avoided this race by computing the number of fixed slots from an object's allocation kind.  That has been backed out now.  I don't think there's any reason the remaining race can't be fixed per comment 1.

---

## Comment 9 by jcoppeard@mozilla.com
*2016-09-27T10:28:32Z*

Created attachment 8795238
bug974415-numFixedSlots-race

Add NativeObject::numFixedSlotsForCompilation and use it in MacroAssembler.cpp.

---

## Comment 10 by jdemooij@mozilla.com
*2016-10-05T08:42:22Z*

Comment on attachment 8795238
bug974415-numFixedSlots-race

Review of attachment 8795238:
-----------------------------------------------------------------

Thanks for fixing this.

::: js/src/vm/NativeObject.cpp
@@ +273,5 @@
> +
> +    // The compiler does not have access to nursery things, so if this object
> +    // is in the nursery we can fall back to numFixedSlots().
> +    if (IsInsideNursery(this))
> +        return numFixedSlots();

Can we assert !IsInsideNursery? Template objects shouldn't be in the nursery.

---

## Comment 11 by pulsebot@bmo.tld
*2016-10-06T14:04:08Z*

Pushed by jcoppeard@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/4a31e900a255
Add a separate API to get the number of fixed slots in an object that can be used off-main-thread r=jandem

---

## Comment 12 by philringnalda@gmail.com
*2016-10-07T03:06:50Z*

https://hg.mozilla.org/mozilla-central/rev/4a31e900a255

---
