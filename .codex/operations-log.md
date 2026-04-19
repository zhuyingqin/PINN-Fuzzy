## 操作日志

### 2026-04-18 任务初始化

- 任务目标：为“PINN 与 Fuzzy 结合”主题设计可复现的论文检索策略，并检索相似论文线索。
- 用户输入摘要：用户关注工业场景下 PDE 难以准确构建，考虑用模糊网络/模糊规则补足物理先验表达能力，希望检索相关论文。
- 已读取技能：
  - `C:\Users\wt\.codex\skills\review-search-strategy\SKILL.md`
  - `C:\Users\wt\.codex\skills\review-search-strategy\references\prompt-templates.md`
  - `C:\Users\wt\.codex\skills\review-search-strategy\references\decision-rules.md`
  - `C:\Users\wt\.codex\skills\scopus-search\SKILL.md`
- 已读取脚本：
  - `C:\Users\wt\.codex\skills\review-search-strategy\scripts\compare_review_queries.py`
  - `C:\Users\wt\.codex\skills\review-search-strategy\scripts\scopus_review_probe.py`
- 环境确认：
  - 当前目录：`F:\论文\PINN-Fuzzy`
  - `.codex/` 初始不存在，已创建本地工作文件
  - `SCOPUS_API_KEY` 已配置
- 工具偏差记录：
  - 仓库要求的 `sequential-thinking`、`shrimp-task-manager`、`desktop-commander` 当前会话不可用
  - 替代方案：
    - 结构化分析：使用内部推理 + `update_plan`
    - 本地文件读取：使用 `shell_command`
    - 本地文件写入：使用 `apply_patch`
    - 文献数据库比对：使用本地 Scopus 技能脚本
- 本地仓库检索结果：
  - 多次尝试列目录与关键词搜索，当前目录未返回可用项目文件，暂视为“无现成本地文献/笔记上下文”
  - 因此本次主题术语构建主要依赖用户描述、技能规则与数据库探针

### 2026-04-18 检索式设计与数据库验证

- 主题拆解结论：
  - 概念 A：`PINN / physics-informed / physics-guided / physics-constrained`
  - 概念 B：`fuzzy logic / fuzzy rule / fuzzy inference / neuro-fuzzy / ANFIS / fuzzy neural network`
  - 可选概念 C：`PDE / differential equation / forward-inverse problem / industrial hybrid modeling`
- 首轮候选式：
  - `broader`：A + B
  - `base`：A + B（强化 fuzzy rule / neuro-fuzzy / ANFIS）
  - `stricter`：A + B + `rule-based / knowledge-based / hybrid / interpretable`
- 首轮 Scopus 近五年窗口：`2022-2026`
- 首轮 compare 结果：
  - `broader`：`49` 条，`3` 篇 review，噪声偏高
  - `base`：`34` 条，`3` 篇 review，相关性略优于 broader
  - `stricter`：`8` 条，`1` 篇 review，过窄
- 首轮判断：
  - 按脚本排序，`broader` 为 suggested winner
  - 人工结合标题相关性判断，`base` 更适合作为第一轮人工筛选入口
  - 整体仍属“稀疏交叉主题”，不能只依赖 review，需要混合研究论文
- 第二轮精化策略：
  - 不继续堆排除词，改为增加核心概念 `PDE / differential equation / forward-inverse problem`
  - 另补充“直接短语检索”以抓取明确自称 fuzzy-PINN / PIFNN / FPINN 的论文
- 第二轮精化结果：
  - PDE 精化式：`9` 条
  - 直接短语式：`10` 条
- 第二轮高相关命中论文：
  - `Interval and fuzzy physics-informed neural networks for uncertain fields`，`Probabilistic Engineering Mechanics`，2022，DOI: `10.1016/j.probengmech.2022.103240`
  - `Deep fuzzy physics-informed neural networks for forward and inverse PDE problems`，`Neural Networks`，2025，DOI: `10.1016/j.neunet.2024.106750`
  - `Physics-informed neural networks enhanced by cross-attention-based feature fusion and fuzzy logic for solving nonlinear PDEs`，`Neurocomputing`，2026，DOI: `10.1016/j.neucom.2025.132565`
  - `Physics-informed neural network with fuzzy partial differential equation for pavement performance prediction`，`Automation in Construction`，2025，DOI: `10.1016/j.autcon.2025.105983`
  - `On physics-informed fuzzy neural network for the state of health prediction of lithium-ion batteries`，`Journal of Energy Storage`，2026，DOI: `10.1016/j.est.2026.121467`
  - `MmPiFNN: A multi-mode physics-informed fuzzy neural network for passive recognition of surface ships by underwater equipment using ship radiated noise signals`，`Defence Technology`，2025，DOI: `10.1016/j.dt.2025.11.003`
