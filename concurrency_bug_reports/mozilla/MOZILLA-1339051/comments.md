# Comments for MOZILLA-1339051

## Comment 0 by jseward@acm.org
*2017-02-13T13:15:14Z*

Created attachment 8836699
TSan complaint

I think this might be fallout from bug 1332466.  TSan reports 
races as shown in the attachment, when starting the browser.

---

## Comment 1 by sean.stangl@gmail.com
*2017-02-15T22:47:43Z*

Created attachment 8837815
0001-Bug-1339051-Make-VTune-JIT-integration-threadsafe.-r.patch

Ah, good catch. I should have checked: VTune internals are not threadsafe.

This patch moves the DLL/SO load to initialization time and protects the VTune internals with a Big Lock.

---

## Comment 2 by sean.stangl@gmail.com
*2017-02-15T22:58:44Z*

Created attachment 8837825
0001-Bug-1339051-Make-VTune-JIT-integration-threadsafe.-r.patch

Fixes small logic error. My VTune trial license expired and so I can't test it, but I'll get in contact with Intel to fix that.

---

## Comment 3 by hv1989@gmail.com
*2017-02-16T14:36:18Z*

Comment on attachment 8837825
0001-Bug-1339051-Make-VTune-JIT-integration-threadsafe.-r.patch

Review of attachment 8837825:
-----------------------------------------------------------------

1) Please remove all double newlines to one newline in VTuneWrapper.cpp
2) I think it would be better to wrap the Locks in VTuneWrapper.cpp in {} to make sure they are only initialized at that place. Else they can be hoisted to the top of the function IIRC.
   => as a side-note: Wouldn't it be better to create a wrapper function for iJIT_NotifyEvent that does locking and calls iJIT_NotifyEvent ??

---

## Comment 4 by pulsebot@bmo.tld
*2017-02-17T05:35:57Z*

Pushed by sstangl@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/12d7b6083d81
Make VTune JIT integration threadsafe. r=h4writer

---

## Comment 5 by cbook@mozilla.com
*2017-02-17T12:34:42Z*

https://hg.mozilla.org/mozilla-central/rev/12d7b6083d81

---
