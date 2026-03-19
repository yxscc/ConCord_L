# Comments for MOZILLA-807012

## Comment 0 by cdiehl@mozilla.com
*2012-10-30T17:36:22Z*

Created attachment 676666
callstack

media/webrtc/signaling/src/callcontrol/CallControlManagerImpl.cpp:463

void CallControlManagerImpl::notifyDeviceEventObservers (ccapi_device_event_e deviceEvent, CC_DevicePtr devicePtr, CC_DeviceInfoPtr info)
{
    mozilla::MutexAutoLock lock(m_lock);
    set<CC_Observer*>::const_iterator it = ccObservers.begin();
    for ( ; it != ccObservers.end(); it++ )
    {
        (*it)->onDeviceEvent(deviceEvent, devicePtr, info);
    }
}

media/webrtc/signaling/src/peerconnection/PeerConnectionCtx.cpp:83

  mCCM->addCCObserver(this);
  mDevice = mCCM->getActiveDevice();
  NS_ENSURE_TRUE(mDevice.get(), NS_ERROR_FAILURE);
  ChangeSipccState(PeerConnectionImpl::kStarting);
  return NS_OK;



Tested with m-c changeset: 111684:e19e170d2f6d

---

## Comment 1 by rjesup@jesup.org
*2012-12-09T15:40:56Z*

Ethan - can you verify if there's a real race here?  I doubt it, but you'd be better at being sure.

---

## Comment 2 by ethanhugg@gmail.com
*2012-12-17T19:19:05Z*

Created attachment 693032
Signaling - reorder initiialization of CallControlManagerImpl

---

## Comment 3 by ethanhugg@gmail.com
*2012-12-17T19:24:52Z*

Comment on attachment 693032
Signaling - reorder initiialization of CallControlManagerImpl


I don't think this is a particularly dangerous race on initialization since things work either way, but it can be avoided by setting the device in the ctx before adding it as an observer.

---

## Comment 4 by ethanhugg@gmail.com
*2012-12-17T21:54:54Z*


https://hg.mozilla.org/integration/mozilla-inbound/rev/2ac511266b2c

---

## Comment 5 by emorley@mozilla.com
*2012-12-18T09:43:39Z*

https://hg.mozilla.org/mozilla-central/rev/2ac511266b2c

---
