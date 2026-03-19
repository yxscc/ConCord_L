# Comments for MOZILLA-1245286

## Comment 0 by terrence.d.cole@gmail.com
*2016-02-02T22:12:23Z*

Created attachment 8715013
torn_interruptFunc-v0.diff

The watchdog checks if interruptFunc isNull before reporting. Since interruptFunc is a Value held via PersistentRooted, we have no guarantee that the main thread isn't moving the target function or setting a target function, or any other state.  Instead of looking at the Value, let's add an Atomic flag next to it that we can check.

---

## Comment 1 by terrence.d.cole@gmail.com
*2016-02-03T23:50:32Z*

https://hg.mozilla.org/integration/mozilla-inbound/rev/8d177f82c65dc92c23865654e6b33deccde5551b
Bug 1245286 - Do not access the shell's interruptFunc off the main thread; r=jonco

---

## Comment 2 by cbook@mozilla.com
*2016-02-04T11:16:01Z*

https://hg.mozilla.org/mozilla-central/rev/8d177f82c65d

---
