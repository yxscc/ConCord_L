Title: mac80211_hwsim: possible use-after-free from lockless rhashtable lookup during radio removal (HWSIM_CMD_* vs HWSIM_CMD_DEL_RADIO/netns cleanup)

Hi,

While looking at `drivers/net/wireless/virtual/mac80211_hwsim.c`, I think there is a lifetime race that can lead to a use-after-free when a radio is removed concurrently with certain `MAC80211_HWSIM` generic netlink commands.

This is easy to miss because the helper is named like it returns a stable reference, but it currently just returns a raw pointer from an rhashtable lookup.

## Summary

- The code uses `hwsim_radios_rht` (rhashtable) to map MAC addresses to `struct mac80211_hwsim_data`.
- Several netlink handlers look up `struct mac80211_hwsim_data *` by address and then dereference it (sometimes taking `data->mutex`, i.e. potentially sleeping).
- Radio removal paths remove the entry from the hashtable/list and then proceed to unregister/free the underlying `ieee80211_hw` (and thus free `hw->priv`, i.e. `struct mac80211_hwsim_data`), without waiting for in-flight lookups/users to finish.

This allows a window where a netlink handler has already retrieved a `data` pointer, but another thread concurrently removes and frees the object.

## Suspected problematic call paths

### Readers (lookup by address, then use `data`)

The following netlink handlers do an address->data lookup and then use the pointer:

- `hwsim_pmsr_report_nl()` (uses `data->mutex`, updates `data->pmsr_request`, calls into cfg80211)
- `hwsim_tx_info_frame_received_nl()` (locks `data->pending.lock`, dereferences `data->hw`, etc.)
- `hwsim_cloned_frame_received_nl()` (may take `data->mutex`, dereferences `data->hw`, etc.)

The lookup was performed via:

- `get_hwsim_data_ref_from_addr()` which returned `rhashtable_lookup_fast(...)` with no lifetime protection/refcounting.

### Writers (remove from hashtable, then free)

The removal paths remove from the list and `hwsim_radios_rht`, and then call:

- `mac80211_hwsim_del_radio()` -> `ieee80211_unregister_hw()` / `ieee80211_free_hw()`

Examples:

- `hwsim_del_radio_nl()`
- `remove_user_radios()` (via netlink notify on socket release)
- `hwsim_exit_net()` (netns teardown)

## Why this looks like a real bug

- `rhashtable_lookup_fast()` provides a pointer, but the lifetime of the returned object is not extended.
- Readers do not appear to hold a lock that prevents freeing the object (and some readers may sleep).
- Writers free the underlying object shortly after removing it from the hashtable/list, with no grace period.

So it seems plausible that a concurrent netlink handler can use `data` after it has been freed.

## Reproduction idea (rough)

I don't have a minimal reproducer script here, but the pattern seems like it should be triggerable with KASAN by:

1) Loading `mac80211_hwsim` and creating radios.
2) In one thread: continuously send `MAC80211_HWSIM` netlink commands that use the address->radio mapping (e.g. `HWSIM_CMD_FRAME` / `HWSIM_CMD_TX_INFO_FRAME` / `HWSIM_CMD_REPORT_PMSR`).
3) In another thread: repeatedly remove radios (`HWSIM_CMD_DEL_RADIO`) or trigger cleanup paths (e.g. close the owning netlink socket for user-created radios, or netns teardown).

## Suggested fix direction

Since readers may sleep, a reasonable approach is to protect the address->radio lookup + use with SRCU:

- Wrap the reader-side (lookup + use) with `srcu_read_lock()`/`srcu_read_unlock()`.
- After `rhashtable_remove_fast(...)` in the removal path (once the object is no longer discoverable), call `synchronize_srcu()` before unregistering/freeing the radio.

This provides a clear grace period for in-flight readers.

If this diagnosis matches your expectations, I can also send a patch implementing the SRCU lifetime protection.

Thanks!








