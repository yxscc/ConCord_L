# Comments for MOZILLA-780761

## Comment 0 by emorley@mozilla.com
*2012-08-06T23:01:18Z*

Rev4 MacOSX Lion 10.7 mozilla-inbound opt test mochitests-2/5 on 2012-08-06 10:01:34 PDT for push 633d8533e7cf

slave: talos-r4-lion-055

https://tbpl.mozilla.org/php/getParsedLog.php?id=14161964&tree=Mozilla-Inbound

{
1138 INFO TEST-START | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html
creating 1!
[TabChild] SHOW (w,h)= (0, 0)
loading http://mochi.test:8888/tests/dom/browser-element/mochitest/file_browserElement_OpenNamed.html, 1
creating 1!
1139 INFO TEST-PASS | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | Should get just one popup. - false should equal false
[TabChild] SHOW (w,h)= (0, 0)
1140 INFO TEST-PASS | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | Got openwindow event before showmodalprompt event.
1141 INFO TEST-PASS | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | undefined - success: loaded should equal success: loaded
1142 ERROR TEST-UNEXPECTED-FAIL | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | an unexpected uncaught JS exception reported through window.onerror - NS_ERROR_NOT_INITIALIZED: Component returned failure code: 0xc1f30001 (NS_ERROR_NOT_INITIALIZED) [nsIChromeFrameMessageManager.sendAsyncMessage] at resource:///components/BrowserElementParent.js:250
loading http://mochi.test:8888/tests/dom/browser-element/mochitest/file_browserElement_OpenNamed.html?test2, 1
1143 INFO TEST-END | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | finished in 98ms
}

---

## Comment 1 by tbplbot@gmail.com
*2012-08-07T14:38:30Z*

edmorley
https://tbpl.mozilla.org/php/getParsedLog.php?id=14189594&tree=Firefox
Rev3 Fedora 12 mozilla-central pgo test mochitests-2/5 on 2012-08-07 07:10:09
slave: talos-r3-fed-037

1139 ERROR TEST-UNEXPECTED-FAIL | /tests/dom/browser-element/mochitest/test_browserElement_oop_OpenNamed.html | an unexpected uncaught JS exception reported through window.onerror - NS_ERROR_NOT_INITIALIZED: Component returned failure code: 0xc1f30001 (NS_ERROR_NOT_INITIALIZED) [nsIChromeFrameMessageManager.sendAsyncMessage] at resource:///components/BrowserElementParent.js:250

---

## Comment 2 by justin.lebar+bug@gmail.com
*2012-08-08T22:48:10Z*

Created attachment 650346
Patch, v1

An explanation of what's going on is in the patch.

---

## Comment 3 by justin.lebar+bug@gmail.com
*2012-08-08T22:49:02Z*

> An explanation of what's going on is in the patch.

Erm, apparently that got truncated.

> Calling show() causes EnsureMessageManager() to SetCallbackData() on the message manager.  If we 
> don't do this, then the message manager will throw when we try to send a message.

---

## Comment 4 by emorley@mozilla.com
*2012-08-08T23:06:01Z*

Please leave at a minimum the test name in the summary, or it breaks TBPL starring.

---

## Comment 5 by emorley@mozilla.com
*2012-08-08T23:06:28Z*

And thank you for looking into this :-)

---

## Comment 6 by justin.lebar+bug@gmail.com
*2012-08-09T03:00:39Z*

(In reply to Ed Morley [:edmorley] from comment #4)
> Please leave at a minimum the test name in the summary, or it breaks TBPL
> starring.

Is the basename sufficient, or do I need the full path?

---

## Comment 7 by emorley@mozilla.com
*2012-08-09T09:56:44Z*

(In reply to Justin Lebar [:jlebar] from comment #6)
> Is the basename sufficient, or do I need the full path?

Just the basename is fine :-)

---

## Comment 8 by justin.lebar+bug@gmail.com
*2012-08-09T14:56:29Z*

> Calling show() causes EnsureMessageManager() to SetCallbackData() on the message manager.  If we 
> don't do this, then the message manager will throw when we try to send a message.

See also bug 780546 comment 9; the only problem with that analysis was that I was looking at the wrong remote-browser-frame-shown call.  :)

---

## Comment 9 by emorley@mozilla.com
*2012-08-14T13:01:29Z*

https://hg.mozilla.org/mozilla-central/rev/c5779872c0f0

---
