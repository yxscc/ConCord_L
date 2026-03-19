# Comments for MOZILLA-1661398

## Comment 0 by kinetik@flim.org
*2020-08-27T05:31:40Z*

If a state_callback is triggered during stream_init (due to a backend initialization error), a deadlock may occur in the following situation:

1. Client calling thread (CubebOperation) calls stream_init, sends message to server, waits for response
2. Main server thread (AudioIPC Server) receives message, calls cubeb_stream_init and blocks waiting for initialization to complete
3. PulseAudio mainloop thread (threaded-ml) calls PulseStream::new::check_error and triggers CUBEB_STATE_ERROR due to a bad stream state
4. Server's state_callback (on threaded-ml) sends state error message to client, waits for response

Step 4 never completes because the machinery expected to hand the callback-related messages on the client side is only initialization after the stream_init in step 1 returns from the server.

This may be a PulseAudio backend specific issue, I haven't checked the other backends yet.

---

## Comment 1 by apehrson@mozilla.com
*2020-08-27T13:24:55Z*

FWIW, A simple STR for this is, on linux without bug 1632864:
1. Load https://mozilla.github.io/webrtc-landing/gum_test.html
2. Click Microphone and approve the permission prompt
3. Unplug the microphone

(this should be enough to trigger the deadlock, but to observe the user-facing symptoms of it):
4. Load https://mozilla.github.io/webrtc-landing/gum_test.html
5. Click Microphone

Expected: A permission prompt, or if the permission is persistent, a playing media element
Actual: Nothing happens

---

## Comment 2 by kinetik@flim.org
*2020-10-15T08:43:04Z*

Created attachment 9181739
GitHub Pull Request

---

## Comment 3 by kinetik@flim.org
*2020-10-22T19:59:57Z*

Fixed via bug 1672275.

---
