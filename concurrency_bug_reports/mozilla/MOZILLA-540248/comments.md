# Comments for MOZILLA-540248

## Comment 0 by tellrob@gmail.com
*2010-01-17T07:56:34Z*

Created attachment 422062
Don't set the title in previewmode

There seems to be a race condition in the Windows taskbar. If the main window updates its title during a preview, that title is drawn instead of the focused preview's title. In tabbrowser.xml we are intentionally changing the title but one of the possible solutions in bug 520807 would cause the DWM to no longer draw the titlebar. This patch removes that change in title while in previewmode. This method is not perfect though - any update to the actual window title (say via some JS on a timer) overrides the title drawn by the DWM during preview. This issue also affects IE8.

---

## Comment 1 by dao+bmo@mozilla.com
*2010-01-17T11:45:03Z*

So as long as we draw the title bar, this means we would display the title for the tab that was selected beforehand? I don't think we want this.

---

## Comment 2 by tellrob@gmail.com
*2010-01-17T16:52:59Z*

(In reply to comment #1)
> So as long as we draw the title bar, this means we would display the title for
> the tab that was selected beforehand? I don't think we want this.

No. If we ask the DWM to draw the frame, then the title is always displayed correctly but the rest of the frame is not for maximized windows (bug 502807).

If we don't ask the DWM to draw the frame, then it will still draw the title of the previewed tab for us (though over the last-seen image of the window so there will be a frame). It will not, however, draw the rest of the frame.

We could avoid this whole issue (including DHTML changes to the title) if we drew *everything* about the window but that's not slated until the Firefox 4.0 timeframe so this is a temporary fix in a sense.

---

## Comment 3 by dao+bmo@mozilla.com
*2010-01-17T17:01:48Z*

Comment on attachment 422062
Don't set the title in previewmode

>             // Don't switch the fast find - this tab switch is temporary

You should update this comment and add a reference to this bug.

---

## Comment 4 by tellrob@gmail.com
*2010-01-17T17:12:39Z*

Created attachment 422096
Don't set the title in previewmode

---

## Comment 5 by tellrob@gmail.com
*2010-01-17T17:14:38Z*

Created attachment 422097
Don't set the title in previewmode

Oops, updated the wrong comment.

---

## Comment 6 by dao+bmo@mozilla.com
*2010-01-17T17:33:52Z*

Comment on attachment 422097
Don't set the title in previewmode

>+            if (!this._previewMode) {
>+              // Don't switch the fast find - this tab switch is temporary
>               this._fastFind.setDocShell(this.mCurrentBrowser.docShell);

This doesn't make sense now: "Don't" and "this tab switch is temporary" refer to the preceding line, contrary to how code comments are usually written.

>+              // XXX Bug 540248 - don't update the titlebar during preview
>+              this.updateTitlebar();

Same here.

---

## Comment 7 by tellrob@gmail.com
*2010-01-17T18:48:49Z*

Created attachment 422109
Don't set the title in previewmode

(In reply to comment #6)
> (From update of attachment 422097 [details])
> >+            if (!this._previewMode) {
> >+              // Don't switch the fast find - this tab switch is temporary
> >               this._fastFind.setDocShell(this.mCurrentBrowser.docShell);
> 
> This doesn't make sense now: "Don't" and "this tab switch is temporary" refer
> to the preceding line, contrary to how code comments are usually written.
> 
> >+              // XXX Bug 540248 - don't update the titlebar during preview
> >+              this.updateTitlebar();
> 
> Same here.

Ah right. Was not fully awake when I edited this. Better?

---

## Comment 8 by dao+bmo@mozilla.com
*2010-01-17T19:03:06Z*

That's certainly better.

---

## Comment 9 by tellrob@gmail.com
*2010-03-09T23:56:09Z*

Pushed to mozilla-central:
http://hg.mozilla.org/mozilla-central/rev/d39bcd1d6ff8

---

## Comment 10 by tellrob@gmail.com
*2010-03-10T21:10:50Z*

Comment on attachment 422109
Don't set the title in previewmode

Requesting approval so that bug 520807 can be backported to 1.9.2.

---

## Comment 11 by christian@legnitto.com
*2010-05-12T17:49:44Z*

Comment on attachment 422109
Don't set the title in previewmode

a=LegNeato for 1.9.2.5. Please ONLY land this on mozilla-1.9.2 default, as we are still working on 1.9.2.4 on the relbranch

---

## Comment 12 by mak@mozilla.com
*2010-06-24T19:26:12Z*

http://hg.mozilla.org/releases/mozilla-1.9.2/rev/4a05e2566508

---
