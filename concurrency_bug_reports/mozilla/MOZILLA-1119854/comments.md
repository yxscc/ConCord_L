# Comments for MOZILLA-1119854

## Comment 0 by bas@basschouten.com
*2015-01-09T17:38:23Z*

It would be nice to make 100% sure we're never deadlocking people on the D3D11 sync texture amongst our users. We can do this by setting a sufficiently long timeout and crashing when it expires.

---

## Comment 1 by bas@basschouten.com
*2015-01-09T17:39:08Z*

Created attachment 8546728
bug1119854

---

## Comment 2 by bas@basschouten.com
*2015-01-09T17:39:42Z*

Comment on attachment 8546728
bug1119854

Review of attachment 8546728:
-----------------------------------------------------------------

::: gfx/layers/d3d11/TextureD3D11.cpp
@@ +785,5 @@
>  
>    if (mD3D11SyncedTextures.size()) {
>      RefPtr<IDXGIKeyedMutex> mutex;
>      hr = mD3D11Texture->QueryInterface((IDXGIKeyedMutex**)byRef(mutex));
> +    mutex->AcquireSync(0, 10000);

I fixed this...

---

## Comment 3 by jmuizelaar@mozilla.com
*2015-01-09T18:08:40Z*

Comment on attachment 8546728
bug1119854

Review of attachment 8546728:
-----------------------------------------------------------------

There's another AcquireSync in SharedSurfaceANGLE

---

## Comment 4 by cpeterson@mozilla.com
*2015-01-10T04:50:37Z*

Bas: did you forget to change this AcquireSync(0, INFINITE) to AcquireSync(0, 10000) in the SharedSurfaceANGLE.cpp patch you landed?

https://hg.mozilla.org/integration/mozilla-inbound/diff/18bc11b32f6f/gfx/gl/SharedSurfaceANGLE.cpp#l1.15

---

## Comment 5 by bas@basschouten.com
*2015-01-10T18:41:35Z*

(In reply to Chris Peterson [:cpeterson] from comment #4)
> Bas: did you forget to change this AcquireSync(0, INFINITE) to
> AcquireSync(0, 10000) in the SharedSurfaceANGLE.cpp patch you landed?
> 
> https://hg.mozilla.org/integration/mozilla-inbound/diff/18bc11b32f6f/gfx/gl/
> SharedSurfaceANGLE.cpp#l1.15

You're right, thank you.

---

## Comment 6 by cbook@mozilla.com
*2015-01-12T10:49:17Z*

https://hg.mozilla.org/mozilla-central/rev/18bc11b32f6f
https://hg.mozilla.org/mozilla-central/rev/ee29d84c968a

---
