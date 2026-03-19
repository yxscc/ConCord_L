# Comments for MOZILLA-806829

## Comment 0 by cdiehl@mozilla.com
*2012-10-30T13:10:31Z*

Created attachment 676570
callstack

media/webrtc/signaling/src/sipcc/core/ccapp/ccapi_snapshot.c:329
    if ((g_deviceInfo.name) && (strlen(g_deviceInfo.name) > 0)) {
        strlib_free(g_deviceInfo.name);
    }

media/webrtc/signaling/src/sipcc/core/src-common/string_lib.c:68
    sstrncpy(temp->data, str, length + 1);
    temp->data[length] = '\0';

    return STRUCT_TO_STR(temp);

Marked as s-s because memory functions are involved, please downgrade if necessary.

Tested with m-c changeset: 111684:e19e170d2f6d

---

## Comment 1 by dveditz@mozilla.com
*2012-11-09T06:25:36Z*

Does this stack make any sense? Why is webrtc signalling code (pretty standalone, imported from external right?) accessing memory allocated as part of a nsTArray deep inside a nsFrame? For that matter why does nsPresArena::State::Free call nsTArray::AppendElement?

---

## Comment 2 by cdiehl@mozilla.com
*2012-11-09T06:31:38Z*

In retrospect this is very likely a false positive since there are also no locks involved and the run mode was pure-happens-before.

---

## Comment 3 by dbolter@mozilla.com
*2012-11-21T18:47:01Z*

Christophe want to open this bug up?

---

## Comment 4 by cdiehl@mozilla.com
*2012-11-21T19:38:03Z*

Yes, we can do that.

---

## Comment 5 by rjesup@jesup.org
*2012-12-07T12:07:36Z*

Seems very unlikely to be real

---

## Comment 6 by ethanhugg@gmail.com
*2012-12-14T21:43:43Z*

Created attachment 692446
Signaling - remove g_deviceInfo.name

---

## Comment 7 by ethanhugg@gmail.com
*2012-12-14T21:49:38Z*

Comment on attachment 692446
Signaling - remove g_deviceInfo.name


I had a suspicion that g_deviceInfo.name was never set, so in order to prove it I made a patch that removes it all together.  We could either push this patch to simplify the code, or use it as proof that this race won't happen since it's never set.

---

## Comment 8 by rjesup@jesup.org
*2012-12-18T03:09:29Z*

Comment on attachment 692446
Signaling - remove g_deviceInfo.name

Review of attachment 692446:
-----------------------------------------------------------------

::: media/webrtc/signaling/src/sipcc/core/ccapp/ccapi_device_info.c
@@ +30,5 @@
>   * gets the device name
>   * @returns - a pointer to the device name
>   */
>  cc_string_t CCAPI_DeviceInfo_getDeviceName (cc_deviceinfo_ref_t handle)
>  {

At least debug here since we're not giving it a real devicename

---

## Comment 9 by ethanhugg@gmail.com
*2012-12-18T20:02:54Z*


https://hg.mozilla.org/integration/mozilla-inbound/rev/ce156ff6dfde

---

## Comment 10 by ryanvm@gmail.com
*2012-12-19T00:38:03Z*

https://hg.mozilla.org/mozilla-central/rev/ce156ff6dfde

---
