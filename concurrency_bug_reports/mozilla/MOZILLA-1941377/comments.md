# Comments for MOZILLA-1941377

## Comment 0 by twsmith@mozilla.com
*2025-01-13T17:35:50Z*

Created attachment 9459181
tsan_log.txt

Found with m-c 20250113-000fac19cadd (--enable-thread-sanitizer --enable-fuzzing)

This was found by visiting a live website with a TSan build.

STR: 
- Launch browser and visit: http://hu.nl/

```
WARNING: ThreadSanitizer: data race (pid=158784)
  Read of size 4 at 0x725000050720 by thread T5:
    #0 DMABufSurface::GlobalRefRelease() /builds/worker/checkouts/gecko/widget/gtk/DMABufSurface.cpp:130:8 (libxul.so+0x8f65fd2) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #1 mozilla::layers::DMABUFSurfaceImage::~DMABUFSurfaceImage() /builds/worker/checkouts/gecko/gfx/layers/DMABUFSurfaceImage.cpp:49:13 (libxul.so+0x4b2a2fc) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #2 mozilla::layers::DMABUFSurfaceImage::~DMABUFSurfaceImage() /builds/worker/checkouts/gecko/gfx/layers/DMABUFSurfaceImage.cpp:45:43 (libxul.so+0x4b2a475) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #3 Release /builds/worker/workspace/obj-build/dist/include/ImageContainer.h:105:3 (libxul.so+0x7808668) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #4 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:49:40 (libxul.so+0x7808668)
    #5 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:409:36 (libxul.so+0x7808668)
    #6 ~RefPtr /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:80:7 (libxul.so+0x7808668)
    #7 ~pair /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/stl_iterator.h:1262:12 (libxul.so+0x7808668)
    #8 destroy<std::pair<const unsigned long, RefPtr<mozilla::layers::Image> > > /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/ext/new_allocator.h:140:28 (libxul.so+0x7808668)
    #9 destroy<std::pair<const unsigned long, RefPtr<mozilla::layers::Image> > > /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/alloc_traits.h:487:8 (libxul.so+0x7808668)
    #10 _M_destroy_node /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/stl_tree.h:650:2 (libxul.so+0x7808668)
    ...

  Previous write of size 4 at 0x725000050720 by thread T7 (mutexes: write M0):
    #0 DMABufSurface::GlobalRefCountDelete() /builds/worker/checkouts/gecko/widget/gtk/DMABufSurface.cpp:204:23 (libxul.so+0x8f6667a) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #1 mozilla::VideoFrameSurface<61>::~VideoFrameSurface() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoFramePool.cpp:59:13 (libxul.so+0x7a081bc) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #2 mozilla::VideoFrameSurface<61>::~VideoFrameSurface() /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoFramePool.cpp:56:52 (libxul.so+0x7a08515) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #3 Release /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoFramePool.h:64:3 (libxul.so+0x7a0894a) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #4 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:49:40 (libxul.so+0x7a0894a)
    #5 Release /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:409:36 (libxul.so+0x7a0894a)
    #6 ~RefPtr /builds/worker/workspace/obj-build/dist/include/mozilla/RefPtr.h:80:7 (libxul.so+0x7a0894a)
    #7 Destruct /builds/worker/workspace/obj-build/dist/include/nsTArray.h:641:45 (libxul.so+0x7a0894a)
    #8 DestructRange /builds/worker/workspace/obj-build/dist/include/nsTArray.h:2427:7 (libxul.so+0x7a0894a)
    #9 ClearAndRetainStorage /builds/worker/workspace/obj-build/dist/include/nsTArray.h:1479:5 (libxul.so+0x7a0894a)
    #10 Clear /builds/worker/workspace/obj-build/dist/include/nsTArray.h:1940:5 (libxul.so+0x7a0894a)
    ...

  Location is heap block of size 472 at 0x725000050600 allocated by thread T7:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xd44f0) (BuildId: 7c30c6ab6d3973e02fb6030b47192ee75dc96941)
    #1 moz_xmalloc /builds/worker/checkouts/gecko/memory/mozalloc/mozalloc.cpp:52:15 (firefox-bin+0x15b978) (BuildId: 7c30c6ab6d3973e02fb6030b47192ee75dc96941)
    #2 operator new /builds/worker/workspace/obj-build/dist/include/mozilla/cxxalloc.h:33:10 (libxul.so+0x7a002ba) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #3 mozilla::VideoFramePool<61>::GetVideoFrameSurface(_VADRMPRIMESurfaceDescriptor&, int, int, AVCodecContext*, AVFrame*, mozilla::FFmpegLibWrapper*) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoFramePool.cpp:214:15 (libxul.so+0x7a002ba)
    #4 mozilla::FFmpegVideoDecoder<46465650>::CreateImageVAAPI(long, long, long, nsTArray<RefPtr<mozilla::MediaData>>&) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:1632:35 (libxul.so+0x79fef3a) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #5 mozilla::FFmpegVideoDecoder<46465650>::DoDecode(mozilla::MediaRawData*, unsigned char*, int, bool*, nsTArray<RefPtr<mozilla::MediaData>>&) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegVideoDecoder.cpp:1204:14 (libxul.so+0x79fce48) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #6 mozilla::FFmpegDataDecoder<61>::DoDecode(mozilla::MediaRawData*, bool*, nsTArray<RefPtr<mozilla::MediaData>>&) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:216:10 (libxul.so+0x79f02a9) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #7 mozilla::FFmpegDataDecoder<46465650>::ProcessDecode(mozilla::MediaRawData*) /builds/worker/checkouts/gecko/dom/media/platforms/ffmpeg/FFmpegDataDecoder.cpp:170:20 (libxul.so+0x79efd8a) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #8 operator()<StoreRefPtrPassByPtr<mozilla::MediaRawData> &> /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1085:18 (libxul.so+0x798d592) (BuildId: 1a6b98360cbce687cf3290ebb192ed2d1d72af7a)
    #9 __invoke_impl<RefPtr<mozilla::MozPromise<nsTArray<RefPtr<mozilla::MediaData> >, mozilla::MediaResult, true> >, (lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), StoreRefPtrPassByPtr<mozilla::MediaRawData> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:60:14 (libxul.so+0x798d592)
    #10 __invoke<(lambda at /builds/worker/workspace/obj-build/dist/include/nsThreadUtils.h:1084:9), StoreRefPtrPassByPtr<mozilla::MediaRawData> &> /builds/worker/fetches/sysroot-x86_64-linux-gnu/usr/lib/gcc/x86_64-linux-gnu/8/../../../../include/c++/8/bits/invoke.h:95:14 (libxul.so+0x798d592)
    ...
```

