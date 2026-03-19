# Comments for MOZILLA-1574632

## Comment 0 by cchang@mozilla.com
*2019-08-16T21:31:18Z*

Per bug 1572273 comment 13, there is a potential deadlock in the Cubeb Rust backend on macOS. It can be produced if the cubeb stream is destroyed without being [stopped][stop] first.

[stop]: https://searchfox.org/mozilla-central/rev/15cff10fa2d10fcc763b22e909412dcd6e9c4e88/dom/media/GraphDriver.cpp#462

---

## Comment 1 by cchang@mozilla.com
*2019-10-11T21:37:23Z*

Created attachment 9100598
GitHub Pull Request

---

## Comment 2 by cchang@mozilla.com
*2019-10-11T21:37:52Z*

The pull request is merged.

---
