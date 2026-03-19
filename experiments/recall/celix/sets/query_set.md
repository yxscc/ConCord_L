## Celix 查询集（Query Set / Spec Set）

本文件列出 Celix 上的 **查询/规范候选集合**。
这些条目优先选择并发/生命周期相关的修复提交。

### 约定

- **漏洞版本**：默认使用 `fix_commit^` 作为“有漏洞”的版本。
- **状态**：`待抽象 / spec草案 / 已自检`。

### 查询集条目（3）

- **Q1: scheduled event UAF (dispatcher/event loop)**
  - **VULN_ID**：`celix-e98a6ec-schedule-event-uaf`
  - **修复 commit**：`e98a6ec0942bc4c0ee660f68191bd300993565c1`
  - **漏洞版本**：`e98a6ec^`
  - **Spec**：`../specs/q1_schedule_event_uaf.concord`
  - **说明文档**：`../vulns/celix-e98a6ec-schedule-event-uaf/analysis.md`
  - **状态**：自检通过（3 处违反）

- **Q2: service tracker unregistration UAF**
  - **VULN_ID**：`celix-9051886-unregister-service-factory-uaf`
  - **修复 commit**：`905188635df2f8e0cca20fb63490f2a676bde48a`
  - **漏洞版本**：`9051886^`
  - **Spec**：`../specs/q2_service_factory_uaf.concord`
  - **说明文档**：`../vulns/celix-9051886-unregister-service-factory-uaf/analysis.md`
  - **状态**：自检通过（2 处违反）

- **Q3: tracked service useCount race**
  - **VULN_ID**：`celix-b04b1ba-tracked-service-usecount-race`
  - **修复 commit**：`b04b1bac6c6706e09a5716b502fb74db7fac4f30`
  - **漏洞版本**：`b04b1ba^`
  - **Spec**：`../specs/q3_usecount_race.concord`
  - **说明文档**：`../vulns/celix-b04b1ba-tracked-service-usecount-race/analysis.md`
  - **状态**：自检通过（1 处违反）