---

## Comment 1 by continuation@gmail.com
*2025-01-13T20:09:19Z*

Looks more like media than graphics to me, but maybe I'm wrong.

---

## Comment 2 by continuation@gmail.com
*2025-01-13T20:14:01Z*

On the media supervisor thread, we're running RemoteDecoderManagerParent::RecvDeallocateSurfaceDescriptorGPUVideo, which is causing a DMABUFSurfaceImage to be destroyed, which is running DMABufSurface::GlobalRefRelease(). Meanwhile, on the media decoder thread, we're running FFmpegVideoDecoder<46465650>::ProcessShutdown(), which is causing a VideoFrameSurface to be destroyed, which makes us run DMABufSurface::GlobalRefCountDelete(). DMABufSurface is not threadsafe.

---

## Comment 3 by stransky@redhat.com
*2025-01-14T16:21:46Z*

Thanks, will look at it. It's not a security issue - the reference flag here is used for cross process indication of rendering usage of dmabuf surface. The surface itself is referenced from every process/thread by fd and if all fd are closed, the dmabuf surface is released.

If we fail to correctly process the inter-process refcount, it's possible that the surface is recycled too early so we're going to write to surface which is rendered, which leads to broken rendering but should not cause any crashes or so.

---

## Comment 4 by continuation@gmail.com
*2025-01-14T17:16:08Z*

