## 结论（我认为“容易被开发者接受”的点）

在 `drivers/net/wireless/virtual/mac80211_hwsim.c` 里存在一个**典型的对象生命周期并发问题**：

- **读者路径**：多个 `MAC80211_HWSIM` 的 netlink handler 会通过 `hwsim_radios_rht`（rhashtable）按 MAC 地址查到 `struct mac80211_hwsim_data *data`，随后继续使用该指针（有的路径还会 `mutex_lock(&data->mutex)`，因此可能睡眠）。
- **写者路径**：删除 radio（`HWSIM_CMD_DEL_RADIO`、netlink socket release 清理、netns 退出清理等）会先把 `data` 从 `hwsim_radios_rht` 里移除，然后很快调用 `mac80211_hwsim_del_radio()` 走 `ieee80211_unregister_hw()`/`ieee80211_free_hw()`，从而释放 `hw->priv`（也就是 `data` 本体）。

如果读者线程先拿到 `data` 指针，而写者线程并发删除并释放，就可能产生 **UAF**。

这个问题“像真 bug”的原因是：lookup 返回的是裸指针，且读者可能睡眠，无法用普通 RCU 读锁长时间包住；而删除路径在 remove 后没有等待任何 grace period 就释放。

## 我在工作区做的修复（可作为 patch/PR 的基础）

我已经在 `targets/linux/drivers/net/wireless/virtual/mac80211_hwsim.c` 里实现了一种相对直观、维护者也容易接受的方案：

- **SRCU 保护读者**（因为读者路径会睡眠）：
  - 读者：`srcu_read_lock()` → `rhashtable_lookup_fast()` → 使用 `data` → `srcu_read_unlock()`
  - 写者：`rhashtable_remove_fast()` 后，`synchronize_srcu()`，再去 `ieee80211_unregister_hw/free_hw`

并同时把原本容易误导的 `get_hwsim_data_ref_from_addr()` 换成了更明确的 helper（要求调用者成对释放 SRCU 读锁）。

## 已写好的 issue 文本（英文）

见同目录：`issue_text_rhashtable_lifetime_race.md`








