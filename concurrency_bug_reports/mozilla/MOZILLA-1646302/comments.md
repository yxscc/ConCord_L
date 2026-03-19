# Comments for MOZILLA-1646302

## Comment 0 by choller@mozilla.com
*2020-06-17T09:15:44Z*

The following testcase crashes on mozilla-central revision 20200617-0e023da23571 (opt build, run with --fuzzing-safe --ion-offthread-compile=off --warp):

    function foo() {
      function fnc() {}
      fnc.prototype = 3;
      new fnc;
      new new.target;
    }
    new foo();


Backtrace:

    received signal SIGSEGV, Segmentation fault.
    0x0000555555e9e3cf in js::jit::CacheIRWriter::copyStubData(unsigned char*) const ()
    #0  0x0000555555e9e3cf in js::jit::CacheIRWriter::copyStubData(unsigned char*) const ()
    #1  0x000055555624fe49 in js::jit::AttachBaselineCacheIRStub(JSContext*, js::jit::CacheIRWriter const&, js::jit::CacheKind, js::jit::BaselineCacheIRStubKind, JSScript*, js::jit::ICFallbackStub*, bool*) ()
    #2  0x0000555555db212d in js::jit::DoCallFallback(JSContext*, js::jit::BaselineFrame*, js::jit::ICCall_Fallback*, unsigned int, JS::Value*, JS::MutableHandle<JS::Value>) ()
    #3  0x0000348eb727abc8 in ?? ()
    [...]
    #12 0x0000000000000000 in ?? ()
    rax	0x6800000000000	1829587348619264
    rbx	0x7fffffffb248	140737488335432
    rcx	0x79af565122c9b000	8768321905989627904
    rdx	0x18	24
    rsi	0x7ffff60289f8	140737320749560
    rdi	0x7ffff60289e0	140737320749536
    rbp	0x7fffffffa2f0	140737488331504
    rsp	0x7fffffffa2b0	140737488331440
    r8	0x7ffff60289f8	140737320749560
    r9	0x7ffff4dfd100	140737301696768
    r10	0x1b	27
    r11	0xb2b4de7a	2998197882
    r12	0x7fffffffb288	140737488335496
    r13	0x7ffff4dfd158	140737301696856
    r14	0x555556633484	93825009923204
    r15	0x7ffff6028928	140737320749352
    rip	0x555555e9e3cf <js::jit::CacheIRWriter::copyStubData(unsigned char*) const+191>
    => 0x555555e9e3cf <_ZNK2js3jit13CacheIRWriter12copyStubDataEPh+191>:	mov    0xffff0(%rax),%r15
       0x555555e9e3d6 <_ZNK2js3jit13CacheIRWriter12copyStubDataEPh+198>:	test   %r15,%r15

---

## Comment 1 by choller@mozilla.com
*2020-06-17T09:15:46Z*

Created attachment 9157231
Testcase

---

## Comment 2 by jkratzer@mozilla.com
*2020-06-17T14:19:32Z*

Bugmon Analysis:
Verified bug as reproducible on mozilla-central 20200617093637-3155ffead6ae.
The bug appears to have been introduced in the following build range:
> Start: 73c8aa87664eb00bd8596896fe2c7c25767ceeeb (20200616121226)
> End: 89a54069f124b175a0069affaaa1f55ff83214de (20200616121333)
> Pushlog: https://hg.mozilla.org/integration/autoland/pushloghtml?fromchange=73c8aa87664eb00bd8596896fe2c7c25767ceeeb&tochange=89a54069f124b175a0069affaaa1f55ff83214de

---

## Comment 3 by jdemooij@mozilla.com
*2020-06-23T07:03:30Z*

Created attachment 9158426
Bug 1646302 - Only create a template object if prototype is an object in getTemplateObjectForScripted. r?evilpie!

---

## Comment 4 by pulsebot@bmo.tld
*2020-06-24T09:22:59Z*

Pushed by jdemooij@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/704d04e6bc76
Only create a template object if prototype is an object in getTemplateObjectForScripted. r=evilpie

---

## Comment 5 by rmaries@mozilla.com
*2020-06-24T16:27:30Z*

https://hg.mozilla.org/mozilla-central/rev/704d04e6bc76

---

## Comment 6 by jkratzer@mozilla.com
*2020-06-24T16:49:04Z*

Bugmon Analysis:
Bug appears to be fixed on mozilla-central 20200624093107-e858eb7ffeba but BugMon was unable to reproduce using mozilla-central 20200617034156-0e023da23571.

---

## Comment 7 by jkratzer@mozilla.com
*2020-06-24T16:49:56Z*

Bugmon Analysis:
Bug appears to be fixed on mozilla-central 20200624093107-e858eb7ffeba but BugMon was unable to reproduce using mozilla-central 20200617034156-0e023da23571.

---

## Comment 8 by jkratzer@mozilla.com
*2020-06-24T16:50:57Z*

Bugmon Analysis:
Bug appears to be fixed on mozilla-central 20200624093107-e858eb7ffeba but BugMon was unable to reproduce using mozilla-central 20200617034156-0e023da23571.

---

## Comment 9 by jkratzer@mozilla.com
*2020-06-24T16:51:56Z*

Bugmon Analysis:
Bug appears to be fixed on mozilla-central 20200624093107-e858eb7ffeba but BugMon was unable to reproduce using mozilla-central 20200617034156-0e023da23571.

---

## Comment 10 by jkratzer@mozilla.com
*2020-06-24T16:56:06Z*

Bugmon Analysis:
Verified bug as fixed on rev mozilla-central 20200624162433-992822684324.
Removing bugmon keyword as no further action possible.
Please review the bug and re-add the keyword for further analysis.

---
