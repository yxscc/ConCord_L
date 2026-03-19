# Comments for MOZILLA-792001

## Comment 0 by jdemooij@mozilla.com
*2012-09-18T11:47:01Z*

Created attachment 662125
Patch

visitFromCharCode stores the char in a static variable and passes its address to a stub. This assumes that JIT code won't run concurrently, but this is false with web workers etc. The patch just passes the code to a stub.

---

## Comment 1 by nicolas.b.pierron@mozilla.com
*2012-09-18T13:39:41Z*

Comment on attachment 662125
Patch

Review of attachment 662125:
-----------------------------------------------------------------

Good catch.

---

## Comment 2 by evilpies@gmail.com
*2012-09-18T14:15:07Z*

Comment on attachment 662125
Patch

Review of attachment 662125:
-----------------------------------------------------------------

::: js/src/ion/VMFunctions.cpp
@@ +334,5 @@
> +{
> +    code = uint16_t(code);
> +
> +    if (StaticStrings::hasUnit(code))
> +        return cx->runtime->staticStrings.getUnit(code);

This seems kind of useless considering the inline path in JIT code.

---

## Comment 3 by jdemooij@mozilla.com
*2012-09-18T14:23:55Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/5a347c0388fd

(In reply to Tom Schuster [:evilpie] from comment #2)
> 
> This seems kind of useless considering the inline path in JIT code.

True, I added it in case we later decide to call the stub in other cases or from somewhere else (and the stub is a slow path anyway so it shouldn't matter for performance).

---

## Comment 4 by nicolas.b.pierron@mozilla.com
*2012-09-18T14:28:18Z*

(In reply to Tom Schuster [:evilpie] from comment #2)
> Comment on attachment 662125
> Patch
> 
> Review of attachment 662125:
> -----------------------------------------------------------------
> 
> ::: js/src/ion/VMFunctions.cpp
> @@ +334,5 @@
> > +{
> > +    code = uint16_t(code);
> > +
> > +    if (StaticStrings::hasUnit(code))
> > +        return cx->runtime->staticStrings.getUnit(code);
> 
> This seems kind of useless considering the inline path in JIT code.

I agree, but the function name suppose that it handle all cases, so to avoid disturbing people using it later it's best to keep it like that.  And hasUnit is just a simple branch which is not a perf issue compared to the cost of the out-of-line VM call.

---

## Comment 5 by jdemooij@mozilla.com
*2012-09-18T15:14:18Z*

I just realized that hasUnit/getUnit take a jschar, so a follow-up patch to pass jschar to them:

https://hg.mozilla.org/integration/mozilla-inbound/rev/a8c051013c48

---

## Comment 6 by cutchy11+bugzilla@gmail.com
*2012-09-19T14:58:15Z*

https://hg.mozilla.org/mozilla-central/rev/5a347c0388fd
https://hg.mozilla.org/mozilla-central/rev/a8c051013c48

---
