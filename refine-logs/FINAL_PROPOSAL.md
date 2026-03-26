# Research Proposal: Fuzzy Prior-Guided PINN for Misspecified PDEs

## Problem Anchor

- **Bottom-line problem**: 当控制方程不准确、不完备或局部失效时，如何把可解释的先验知识注入 PINN，使其既能恢复状态解，又不把模型缺口错误吸收到参数或状态残差里。
- **Must-solve bottleneck**: 标准 inverse PINN 往往把“参数漂移”和“未知闭合/源项”混在一起拟合，导致解看似能对齐数据，但物理解释错误、外推脆弱、参数不可辨识。
- **Non-goals**: 不是做一个通用 fuzzy uncertainty paper；不是单纯处理 noisy data；不是首篇就堆出 reliability + closure + weighting + sampling 的大系统。
- **Constraints**: 首篇工作最多引入两个新的 trainable 组件；优先使用 1D/2D synthetic PDE 做 clean validation；需要保留 fuzzy 先验注入的可解释性。
- **Success condition**: 在 misspecified PDE 场景下，相比 PINN 和 black-box discrepancy correction，方法能更准确地区分 spatially varying coefficients 与 unknown closure/source term，并给出可解释的先验驱动补偿。

## Technical Gap

现有 PINN 文献已经分别处理了三个相关问题，但没有解决你的核心 bottleneck：

1. **标准 PINN / inverse PINN** 能估计未知参数，但默认主方程基本正确，因此容易把机理缺口错误吸收到参数中。
2. **model misspecification correction PINN** 能加一个 residual DNN 补偿未知物理，但该补偿通常是黑箱的，不会主动利用“局部规律、状态分区、专家经验”这类结构化先验。
3. **现有 FPINN** 更接近“数据模糊性/不确定性处理”，而不是“方程不准确时如何用 fuzzy prior 约束未知机理”。

因此，真正的缺口不是再做一个 fuzzy-enhanced PINN，而是：

> **如何用 fuzzy prior 把“哪些区域更可能是参数漂移，哪些区域更可能是闭合缺失”显式写进 PINN 的逆问题里。**

## Route Comparison

### Route A: Fuzzy Coefficient-Closure Separation

- **Core idea**: 用两个可解释分支分别建模 `a(x,t)` 和 `c(x,t,u,∇u)`，并用 fuzzy rules / Gaussian membership functions 指定二者的局部激活模式、平滑性和先验偏好。
- **Why it matches the problem**: 它直接瞄准了“参数漂移 vs 未知闭合项混叠”这个核心失败点。
- **Why it is small enough**: 只增加两个 trainable pieces，不需要再额外做 reliability field 或 fuzzy loss controller。
- **Novelty story**: 不是 generic discrepancy learning，而是 **prior-guided disentanglement**。
- **Main risk**: 审稿人会问 fuzzy 是否真的必要，还是 mixture-of-experts / plain residual head 也行。

### Route B: Full Hierarchical Fuzzy-PINN

- **Core idea**: 同时建模 reliability、coefficient field、closure field 和 loss coordination。
- **Why it is attractive**: 能一口气覆盖你最初列出的四个空白。
- **Why it is weak as the first paper**: 首篇会显得模块太多，审稿人很容易把贡献看成 engineering assembly；每个模块都会分流叙事焦点。
- **Novelty story**: 范式感更强，但更难在首稿中自证“每个模块都不可少”。
- **Main risk**: 很容易被打成 overbuilt system，没有一个 dominant technical claim。

## Chosen Route

### One-sentence problem statement

> **Can we inject fuzzy, rule-based prior knowledge into inverse PINNs to disentangle spatially varying coefficients from unknown closure terms when the governing PDE is misspecified?**

### One-sentence method thesis

> **We propose a fuzzy prior-guided dual-head PINN that separates coefficient drift from closure discrepancy, so prior knowledge enters as localized semantic constraints rather than being absorbed into a single black-box residual.**

### Why Route A is the better first paper

- 它紧贴真正 bottleneck，而不是把四个相关问题同时展开。
- 它的 novelty 更容易讲清楚：**不是 fuzzy for noise, 而是 fuzzy for prior-guided structural disentanglement**。
- 它更容易做 clean ablation：去掉 coefficient head、去掉 closure head、去掉 fuzzy prior，各自会发生什么，一眼可见。
- 它为后续扩展到 hierarchical framework 留足空间，但不会在第一篇就承担全部复杂度。

## Contribution Focus

- **Dominant contribution**: 首次将 fuzzy prior 作为结构化先验注入 misspecified inverse PINN，以显式分离参数场漂移与未知闭合项。
- **Optional supporting contribution**: 提出一组可复用的 fuzzy locality / sparsity / regime priors，用于约束 closure 学习。
- **Explicit non-contributions**: 不主打 uncertainty quantification；不主打通用 adaptive weighting；不主打主动采样或 domain decomposition。

## Proposed Method

### Complexity Budget

- **Frozen / reused backbone**: 标准 PINN state network 与自动微分 PDE residual 框架。
- **New trainable components**:
  - fuzzy coefficient head `a_phi(x,t[,u])`
  - fuzzy closure head `c_psi(x,t,u,∇u)`
- **Tempting additions intentionally not used**:
  - observation reliability field
  - fuzzy loss scheduler
  - active collocation sampling
  - type-2 fuzzy extension

### System Overview

1. 用主干网络预测状态场 `u_theta(x,t)`.
2. 用 fuzzy coefficient head 预测时空变化参数场 `a_phi`.
3. 用 fuzzy closure head 预测未知闭合/源项 `c_psi`.
4. 把已知 PDE 主干、`a_phi` 和 `c_psi` 组合成残差：

