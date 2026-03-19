# Comments for MOZILLA-1135100

## Comment 0 by jcoppeard@mozilla.com
*2015-02-20T16:37:16Z*

There are three conflicts reported by TSAN so I'm making a single bug to address the issue, which is that IsForwarded(thing) reads from a location in a cell which may be independently updated.

The read is done to check for the magic value that means the cell is relocated.

Currently the updates are always to the same value since the pointer types store in this location are to things which we don't relocate at present (if we did relocate them they would be updates from a non-magic value to another non-magic value).

---

## Comment 1 by jcoppeard@mozilla.com
*2015-02-23T10:40:35Z*

Created attachment 8567846
bug1135100-dont-update-unchanged-pointers

Part 1 - when marking an Id or Value, don't update it if the pointer hasn't changed.

---

## Comment 2 by jcoppeard@mozilla.com
*2015-02-23T10:41:55Z*

Created attachment 8567847
bug1135100-use-type-in-forwarded-check

Part 2 - use the pointer type in IsForwarded() to ignore pointers to types that we know we don't move.

---

## Comment 3 by jcoppeard@mozilla.com
*2015-02-23T10:47:44Z*

Created attachment 8567848
bug1135100-remove-untyped-apis

Part 2.5 - remove callers of IsForwarded(Cell*), fixing a bug in the cross compartment wrapper map postbarrier where we could reinterpret_cast a JSScript* to a JSObject* (my bad).

---

## Comment 4 by terrence.d.cole@gmail.com
*2015-02-23T16:46:48Z*

Comment on attachment 8567846
bug1135100-dont-update-unchanged-pointers

Review of attachment 8567846:
-----------------------------------------------------------------

