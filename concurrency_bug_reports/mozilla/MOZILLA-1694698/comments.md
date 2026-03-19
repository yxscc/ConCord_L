# Comments for MOZILLA-1694698

## Comment 0 by susah.yak@gmail.com
*2021-02-24T16:43:07Z*

Created attachment 9205131
pointerlock+inputfile.html

When using `setTimeout` to adjust strict timing to call `requestPointerLock()` and `window.open(URL)` surprisingly the pointerLock will applied to the new window URL. 

After pointer is set to locked state, the MouseEvent still  pass to website that trigger the pointerlock, thus allow the script origin to listen user [MouseEvent](https://www.w3.org/TR/pointerlock/#dfn-target) movement data (including `mousemove`, `mousedown`, `mouseup`, `click`, and `wheel`) while user on another tab.

Interestingly I found when change pointerLock element to e.g. `<input type="file">` or `<select><options>` and etc. (I'm still explore to find interesting HTML element), the mouse click event will redirected to the element, so it also possible to trick user that the dialog was initiated by the current tab page.

In the attached testcase I'm using `<input type="file">` element to demonstrate to trick the user that upload file dialog was initiated by the current tab page.

## Version Tested:
- Firefox Nightly 88.0a1 (2021-02-24) (64-bit)
- Firefox Release 86.0 (64-bit)

## Steps to Reproduce:
1. Visit attached pointerlock+inputfile.html
2. Click "Visit VT to Upload File" button
3. VirusTotal page is opened on new tab with pointer set to lock state (If VirusTotal tab immediately closed click again until success) (works most of the time on Windows 10, but on Linux may need to click for 2-5 times)
4. Click "Choose file" button on VirusTotal page or click any on the page
5. File upload dialog is open (as initiated by VirusTotal page)
6. Select any file then the file is submitted to script origin page

---

## Comment 1 by susah.yak@gmail.com
*2021-02-24T16:54:22Z*

Created attachment 9205135
Firefox - pointerLock on Any Window Open URL + Input FIle.mp4

---

## Comment 2 by susah.yak@gmail.com
*2021-02-24T19:06:14Z*

Created attachment 9205168
pointerlock+selectoption.html

Hereby I attach PoC testcase using `<select><options>` HTML element.

After click anywhere on the page the select options will appear on the Expedia page (so it looks pretty convincing that the dropdown showed by the Expedia page). When the user selects from the dropdown, the script origin will be able to read the selected value.

---

## Comment 3 by susah.yak@gmail.com
*2021-02-24T19:12:23Z*

Created attachment 9205169
Firefox - pointerLock on Any Window Open URL + Select Option.mp4

---

## Comment 4 by susah.yak@gmail.com
*2021-02-28T16:16:56Z*

Created attachment 9205950
pointerlock+space.html

Hereby I attach my early testcase for bisection purpose, it works for older versions of Firefox (work from Firefox 82). 

To use the testcase, just allow the pop-up blocker then hold down "space" until the pointer is successfully locked on the target website.

---

## Comment 5 by susah.yak@gmail.com
*2021-02-28T16:22:31Z*


When I bisect this using my early testcase [pointerlock+space.html](https://bugzilla.mozilla.org/attachment.cgi?id=9205950) (that work for older versions of Firefox). 

Mozregression says it is a regression of "Bug 1662587 - Make pointer lock fission compatible":
```
2021-02-28T20:57:28.488000: INFO : Narrowed integration regression window from [f8254837, 9863c168] (3 builds) to [f8254837, 45eb5295] (2 builds) (~1 steps left)
2021-02-28T20:57:28.494000: DEBUG : Starting merge handling...
2021-02-28T20:57:28.495000: DEBUG : Using url: https://hg.mozilla.org/integration/autoland/json-pushes?changeset=45eb5295b99bb22925db3355781b35cd5c1ce653&full=1
2021-02-28T20:57:28.495000: DEBUG : redo: attempt 1/3
2021-02-28T20:57:28.495000: DEBUG : redo: retry: calling _default_get with args: ('https://hg.mozilla.org/integration/autoland/json-pushes?changeset=45eb5295b99bb22925db3355781b35cd5c1ce653&full=1',), kwargs: {}, attempt #1
2021-02-28T20:57:28.497000: DEBUG : urllib3.connectionpool: Resetting dropped connection: hg.mozilla.org
2021-02-28T20:57:30.544000: DEBUG : urllib3.connectionpool: https://hg.mozilla.org:443 "GET /integration/autoland/json-pushes?changeset=45eb5295b99bb22925db3355781b35cd5c1ce653&full=1 HTTP/1.1" 200 None
2021-02-28T20:57:30.602000: DEBUG : Found commit message:
Bug 1662587 - Make pointer lock fission compatible; r=smaug

Now requesting/releasing pointer lock in content process will send IPC to let
parent process know which content process request a lock, so parent process
could dispatch mouse event to the right content process. And if there is already
a content proess had a lock, parent process will reject lock request from other
content proesses.

Differential Revision: https://phabricator.services.mozilla.com/D90313

2021-02-28T20:57:30.602000: DEBUG : Did not find a branch, checking all integration branches
2021-02-28T20:57:30.603000: INFO : The bisection is done.
```

---

## Comment 6 by susah.yak@gmail.com
*2021-02-28T19:48:43Z*

Thanks to the mozregression tool! it's very great to speeding up finding a regression!

The upgraded testcase [pointerlock+inputfile.html](https://bugzilla.mozilla.org/attachment.cgi?id=9205131) and [pointerlock+selectoption.html](https://bugzilla.mozilla.org/attachment.cgi?id=9205168) which only use one-click pointer lock (without disable pop-up blocker and without keyboard interaction) according to mozregression it's possible because of commit "Bug 1684837 - Adjust pointer lock request handling":

```
2021-03-01T02:25:56.902000: INFO : Narrowed integration regression window from [a8ec4b49, 40e9698f] (3 builds) to [a13bf50d, 40e9698f] (2 builds) (~1 steps left)
2021-03-01T02:25:56.915000: DEBUG : Starting merge handling...
2021-03-01T02:25:56.916000: DEBUG : Using url: https://hg.mozilla.org/integration/autoland/json-pushes?changeset=40e9698f5ca3e4f256ad1f05c8245c2b2858cf14&full=1
2021-03-01T02:25:56.916000: DEBUG : redo: attempt 1/3
2021-03-01T02:25:56.916000: DEBUG : redo: retry: calling _default_get with args: ('https://hg.mozilla.org/integration/autoland/json-pushes?changeset=40e9698f5ca3e4f256ad1f05c8245c2b2858cf14&full=1',), kwargs: {}, attempt #1
2021-03-01T02:25:56.918000: DEBUG : urllib3.connectionpool: Resetting dropped connection: hg.mozilla.org
2021-03-01T02:25:58.633000: DEBUG : urllib3.connectionpool: https://hg.mozilla.org:443 "GET /integration/autoland/json-pushes?changeset=40e9698f5ca3e4f256ad1f05c8245c2b2858cf14&full=1 HTTP/1.1" 200 None
2021-03-01T02:25:58.683000: DEBUG : Found commit message:
Bug 1684837 - Adjust pointer lock request handling; r=smaug

Differential Revision: https://phabricator.services.mozilla.com/D100960

2021-03-01T02:25:58.683000: DEBUG : Did not find a branch, checking all integration branches
2021-03-01T02:25:58.685000: INFO : The bisection is done.
```

---

## Comment 7 by echen@mozilla.com
*2021-03-01T15:28:41Z*

When the browser switch to (In reply to Irvan Kurniawan (:sourc7) from comment #0)
> When using `setTimeout` to adjust strict timing to call `requestPointerLock()` and `window.open(URL)` surprisingly the pointerLock will applied to the new window URL. 

I guess you said "the pointerlock is applied to the new window" is because you see the pointer lock notification on the opened window? but the notification in URL is the opener one, so the pointerLock is actually applied to the opener, not the new window.

> After pointer is set to locked state, the MouseEvent still pass to website that trigger the pointerlock, thus allow the script origin to listen user [MouseEvent](https://www.w3.org/TR/pointerlock/#dfn-target) movement data (including `mousemove`, `mousedown`, `mouseup`, `click`, and `wheel`) while user on another tab.

When the focus is moved out of the pointer locked window, the pointer locked should be released, but it seems there is a small timing that pointer lock isn't yet released on the pointer locked window, and user click mouse on the newly focused window, the mouse event is dispatched to pointer locked window.

Irvan, do you still see mouse event dispatched to the opener window after the new window is full loaded? I think this only happens in a small time frame right after focus is switched to the new window.

---

## Comment 8 by susah.yak@gmail.com
*2021-03-01T16:05:08Z*

(In reply to Edgar Chen [:edgar] from comment #7)
> I guess you said "the pointerlock is applied to the new window" is because you see the pointer lock notification on the opened window? but the notification in URL is the opener one, so the pointerLock is actually applied to the opener, not the new window.

Right, the pointerLock is applied to the opener, but the tab still focus on the opened window.

> When the focus is moved out of the pointer locked window, the pointer locked should be released, but it seems there is a small timing that pointer lock isn't yet released on the pointer locked window, and user click mouse on the newly focused window, the mouse event is dispatched to pointer locked window.
> 
> Irvan, do you still see mouse event dispatched to the opener window after the new window is full loaded? I think this only happens in a small time frame right after focus is switched to the new window.

Yes, the mouse event still redirected to the opener window, even after the new window is fully loaded (as on the demonstration video). The opener window is also still able to listen the [MouseEvent](https://www.w3.org/TR/pointerlock/#dfn-target) movement data. 

Did the pointerlock is released after new window is loaded on your end? Try to access the testcase using `http://` or `https://` protocol, because I was experience the same issue, when I access the testcase using `file://` protocol the pointerlock is unexpectedly released.

---

## Comment 9 by echen@mozilla.com
*2021-03-01T16:20:28Z*

(In reply to Irvan Kurniawan (:sourc7) from comment #8)
> Did the pointerlock is released after new window is loaded on your end? Try to access the testcase using `http://` or `https://` protocol, because I was experience the same issue, when I access the testcase using `file://` protocol the pointerlock is unexpectedly released.

Yeah, the pointerlock is release when the new window is loading on my side (I access the testcase via https://).
Another question: Does the switching tab make pointer lock get released? Thanks!

---

## Comment 10 by susah.yak@gmail.com
*2021-03-01T16:39:26Z*

(In reply to Edgar Chen [:edgar] from comment #9)
> 
> Yeah, the pointerlock is release when the new window is loading on my side (I access the testcase via https://).

I'm currently able to reproduce this using Arch Linux and Windows 10, the pointerlock is still locked on the new window (as on demonstration video). What OS do you use? Can you try to reproduce this on fresh Firefox profile or other OS?

> Another question: Does the switching tab make pointer lock get released? Thanks!

As the mouse is on the locked state, switching tab using mouse is not possible. The user can release the pointerlock using keyboard shortcut.

---

## Comment 11 by echen@mozilla.com
*2021-03-02T20:19:50Z*

(In reply to Irvan Kurniawan (:sourc7) from comment #10)
> Can you try to reproduce this on fresh Firefox profile or other OS?

I could reproduce this on a fresh profile, I guess the timing is different with a fresh profile and make it easy to hit this. Thanks!

---

## Comment 12 by susah.yak@gmail.com
*2021-03-02T20:33:34Z*

(In reply to Edgar Chen [:edgar] from comment #11)
> I could reproduce this on a fresh profile, I guess the timing is different with a fresh profile and make it easy to hit this. Thanks!

Thanks Edgar for the update, I'm glad you able to reproduce the issue.

I guess your previous profile had Fission enabled, because I had same problem when Fission was enabled it caused pointerlock to be released after the page loaded.

---

## Comment 13 by echen@mozilla.com
*2021-03-02T20:52:58Z*

(In reply to Irvan Kurniawan (:sourc7) from comment #12)
> I guess your previous profile had Fission enabled, because I had same problem when Fission was enabled it caused pointerlock to be released after the page loaded.

Thanks for this information! I think you are right, I disabled the fission on my daily used Nightly, I could also reproduce it.

---

## Comment 14 by echen@mozilla.com
*2021-03-15T08:58:57Z*

Created attachment 9209061
Bug 1694698 - Reject pointer lock request if the active tab is changed;

---

## Comment 15 by aryx.bugmail@gmx-topmail.de
*2021-03-16T21:52:06Z*

Reject pointer lock request if the active tab is changed; r=smaug
https://hg.mozilla.org/integration/autoland/rev/f6a25854b70b6e3e951b80bc474fd704422859a4
https://hg.mozilla.org/mozilla-central/rev/f6a25854b70b

---

## Comment 16 by susah.yak@gmail.com
*2021-03-19T17:43:13Z*

I am no longer able to reproduce this (using both testcases) with Firefox Nightly 88.0a1 (2021-03-19) (64-bit) on Arch Linux and Windows 10. I verified this as fixed.

---

## Comment 17 by ryanvm@gmail.com
*2021-03-25T21:32:16Z*

Does this affect ESR78, and if so, do we need to consider it for backport? If yes, it'll need a rebased patch as well.

---

## Comment 18 by echen@mozilla.com
*2021-03-25T21:44:07Z*

No, this doesn't affect ESR78.

---

## Comment 19 by tom@mozilla.com
*2021-04-13T20:16:52Z*

Created attachment 9215605
advisory.txt

---

## Comment 20 by tom@mozilla.com
*2021-04-14T13:50:47Z*

Created attachment 9215772
advisory.txt

---
