# Comments for MOZILLA-1403043

## Comment 0 by kinetik@flim.org
*2017-09-26T02:27:40Z*

AudioStream::DataCallback directly calls cubeb_get_backend_id.  Instead, it should query the backend during stream construction and use a local flag to apply the winmm workaround.

While this happens to work with at least some of the current backends, it's not safe to do in general and the libcubeb API is not intended to be called reentrantly from within callbacks.


It'd be even better to fix (or have fixed) the winmm backend in the first place rather than applying ad hoc workarounds like this.

---

## Comment 1 by kinetik@flim.org
*2017-09-27T01:13:33Z*

Created attachment 8912473
bug1403043.patch

---

## Comment 2 by kinetik@flim.org
*2017-09-27T01:15:13Z*

Created attachment 8912478
bug1403043.patch

---

## Comment 3 by pulsebot@bmo.tld
*2017-09-29T04:20:17Z*

Pushed by mgregan@mozilla.com:
https://hg.mozilla.org/integration/mozilla-inbound/rev/7bdc00f1e687
Avoid reentering libcubeb from data_callback.  r=jwwang

---

## Comment 4 by aryx.bugmail@gmx-topmail.de
*2017-09-29T09:49:29Z*

https://hg.mozilla.org/mozilla-central/rev/7bdc00f1e687

---