::: js/src/gc/Marking.cpp
@@ -754,5 @@
>      if (v->isMarkable()) {
>          MOZ_ASSERT(v->toGCThing());
>          void *thing = v->toGCThing();
>          trc->setTracingLocation((void *)v);
> -        MarkKind(trc, &thing, v->gcKind());

\o/

---

## Comment 5 by terrence.d.cole@gmail.com
*2015-02-23T17:04:30Z*

Comment on attachment 8567847
bug1135100-use-type-in-forwarded-check

Review of attachment 8567847:
-----------------------------------------------------------------

::: js/src/jsgc.h
@@ +1201,5 @@
> +TYPE_MIGHT_BE_FORWARDED(Shape, false)
> +TYPE_MIGHT_BE_FORWARDED(BaseShape, false)
> +TYPE_MIGHT_BE_FORWARDED(jit::JitCode, false)
> +TYPE_MIGHT_BE_FORWARDED(LazyScript, false)
> +TYPE_MIGHT_BE_FORWARDED(ObjectGroup, false)

I'm currently working on a generic FOR_EACH_GC_TYPE macro/table that should simplify any defs of this form. Thus, could we make this explicitly a data definition under the assumption that it will be less ugly later? Something like MapTypeToFinalizeKind:

template <typename T> struct MightBeForwarded {};
template <> struct MightBeForwarded<JSObject>   { static const bool value = true; };
template <> struct MightBeForwarded<JSScript>   { static const bool value = false; };
template <> struct MightBeForwarded<LazyScript> { static const bool value = false; };
template <> struct MightBeForwarded<Shape>      { static const bool value = false; };
....

---

## Comment 6 by terrence.d.cole@gmail.com
*2015-02-23T17:15:13Z*

Actually, after discussing on IRC, we want to go with the dynamicish dispatch because that will take into account derivation -- which templates cannot do -- to allow us to only specify rows for the actual storage types.

---

## Comment 7 by jcoppeard@mozilla.com
*2015-02-24T09:46:05Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/24ab282d52d2
https://hg.mozilla.org/integration/mozilla-inbound/rev/2dd5b0353265
https://hg.mozilla.org/integration/mozilla-inbound/rev/8cdd8707edc6

---

## Comment 8 by kwierso@gmail.com
*2015-02-24T23:23:25Z*

https://hg.mozilla.org/mozilla-central/rev/8cdd8707edc6
https://hg.mozilla.org/mozilla-central/rev/2dd5b0353265
https://hg.mozilla.org/mozilla-central/rev/24ab282d52d2

---

## Comment 9 by jwalden@mit.edu
*2015-02-25T00:03:24Z*

(In reply to Terrence Cole [:terrence] from comment #6)
> Actually, after discussing on IRC, we want to go with the dynamicish
> dispatch because that will take into account derivation -- which templates
> cannot do -- to allow us to only specify rows for the actual storage types.

O ye of little faith.

//////////////////////////////////////////////////////////////////////
#include <stdio.h>
#include <type_traits>

template <typename T, typename U>
struct IsBaseOf
{
    static const bool value = std::is_base_of<T, U>::value;
};

struct JSObject {};
struct JSScript {};
struct LazyScript {};
struct Shape {};

struct PlainObject : JSObject {};

struct JSFunction : JSObject {};

struct NonObject {};

enum class Objectivity { NonObject, ObjectOrSubclass };

template <typename T,
          Objectivity = IsBaseOf<JSObject, T>::value
                        ? Objectivity::ObjectOrSubclass
                        : Objectivity::NonObject>
struct MightBeForwarded;

template <typename T>
struct MightBeForwarded<T, Objectivity::ObjectOrSubclass>
{
    static const int value = 1;
};

template <typename T>
struct MightBeForwarded<T, Objectivity::NonObject>
{
    static const int value = 2;
};

template <>
struct MightBeForwarded<JSScript>
{
    static const int value = 3;
};

template <>
struct MightBeForwarded<LazyScript>
{
    static const int value = 4;
};

template <>
struct MightBeForwarded<Shape>
{
    static const int value = 5;
};

int main()
{
  printf("object: %d\n", MightBeForwarded<JSObject>::value);
  printf("plain object: %d\n", MightBeForwarded<PlainObject>::value);
  printf("function: %d\n", MightBeForwarded<JSFunction>::value);
  printf("non-object: %d\n", MightBeForwarded<NonObject>::value);
  printf("script: %d\n", MightBeForwarded<JSScript>::value);
  printf("lazy script: %d\n", MightBeForwarded<LazyScript>::value);
  printf("shape: %d\n", MightBeForwarded<Shape>::value);
}
//////////////////////////////////////////////////////////////////////


[jwalden@find-waldo-now tmp]$ \
    clang++-tip -std=c++11 subclasses.cpp  -o subclasses && ./subclasses 
object: 1
plain object: 1
function: 1
non-object: 2
script: 3
lazy script: 4
shape: 5

---

## Comment 10 by jcoppeard@mozilla.com
*2015-02-25T16:57:03Z*

Ah neat, I forgot about IsBaseOf.  We don't event need a template function if we use this.  Filed bug 1136768 to tidy this up.

---

## Comment 11 by jcoppeard@mozilla.com
*2015-03-16T14:32:47Z*

Nathan, I don't know how often the TSAN tests get run, but this should have fixed the issues in bug 1131711, bug 1131714 and bug 1132170.  Can you confirm and then we'll can close those bugs?

---

## Comment 12 by froydnj+bz@gmail.com
*2015-03-16T21:38:05Z*

(In reply to Jon Coppeard (:jonco) from comment #11)
> Nathan, I don't know how often the TSAN tests get run, but this should have
> fixed the issues in bug 1131711, bug 1131714 and bug 1132170.  Can you
> confirm and then we'll can close those bugs?

I haven't seen these recently, so I think we're good to go.  I'll refile if I see problems.  Thanks!

---

## Comment 13 by jcoppeard@mozilla.com
*2015-03-17T09:45:43Z*

*** Bug 1131711 has been marked as a duplicate of this bug. ***

---

## Comment 14 by jcoppeard@mozilla.com
*2015-03-17T09:46:18Z*

*** Bug 1131714 has been marked as a duplicate of this bug. ***

---

## Comment 15 by jcoppeard@mozilla.com
*2015-03-17T09:46:38Z*

*** Bug 1132170 has been marked as a duplicate of this bug. ***

---
