# Comments for MOZILLA-1835712

## Comment 0 by hikezoe.birchill@mozilla.com
*2023-05-29T21:37:26Z*

On the main-thread in TouchManager::PreHandleEvent if [the incoming touchmove event is same as the previous one](https://searchfox.org/mozilla-central/rev/0c2945ad4769e2d4428c72e6ddd78d60eb920394/layout/base/TouchManager.cpp#285-288) we do skip handling the event, which means we do skip sending the event into the content processes. So there's a scenario where preventDefaulted info in the content process is not properly used in APZ.  The scenario is; given that there's a touchmove event listener doing `preventDefault()` in a content

1) a touchmove event is delivered to the content process
2) while waiting for the response for the touchmove event, there's a new touchmove event equals to the previous one
3) `PreHandleEvent()` returns false for the new event, thus we don't send the event to the content
4) as a result of 3), InputAPZContent::sRoutedToChildProcess doesn't become true since we don't call BrowserParent::SendRealTouchEvent
5) thus we fall into this [if (mAPZC && !InputAPZContext::WasRoutedToChildProcess() && inputBlockId)](https://searchfox.org/mozilla-central/rev/0c2945ad4769e2d4428c72e6ddd78d60eb920394/widget/nsBaseWidget.cpp#1095) branch unfortunately and the info (we didn't handle the event, i.e. eIgnore) is delivered to APZ via [this ProcessTouchEvent call](https://searchfox.org/mozilla-central/rev/0c2945ad4769e2d4428c72e6ddd78d60eb920394/widget/nsBaseWidget.cpp#1121-1123)

Due to this bug the mochitest I wrote for bug 1719855 sometimes fails. And I noticed that disabling android.touch_resampling.enabled makes the test stable, I suppose touch resampling often generates 0-difference touchmove events.

I don't have any idea to solve this issue, so I am going to set android.touch_resampling.enabled=false for the mochitest in bug 1719855.

---

## Comment 1 by botond@mozilla.com
*2023-05-29T22:00:55Z*

Maybe we can set a new flag, `InputAPZContext::WasDropped()`, in this case, and add `!WasDropped()` to the condition for handling the event with the parent-process `APZEventState`?

---

## Comment 2 by hikezoe.birchill@mozilla.com
*2023-05-29T22:13:15Z*

Oh yeah, that will work. Thanks!

I was concerned that even if the event `WasDropped()` there's a case where we need to send the info to APZ if there's no waiting-response events. But the `WasDropped()` never becomes true for the first touchmove event, it shouldn't be a matter. APZ will eventually get the proper response.

---

## Comment 3 by hikezoe.birchill@mozilla.com
*2023-06-13T01:55:45Z*

Created attachment 9338769
Bug 1835712 - Add a new flag to InputAPZContext to indicate the state we didn't handle the event on the main-thread. r?botond


And use it to tell whether it's safe to inform the handled result to APZ.

---

## Comment 4 by pulsebot@bmo.tld
*2023-06-22T03:09:47Z*

Pushed by hikezoe.birchill@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/5fb45c52d01e
Add a new flag to InputAPZContext to indicate the state we didn't handle the event on the main-thread. r=botond

---

## Comment 5 by imoraru@mozilla.com
*2023-06-22T21:53:32Z*

https://hg.mozilla.org/mozilla-central/rev/5fb45c52d01e

---
