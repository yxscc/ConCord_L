# Comments for MOZILLA-1278524

## Comment 0 by jseward@acm.org
*2016-06-07T12:28:18Z*

TSan reports data races on CacheEntry::{mUseDisk, mSecurityInfoLoaded, 
mPreventCallbacks} for more or less any surfing performed with a TSan-enabled
Firefox build, and certainly when loading techcrunch.com.  It is easy
to reproduce.

I assume that all 3 fields are properly synchronised from a logical point
of view.  However, because mUseDisk and the 6 "bool:1" fields that follow
it live in the same byte, and are used by different threads, the hardware
cannot update them atomically, so TSan correctly reports races on the
containing byte.

---

## Comment 1 by jseward@acm.org
*2016-06-07T12:29:33Z*

Created attachment 8760712
TSan complaints

---

## Comment 2 by jseward@acm.org
*2016-06-07T12:31:38Z*

Created attachment 8760717
Proposed fix

---

## Comment 3 by honzab.moz@firemni.cz
*2016-06-07T14:25:04Z*

This is a memory footprint sensitive class (heavily used), we should try save even bytes here.

Can we move the bool const set somewhere else?

---

## Comment 4 by n.nethercote@gmail.com
*2016-06-20T04:53:39Z*

(In reply to Honza Bambas (:mayhemer) from comment #3)
> This is a memory footprint sensitive class (heavily used), we should try
> save even bytes here.

I just tested on 64-bit Linux. This patch doesn't change the class size, which is 256 bytes, because the class's fields are not carefully packed. E.g. with the patch applied I was able to get it down to 248 by changing EState and ERegistration to uint8_t enums and Ops::mValue to uint8_t. With care some more savings could probably be found.

---

## Comment 5 by n.nethercote@gmail.com
*2016-06-20T04:54:32Z*

Comment on attachment 8760717
Proposed fix

Review of attachment 8760717:
-----------------------------------------------------------------

::: netwerk/cache2/CacheEntry.h
@@ +293,5 @@
>    nsCString mStorageID;
>  
> +  // mUseDisk and mSkipSizeCheck are plain "bool", not "bool:1", so as to
> +  // avoid bitfield races with the byte containing mSecurityInfoLoaded et al.
> +  // See bug 1278524.

It looks like mIsDoomed is a non-bitfield field for the same reason. Perhaps it should be moved up with these ones and the comments combined.

---

## Comment 6 by jseward@acm.org
*2016-06-26T11:22:12Z*

Created attachment 8765270
bug1278524-fix-CacheEntry-bitfield-races-2.cset

Revised patch, that takes into account comments in comment 4 and comment 5.
I re-verified that the new layout still only takes 256 bytes on 64-bit Linux.

---

## Comment 7 by pulsebot@bmo.tld
*2016-06-30T11:21:42Z*

Pushed by jseward@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/ff6f8a26f7b7
TSan: data races netwerk/cache2/CacheEntry.{h,cpp} on CacheEntry::{mUseDisk, mSecurityInfoLoaded, mPreventCallbacks}.  r=honzab.moz.

---

## Comment 8 by cbook@mozilla.com
*2016-07-01T09:22:29Z*

https://hg.mozilla.org/mozilla-central/rev/ff6f8a26f7b7

---
