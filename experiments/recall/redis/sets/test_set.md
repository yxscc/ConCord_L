## Redis 测试集（Test Set）

本文件列出召回率实验的 **测试集漏洞**。

### 约定

- **漏洞版本**：默认使用 `fix_commit^`（修复提交的父提交）作为“有漏洞”的版本。
- **证据**：尽量提供 PR/issue、commit message 摘要、以及关键代码位置。

### 测试集条目（3）

- **T1: blocking RM_Call use-after-free**
  - **VULN_ID**：`redis-153f8f082-blocking-rm-call-uaf`
  - **修复 commit**：`153f8f082e96da08a2d1763a8e45db1bcd1209ff`（PR `#12342`）
  - **漏洞版本**：`153f8f082^`
  - **说明文档**：`../vulns/redis-153f8f082-blocking-rm-call-uaf/analysis.md`

- **T2: Sentinel re-register free-after-use**
  - **VULN_ID**：`redis-a7179e757-sentinel-reregister-free-after-use`
  - **修复 commit**：`a7179e75705aab90b155d0512d7e8e0fffd60383`（PR `#10333`）
  - **漏洞版本**：`a7179e757^`
  - **说明文档**：`../vulns/redis-a7179e757-sentinel-reregister-free-after-use/analysis.md`

- **T3: timer recursive call use-after-free（refcount fix）**
  - **VULN_ID**：`redis-41cabca2a-timer-event-recursive-free`
  - **修复 commit**：`41cabca2ab4478c3288d0d97419f4412785652bc`
  - **漏洞版本**：`41cabca2a^`
  - **说明文档**：`../vulns/redis-41cabca2a-timer-event-recursive-free/analysis.md`

