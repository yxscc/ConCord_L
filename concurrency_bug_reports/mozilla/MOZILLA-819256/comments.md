# Comments for MOZILLA-819256

## Comment 0 by mh+mozilla@glandium.org
*2012-12-07T08:45:16Z*

The --disable-zone-allocator option given to jemalloc's configure since bug 804303 is actually not handled by jemalloc because http://www.canonware.com/pipermail/jemalloc-discuss/2012-November/000527.html was not landed. The reason it was not landed is because it also disables ivsalloc which is crucial to make zone_size work properly, so we also need http://www.canonware.com/pipermail/jemalloc-discuss/2012-December/000534.html.

---

## Comment 1 by mh+mozilla@glandium.org
*2012-12-07T08:48:36Z*

Created attachment 689609
Pass --enable-ivsalloc to jemalloc3 configure when building as a replace-malloc library

This is the mozilla part, I'll add the jemalloc part when it lands upstream.

---

## Comment 2 by mh+mozilla@glandium.org
*2015-08-20T06:03:54Z*

This was fixed in bug 1142412

---
