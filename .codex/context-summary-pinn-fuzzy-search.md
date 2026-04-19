## 项目上下文摘要（PINN-Fuzzy 文献检索）

生成时间：2026-04-18

### 1. 相似实现/模式分析

- **模式1**：`C:\Users\wt\.codex\skills\review-search-strategy\SKILL.md`
  - 模式：先诊断主题结构与粒度，再生成 `base / broader / stricter` 三组 Scopus 检索式
  - 可复用：`TITLE-ABS-KEY(...) AND NOT TITLE(...)` 的检索骨架
  - 需注意：不能只凭直觉选最终 query，必须做 recent review coverage 对比

- **模式2**：`C:\Users\wt\.codex\skills\review-search-strategy\scripts\scopus_review_probe.py`
  - 模式：对单条 query 做时间窗限制、总命中统计、review 命中估计和标题级样本检查
  - 可复用：2022-2026 近五年窗口、`DOCTYPE(re)` review 估计、样本条目导出
  - 需注意：若 `DOCTYPE(re)` 不可靠，脚本会回退到“review-like”标题信号

- **模式3**：`C:\Users\wt\.codex\skills\review-search-strategy\scripts\compare_review_queries.py`
  - 模式：并列比较多条候选 query，按 review 覆盖优先排序
  - 可复用：`label:::query` 候选输入形式、比较结果 JSON 输出
  - 需注意：适合作为检索式选择器，不直接代替人工相关性判断

- **模式4**：`C:\Users\wt\.codex\skills\review-search-strategy\references\decision-rules.md`
  - 模式：按主题粗细粒度决定是否先放宽范围
  - 可复用：`<5 / 5-9 / 10-49 / >=50` review 命中阈值
  - 需注意：本主题属于“多概念 + 偏细粒度”，应准备更宽的备份 query

### 2. 主题诊断

- **研究目标**：检索“物理信息神经网络 + 模糊规则/模糊推理/模糊神经网络”相关论文
- **主题结构**：多概念主题
  - 概念 A：PINN / physics-informed learning / physics-guided neural methods
  - 概念 B：fuzzy / fuzzy logic / fuzzy rule / Takagi-Sugeno / neuro-fuzzy / ANFIS
  - 概念 C（可选）：industrial process / uncertain PDE / prior knowledge / hybrid modeling
- **粒度判断**：偏细
  - 如果把“工业场景 + PDE 不完备 + PINN + Fuzzy”全部同时写入首轮检索式，极可能过窄
  - 首轮应先锁定 A+B，再以 C 做 stricter 版本

### 3. 可复用组件清单

- `scopus_review_probe.py`：单条 query 探针
- `compare_review_queries.py`：候选 query 横向比较
- Scopus 查询骨架：`TITLE-ABS-KEY(core groups) AND NOT TITLE(noise)`

### 4. 测试/验证策略

- **验证框架**：本地 Scopus 技能脚本
- **验证方式**：
  - 对 `base / broader / stricter` 各跑一次 compare
  - 读取近五年总命中、review 命中/信号、样本标题
  - 选出更适合后续筛选的 query
- **判定标准**：
  - 相关标题命中率至少约 `5/10`
  - review 覆盖越高越好，但不得显著牺牲主题相关性

### 5. 依赖与集成点

- **外部依赖**：Scopus API、`SCOPUS_API_KEY`
- **内部依赖**：`review-search-strategy` 与 `scopus-search` 技能脚本
- **输出形式**：最终检索式、比较表、代表性论文列表、后续筛选建议

### 6. 技术选型理由

- **为什么优先 Scopus**：用户要的是正式论文检索，而不是零散网页结果；Scopus 更适合做可复现的数据库检索
- **为什么三档 query 并行**：本主题交叉性强，单一 query 容易要么太窄、要么太噪
- **为什么先不锁死工业场景**：工业应用表述过多样，首轮加入会显著损失召回率

### 7. 关键风险点

- **术语稀疏**：很多论文不会直接写 “fuzzy PINN”，而是写 “neuro-fuzzy”, “fuzzy rule-based”, “physics-informed fuzzy”
- **噪声风险**：`fuzzy` 容易引入图像分割、控制器调参、决策系统等非 PINN 文献
- **数据库偏差**：交叉主题 review 文献可能较少，需要混合读取 research papers
- **本地项目上下文不足**：当前仓库未检出有效文献材料，无法直接复用既有关键词表