A race is still undefined behavior so I'll mark this low.

---

## Comment 5 by stransky@redhat.com
*2025-04-01T13:32:10Z*

Created attachment 9476047
Bug 1941377 [Linux] Don't open/close DMABufSurface file descriptors for every access but keep them open r?emilio

---

## Comment 6 by stransky@redhat.com
*2025-04-01T13:32:23Z*

Created attachment 9476048
Bug 1941377 [Linux] Protect DMABufSurface ref count fd access by lock r?emilio

---

## Comment 7 by stransky@redhat.com
*2025-04-09T08:29:26Z*

Comment on attachment 9476048
Bug 1941377 [Linux] Protect DMABufSurface ref count fd access by lock r?emilio

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: not security sensitive
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which branches (beta, release, and/or ESR) are affected by this flaw, and do the release status flags reflect this affected/unaffected state correctly?**: 
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: 
* **How likely is this patch to cause regressions; how much testing does it need?**: 
* **Is the patch ready to land after security approval is given?**: Yes
* **Is Android affected?**: Yes

---

## Comment 8 by stransky@redhat.com
*2025-04-09T08:29:44Z*

Comment on attachment 9476047
Bug 1941377 [Linux] Don't open/close DMABufSurface file descriptors for every access but keep them open r?emilio

### Security Approval Request
* **How easily could an exploit be constructed based on the patch?**: not security sensitive
* **Do comments in the patch, the check-in comment, or tests included in the patch paint a bulls-eye on the security problem?**: Yes
* **Which branches (beta, release, and/or ESR) are affected by this flaw, and do the release status flags reflect this affected/unaffected state correctly?**: 
* **If not all supported branches, which bug introduced the flaw?**: None
* **Do you have backports for the affected branches?**: Yes
* **If not, how different, hard to create, and risky will they be?**: 
* **How likely is this patch to cause regressions; how much testing does it need?**: 
* **Is the patch ready to land after security approval is given?**: Yes
* **Is Android affected?**: Yes

---

## Comment 9 by stransky@redhat.com
*2025-04-09T08:30:26Z*

Although it's not security sensitive it's still marked as security so requesting approval for landing.

---

## Comment 10 by dveditz@mozilla.com
*2025-04-10T15:15:14Z*

Comment on attachment 9476047
Bug 1941377 [Linux] Don't open/close DMABufSurface file descriptors for every access but keep them open r?emilio

You don't need sec-approval to land a sec-low or sec-moderate bug (but you do if there is no rating). More details in [the policy doc](https://firefox-source-docs.mozilla.org/bug-mgmt/processes/security-approval.html#on-requesting-sec-approval) (also linked from the bugzilla banner).
a=dveditz

---

## Comment 11 by pulsebot@bmo.tld
*2025-04-30T07:55:37Z*

Pushed by stransky@redhat.com:
https://hg.mozilla.org/integration/autoland/rev/79221fc8dbb2
[Linux] Don't open/close DMABufSurface file descriptors for every access but keep them open r=emilio
https://hg.mozilla.org/integration/autoland/rev/42d47603e773
[Linux] Protect DMABufSurface ref count fd access by lock r=emilio

---

## Comment 12 by aryx.bugmail@gmx-topmail.de
*2025-04-30T21:10:21Z*

https://hg.mozilla.org/mozilla-central/rev/79221fc8dbb2
https://hg.mozilla.org/mozilla-central/rev/42d47603e773

---

## Comment 13 by release-mgmt-account-bot@mozilla.tld
*2025-05-01T12:01:31Z*

The patch landed in nightly and beta is affected.
:stransky, is this bug important enough to require an uplift?
- If yes, please nominate the patch for beta approval.
  - See https://wiki.mozilla.org/Release_Management/Requesting_an_Uplift for documentation on how to request an uplift.
- If no, please set `status-firefox139` to `wontfix`.

For more information, please visit [BugBot documentation](https://wiki.mozilla.org/BugBot#uplift_beta.py).

---
