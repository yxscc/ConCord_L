# Comments for MOZILLA-1946028

## Comment 0 by intermittent-bug-filer@mozilla.bugs
*2025-02-05T09:42:38Z*

**Filed by:** sstanca [at] mozilla.com
**Parsed log:** https://treeherder.mozilla.org/logviewer?job_id=493380313&repo=autoland
**Full log:** https://firefox-ci-tc.services.mozilla.com/api/queue/v1/task/eA0qBOMrTQ2TdetOolkUDg/runs/0/artifacts/public/logs/live_backing.log

---
```
WARNING: ThreadSanitizer: data race (pid=9923)
  Write of size 4 at 0x7f57489c17dc by thread T1521:
    #0 do_int_pro_motion_estimation /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1362:44 (libgkcodecs.so+0xa876d8)
    #1 setup_planes /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1471:7 (libgkcodecs.so+0xa876d8)
    #2 av1_choose_var_based_partitioning /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1713:5 (libgkcodecs.so+0xa876d8)
    #3 encode_nonrd_sb /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encodeframe.c:564:5 (libgkcodecs.so+0x90bd2f)
    #4 encode_sb_row /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encodeframe.c:1262:7 (libgkcodecs.so+0x90bd2f)
    #5 av1_encode_sb_row /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encodeframe.c:1451:3 (libgkcodecs.so+0x90bd2f)
[...]
  Previous write of size 4 at 0x7f57489c17dc by thread T1520 (mutexes: write M0):
    #0 do_int_pro_motion_estimation /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1362:44 (libgkcodecs.so+0xa876d8)
    #1 setup_planes /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1471:7 (libgkcodecs.so+0xa876d8)
    #2 av1_choose_var_based_partitioning /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/var_based_part.c:1713:5 (libgkcodecs.so+0xa876d8)
    #3 encode_nonrd_sb /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encodeframe.c:564:5 (libgkcodecs.so+0x90bd2f)
    #4 encode_sb_row /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encodeframe.c:1262:7 (libgkcodecs.so+0x90bd2f)
[...]
  Location is heap block of size 644855 at 0x7f5748961000 allocated by thread T1520:
    #0 malloc /builds/worker/fetches/llvm-project/compiler-rt/lib/tsan/rtl/tsan_interceptors_posix.cpp:666:5 (firefox-bin+0xc6fb0)
    #1 aom_memalign /builds/worker/checkouts/gecko/third_party/aom/aom_mem/aom_mem.c:59:22 (libgkcodecs.so+0x6fa8f2)
    #2 av1_create_compressor /builds/worker/checkouts/gecko/third_party/aom/av1/encoder/encoder.c:1353:34 (libgkcodecs.so+0x93d208)
    #3 av1_create_context_and_bufferpool /builds/worker/checkouts/gecko/third_party/aom/av1/av1_cx_iface.c:2823:7 (libgkcodecs.so+0x701971)
    #4 encoder_init /builds/worker/checkouts/gecko/third_party/aom/av1/av1_cx_iface.c:2946:13 (libgkcodecs.so+0x7021ce)
[...]
  Thread T1521 'aom enc worker' (tid=12386, running) created by thread T1520 at:
[...]
  Thread T1520 'WebrtcWorker #3' (tid=12385, running) created by thread T4 at:
[...]
[task 2025-02-05T08:55:19.782Z] 08:55:19     INFO - TEST-INFO | Main app process: exit 245
[task 2025-02-05T08:55:19.782Z] 08:55:19     INFO - Buffered messages logged at 08:55:02
[task 2025-02-05T08:55:19.784Z] 08:55:19     INFO - TEST-PASS | dom/media/webrtc/tests/mochitests/test_peerConnection_simulcastOffer_screenshare.html | A valid string reason is expected 
```

---

## Comment 1 by continuation@gmail.com
*2025-02-05T14:25:02Z*

Created attachment 9464047
full TSan log

---

## Comment 2 by continuation@gmail.com
*2025-02-05T14:33:51Z*

Both threads are [running this line](https://searchfox.org/mozilla-central/rev/e85232b4b28ecc970240d39203e417d1c320623c/third_party/aom/av1/encoder/var_based_part.c#1362) when the race occurs:
```
cpi->rc.num_col_blscroll_last_tl0++;
```

It looks like that was added as part of bug 1945604, which just landed.

---

## Comment 3 by continuation@gmail.com
*2025-02-05T14:35:19Z*

From the uses of num_col_blscroll_last_tl0 and the name of the function (do_int_pro_motion_estimation) I'm going to guess this can't cause memory safety problems so I'll mark it sec-moderate.

---

## Comment 4 by release-mgmt-account-bot@mozilla.tld
*2025-02-05T14:43:21Z*

Set release status flags based on info from the regressing bug 1945604

---

## Comment 5 by padenot@mozilla.com
*2025-02-05T16:38:19Z*

Thanks for the analysis Andrew. I've reported it upstream at https://aomedia.issues.chromium.org/issues/394563983 (as a security issue so it's probably hidden). I'll follow up to update our vendored copy when the fix lands there.

---

## Comment 6 by padenot@mozilla.com
*2025-02-07T11:37:28Z*

Thanks to our report, upstream has been able to reproduce, and has written a patch that they merged upstream, I'll manually pull the new version today in a "regular" update bug for maximal covertness.

---

## Comment 7 by padenot@mozilla.com
*2025-02-10T18:16:52Z*

Landed in https://bugzilla.mozilla.org/show_bug.cgi?id=1946711

---
