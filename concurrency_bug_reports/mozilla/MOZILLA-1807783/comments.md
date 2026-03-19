# Comments for MOZILLA-1807783

## Comment 0 by sergey.galich@outlook.com
*2022-12-28T06:36:46Z*

When `LoginManagerParent.sendLoginDataToChild()` [notices](https://searchfox.org/mozilla-central/rev/4c86c51a4fedf5569c948225984f8fe26713dbe4/toolkit/components/passwordmgr/LoginManagerParent.jsm#587) that `Services.logins.uiBusy` is `true` it will setup an observer to wait for `passwordmgr-crypto-login` or `passwordmgr-crypto-loginCanceled` notification.

`uiBusy` ends up reading `LoginManagerCrypto_SDR.uiBusy` flag, which is used in encrypt/encryptMany/decrypt/decryptMany like this:

```js
this._uiBusy = true;
try {
  ...
} finally {
      this._uiBusy = false;
      // If we triggered a primary password prompt, notify observers.
      if (!wasLoggedIn && this.isLoggedIn) {
        this._notifyObservers("passwordmgr-crypto-login");
      } else if (canceledMP) {
        this._notifyObservers("passwordmgr-crypto-loginCanceled");
      }
    }
```

It doesn't matter if actual UI was shown or not, this code will produce notifications only for events when Primary Password was entered or cancelled. When Primary Password is not required or system is already unlocked, no notification happens. And LoginManagerParent will never observe the event, effectively being blocked forever.

Bug 1807618 is having a lot of intermittent test failures because of that race condition.

---

## Comment 1 by sergey.galich@outlook.com
*2022-12-28T08:48:04Z*

Created attachment 9309976
Bug 1807783 - Race condition in LoginManagerParent.sendLoginDataToChild() r=#credential-management-reviewers

---

## Comment 2 by pulsebot@bmo.tld
*2023-01-04T08:28:51Z*

Pushed by sgalich@mozilla.com:
https://hg.mozilla.org/integration/autoland/rev/8a264873bd92
Race condition in LoginManagerParent.sendLoginDataToChild() r=credential-management-reviewers,dimi

---

## Comment 3 by csabou@mozilla.com
*2023-01-04T16:42:10Z*

https://hg.mozilla.org/mozilla-central/rev/8a264873bd92

---
