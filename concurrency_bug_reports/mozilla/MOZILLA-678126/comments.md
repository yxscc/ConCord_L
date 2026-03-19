# Comments for MOZILLA-678126

## Comment 0 by n.nethercote@gmail.com
*2011-08-11T03:45:00Z*

Created attachment 552300
patch

DMD tells me that some things under TraceMonitor are taking a reasonable amount of space.  This patch adds a "tjit-data/trace-monitor" reporter for the notable ones.

The size per compartment of this reporter is often around 170KB.  An example:

│  │  ├─────362,216 B (00.81%) -- tjit-data
│  │  │     ├──172,224 B (00.39%) -- trace-monitor
│  │  │     ├──148,000 B (00.33%) -- allocators-reserve
│  │  │     └───41,992 B (00.09%) -- allocators-main

So it's not hard for it to get above 1MB when multiple tabs are open.  That's not a huge amount, but we gotta keep chipping away at that dark matter.

---

## Comment 1 by n.nethercote@gmail.com
*2011-08-15T02:47:44Z*

http://hg.mozilla.org/integration/mozilla-inbound/rev/e366da1a4f47

---

## Comment 2 by Ms2ger@gmail.com
*2011-08-15T09:43:16Z*

http://hg.mozilla.org/mozilla-central/rev/e366da1a4f47

---