- 过程偏差记录：
  - PowerShell 直接传递长 Scopus 检索式时发生参数拆分
  - 采用内联 Python 传递 argv 规避壳层引号问题
  - Windows `gbk` 编码导致 JSON 输出报错，使用 `PYTHONIOENCODING=utf-8` 与 `stdout.reconfigure(encoding='utf-8')` 修复

### 2026-04-18 Base 全量导出

- 使用技能：`C:\Users\wt\.codex\skills\scopus-search\SKILL.md`
- 执行查询：
  - `TITLE-ABS-KEY(("physics-informed neural network*" OR "physics informed neural network*" OR PINN OR PINNs OR "physics-guided neural network*" OR "physics-constrained neural network*") AND ("fuzzy logic" OR "fuzzy rule*" OR "fuzzy inference" OR "fuzzy system*" OR "neuro-fuzzy" OR ANFIS OR "adaptive neuro-fuzzy inference system*" OR "fuzzy neural network*" OR ("Takagi-Sugeno" W/3 fuzzy))) AND NOT TITLE("dark matter" OR image* OR segmentation OR classifier OR clustering)`
- 执行方式：
  - `scopus_search.py`
  - 参数：`--get-all --use-cursor --abstract-limit 0 --json`
- 导出结果：
  - 总命中：`36`
  - 实际导出：`36`
  - 输出文件：
    - `F:\论文\PINN-Fuzzy\.codex\scopus-base-results.json`
    - `F:\论文\PINN-Fuzzy\.codex\scopus-base-results-summary.md`
- 结果结构统计：
  - `Article`: `20`
  - `Conference Paper`: `6`
  - `Conference Review`: `4`
  - `Review`: `3`
  - `Short Survey`: `1`
  - `Book Chapter`: `1`
  - `Note`: `1`
- 年份分布：
  - `2026`: `11`
  - `2025`: `13`
  - `2024`: `4`
  - `2023`: `4`
  - `2022`: `2`
  - `2021`: `2`

### 2026-04-18 PINN 全量摘要导出

- 用户目标：构建 PINN 相关 Scopus 检索式，并导出全部摘要到本地文件
- 构建的广义 PINN 检索式：
  - `TITLE-ABS-KEY("physics-informed neural network*" OR "physics informed neural network*" OR "physics-informed deep neural network*" OR "physics informed deep neural network*" OR PINN OR PINNs)`
- 规模探针：
  - 总命中约 `8797`
  - 单体全量导出在前台运行超过 `1` 小时仍未完成
- 处置策略：
  - 停止前台单体大任务
  - 改为按年份分批导出，仍然使用 `scopus_search.py`
- 新增脚本：
  - `F:\论文\PINN-Fuzzy\.codex\run_scopus_pinn_batch_export.py`
- 批量导出目录：
  - `F:\论文\PINN-Fuzzy\.codex\scopus-pinn-batches\`
- 状态文件：
  - `manifest.json`
  - `run.log`
- 启动时间：
  - `2026-04-18T19:31:55`
- 当前状态：
  - `2026` 年批次已开始执行

### 2026-04-18 PINN 检索式缩紧

- 用户要求：缩紧广义 PINN 检索式
- 已比较的候选规模：
  - `TITLE(...)`：`4803`
  - `TITLE(...) AND (DOCTYPE(ar) OR DOCTYPE(re)) AND NOT TITLE(correction OR corrigendum OR erratum OR editorial OR retraction)`：`3523`
  - `TITLE("physics-informed neural network" OR "physics informed neural network" OR "physics-informed neural networks" OR "physics informed neural networks") AND (DOCTYPE(ar) OR DOCTYPE(re)) AND NOT TITLE(correction OR corrigendum OR erratum OR editorial OR retraction)`：`3030`
- 选择理由：
  - 只保留标题中的完整短语，去掉 `PINN/PINNs` 缩写带来的噪声
  - 只保留 `Article` 与 `Review`
  - 去掉更正、勘误、社论、撤稿等非正文文献
- 缩紧后采用的检索式：
  - `TITLE("physics-informed neural network" OR "physics informed neural network" OR "physics-informed neural networks" OR "physics informed neural networks") AND (DOCTYPE(ar) OR DOCTYPE(re)) AND NOT TITLE(correction OR corrigendum OR erratum OR editorial OR retraction)`
- 新导出策略：
  - 按年份分批导出全部摘要
- 新增脚本：
  - `F:\论文\PINN-Fuzzy\.codex\run_scopus_pinn_tight_batch_export.py`
- 新导出目录：
  - `F:\论文\PINN-Fuzzy\.codex\scopus-pinn-tight-batches\`
- 状态文件：
  - `manifest.json`
  - `run.log`
- 启动时间：
  - `2026-04-18T20:33:11`
- 当前状态：
  - `2026` 年批次已开始执行
