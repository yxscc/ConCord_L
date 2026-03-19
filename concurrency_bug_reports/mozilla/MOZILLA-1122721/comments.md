# Comments for MOZILLA-1122721

## Comment 0 by mstange.moz@gmail.com
*2015-01-16T20:59:17Z*

Created attachment 8550490
sample

I just got this deadlock while running Talos ts_paint with profiling locally.

Benoit knows how to fix it. (Move the call to pthread_get_stackaddr_np to before thread pausing)

---

## Comment 1 by b56girard@gmail.com
*2015-08-25T22:18:18Z*

Created attachment 8652593
MozReview Request: Bug 1122721 - Don't call pthread_get_stackaddr_np during sampling. r=mstange

Bug 1122721 - Don't call pthread_get_stackaddr_np during sampling. r=mstange

---

## Comment 2 by b56girard@gmail.com
*2015-08-25T22:19:44Z*

https://treeherder.mozilla.org/#/jobs?repo=try&revision=389af95df6c6

---

## Comment 3 by mstange.moz@gmail.com
*2015-08-26T19:47:04Z*

Comment on attachment 8652593
MozReview Request: Bug 1122721 - Don't call pthread_get_stackaddr_np during sampling. r=mstange

https://reviewboard.mozilla.org/r/17211/#review15421

Ship It!

---

## Comment 4 by b56girard@gmail.com
*2015-08-27T04:18:05Z*

url:        https://hg.mozilla.org/integration/mozilla-inbound/rev/ae162714d58ed02870abe32b606926bb349a71d0
changeset:  ae162714d58ed02870abe32b606926bb349a71d0
user:       Benoit Girard <b56girard@gmail.com>
date:       Tue Aug 25 18:03:32 2015 -0400
description:
Bug 1122721 - Don't call pthread_get_stackaddr_np during sampling. r=mstange

---

## Comment 5 by ryanvm@gmail.com
*2015-08-27T15:47:30Z*

https://hg.mozilla.org/mozilla-central/rev/ae162714d58e

---
