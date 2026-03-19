# Comments for MOZILLA-886791

## Comment 0 by michal.novotny@gmail.com
*2013-06-25T13:46:52Z*

nsThreadPool::Dispatch() calls nsThreadPool::PutEvent() which can create and then possibly immediately shut down a new thread. nsIThread::Shutdown() processes pending events, so deadlock can occur.

---

## Comment 1 by michal.novotny@gmail.com
*2013-06-25T13:49:27Z*

Created attachment 767174
fix

---

## Comment 2 by benjamin@smedbergs.us
*2013-06-25T14:00:55Z*

Comment on attachment 767174
fix

I feel like threadpool has other lock-ordering inconsistencies, but this will at least help short-term. I really don't think threadpool threads need to be XPCOM threads at all, but we can fix that elsewhere.

---

## Comment 3 by michal.novotny@gmail.com
*2013-06-25T23:22:32Z*

tryserver looks good - https://tbpl.mozilla.org/?tree=Try&rev=2826a180bdad

---

## Comment 4 by michal.novotny@gmail.com
*2013-06-25T23:23:09Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/4af89f71d745

---

## Comment 5 by ryanvm@gmail.com
*2013-06-26T18:40:56Z*

https://hg.mozilla.org/mozilla-central/rev/4af89f71d745

---
