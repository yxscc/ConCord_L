# Comments for MOZILLA-1523949

## Comment 0 by froydnj+bz@gmail.com
*2019-01-30T15:23:00Z*

Fewer uses of NSPR is more better.

---

## Comment 1 by froydnj+bz@gmail.com
*2019-01-30T15:23:17Z*

Created attachment 9040116
part 1 - make MOZ_THREAD_LOCAL name lookups work anywhere

MOZ_THREAD_LOCAL currently assumes its invocations live in the global
namespace, which may not always be true, e.g. when declaring a static
class member whose enclosing class lives in `namespace mozilla` or
similar.  We should qualify the name lookups required to always start
from the global namespace to avoid such problems.

---

## Comment 2 by froydnj+bz@gmail.com
*2019-01-30T15:23:22Z*

Created attachment 9040117
part 2 - switch BlockingResourceBase to MOZ_THREAD_LOCAL

This change results in somewhat nicer code and should be slightly more
performant.

---

## Comment 3 by ericrahm+bz@gmail.com
*2019-01-30T18:06:58Z*

Comment on attachment 9040117
part 2 - switch BlockingResourceBase to MOZ_THREAD_LOCAL

Review of attachment 9040117:
-----------------------------------------------------------------

Thanks, this is a nice cleanup!

::: xpcom/threads/BlockingResourceBase.cpp
@@ +229,5 @@
>               : 0;
>  }
>  
>  PRStatus BlockingResourceBase::InitStatics() {
> +  MOZ_RELEASE_ASSERT(sResourceAcqnChainFront.init());

Probably doesn't matter, but this code is debug only so a regular assert might be more clear.

---

## Comment 4 by froydnj+bz@gmail.com
*2019-01-30T18:41:42Z*

Created attachment 9040166
part 2 - switch BlockingResourceBase to MOZ_THREAD_LOCAL

r?emilio for the ServoBindings.toml change.

---

## Comment 5 by emilio@crisal.io
*2019-01-30T22:16:08Z*

Comment on attachment 9040166
part 2 - switch BlockingResourceBase to MOZ_THREAD_LOCAL

Review of attachment 9040166:
-----------------------------------------------------------------

::: layout/style/ServoBindings.toml
@@ +61,5 @@
>      # structs. i.e. We may use incorrect template parameters for nested structs.
>      # https://github.com/rust-lang-nursery/rust-bindgen/issues/1429
>      "mozilla::StyleTimingFunction.*",
> +    # Only used for static members, not instance members.
> +    "mozilla::ThreadLocal.*",

So from IRC discussion this doesn't work. Does adding "mozilla::detail::ThreadLocal" to https://searchfox.org/mozilla-central/source/layout/style/ServoBindings.toml#335 work?

If so feel free to land with that change with r=me

---

## Comment 6 by emilio@crisal.io
*2019-01-30T22:16:35Z*

(Otherwise please ni? me back and I'll figure out the right incantation to fix it)

---

## Comment 7 by froydnj+bz@gmail.com
*2019-01-30T22:22:32Z*

Indeed, adding it to `opaque-types` seems to work much better, thanks!

---

## Comment 8 by pulsebot@bmo.tld
*2019-01-30T22:27:08Z*

Pushed by nfroyd@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/2cac45126a13
part 1 - make MOZ_THREAD_LOCAL name lookups work anywhere; r=erahm
https://hg.mozilla.org/integration/mozilla-inbound/rev/26b31ea8aeda
part 2 - switch BlockingResourceBase to MOZ_THREAD_LOCAL; r=erahm,emilio

---

## Comment 9 by opoprus@mozilla.com
*2019-01-31T09:48:42Z*

https://hg.mozilla.org/mozilla-central/rev/2cac45126a13
https://hg.mozilla.org/mozilla-central/rev/26b31ea8aeda

---