\[
\mathcal{F}(u_\theta; a_\phi, \theta_0) + c_\psi = 0
\]

5. 用 fuzzy rules 把先验注入两个地方：
   - 哪些状态/区域更可能表现为参数漂移；
   - 哪些状态/区域更可能需要 closure correction。

### Core Mechanism

- **Input / output**:
  - coefficient head 输入 `x,t` 或 `x,t,u_theta`，输出 `a_phi(x,t)`
  - closure head 输入 `x,t,u_theta,\nabla u_theta`，输出 `c_psi`
- **Fuzzy prior interface**:
  - Gaussian membership functions 对应不同物理 regime
  - rule base 定义局部先验，例如：
    - “高梯度区更可能出现 closure mismatch”
    - “参数场在该区域应平滑变化”
    - “某些状态区间更倾向由参数漂移解释而不是由 closure 解释”
- **Training signal / loss**:
  - data loss
  - PDE residual loss
  - coefficient smoothness / prior consistency loss
  - closure sparsity / locality loss
  - optional separation regularizer，抑制 `a_phi` 和 `c_psi` 互相替代
- **Why this is the main novelty**: 关键不是多了一个 residual head，而是 **fuzzy prior 决定 residual 应该以哪种物理语义被吸收**。

### Integration into the Base PINN

- base PINN 负责解场 `u`
- coefficient head 只负责已知方程中的模糊参数场
- closure head 只负责 backbone 未覆盖的机理缺口
- inference 时输出三类结果：
  - 状态解 `u`
  - 参数场 `a`
  - closure/discrepancy map `c`

这让模型不仅“拟合得更好”，还回答“误差来自哪里”。

### Training Plan

- **Stage 1**: 先训练 base PINN + coefficient head，不引入 closure head，获得参数漂移基线。
- **Stage 2**: 加入 closure head 和 fuzzy separation regularizer，学习 misspecification correction。
- **Stage 3**: 加强 prior consistency，做简洁 ablation。

联合训练可以作为补充，但不应成为主结果，因为首篇更需要可解释和可诊断的分阶段学习。

### Failure Modes and Diagnostics

- **Failure mode**: coefficient head 和 closure head 互相替代，无法分离。  
  **Diagnostic**: 监控两者的空间相关性和解释占比；加入更强 separation prior。

- **Failure mode**: fuzzy rules 只是换一种参数化，没有实质贡献。  
  **Diagnostic**: 与 non-fuzzy dual-head baseline 比较，证明在少数据和 misspecified PDE 下 fuzzy prior 更稳。

- **Failure mode**: closure head 变成万能黑箱。  
  **Diagnostic**: 加 locality / sparsity / smoothness 约束，并检查 closure 是否只在错误 PDE 区域激活。

## Minimal Validation

### Claim 1

- **Claim**: fuzzy prior-guided separation 能降低参数场与未知闭合项的混叠。
- **Experiment**: reaction-diffusion 或 advection-diffusion，设定空间变化系数 + 局部未知源项。
- **Baseline**: PINN、dual-head non-fuzzy PINN、black-box misspecification PINN。
- **Decisive metric**: parameter field error + closure recovery error。
- **Expected outcome**: 我们的方法在两个误差上同时更低，而不是只改善状态解。

### Claim 2

- **Claim**: 在 misspecified PDE 下，fuzzy prior 注入比 plain residual correction 更可解释、更稳定。
- **Experiment**: 改变 misspecification 强度和观测稀疏度。
- **Baseline**: black-box discrepancy correction PINN。
- **Decisive metric**: state error、OOD region error、closure localization quality。
- **Expected outcome**: misspecification 越强，plain correction 越容易错误吸收，而 fuzzy prior-guided separation 更稳。

### Simplification Check

- **Question**: 是否真的需要两个头，而不是一个 closure head 就够？
- **Experiment**: 去掉 coefficient head，只保留 closure head。
- **Expected outcome**: 单 closure head 可以拟合状态，但参数解释明显变差。

## Top Reviewer Objections to Preempt

1. **“这不是 fuzzy 版 mixture-of-experts 吗？”**  
   需要证明 fuzzy rule 提供的是物理先验接口，而不是普通 gating。

2. **“为什么必须分 coefficient 和 closure，两者是否可辨识？”**  
   需要专门设计 synthetic benchmark，使真值中二者同时存在且可单独评估。

3. **“你的提升是否只来自多加了一个 head？”**  
   需要 non-fuzzy dual-head baseline，排除容量效应。

4. **“如果 fuzzy rules 写错了怎么办？”**  
   需要展示弱先验、部分错误先验和无先验时的方法退化行为。

5. **“为什么不直接做 Bayesian / ensemble uncertainty？”**  
   需要明确区分：你的目标不是 posterior uncertainty，而是 prior-guided structural correction under model misspecification。

## Paper Positioning

最稳的定位不是：

> “We build a fuzzy PINN to handle uncertain physical data.”

而是：

> “We use fuzzy prior knowledge to tell a misspecified inverse PINN how to attribute residual error: to drifting coefficients, or to missing physics.”

这句话才真正抓住你的论文核心。

## Recommended Title Directions

- **Fuzzy Prior-Guided Physics-Informed Neural Networks for Misspecified PDEs**
- **Disentangling Coefficient Drift and Missing Physics in PINNs with Fuzzy Priors**
- **Fuzzy Rule-Guided Structural Correction of Misspecified Physics-Informed Neural Networks**
