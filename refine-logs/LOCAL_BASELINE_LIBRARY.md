# Local Baseline Library Status

## Conclusion

当前本地文件库里，**没有一组足够完整、可直接作为你这篇工作实验基准的 PINN / FPINN / misspecified-PDE 论文集合**。

也就是说，如果你要求“以文件库的论文作为实验基准”，那么现在需要先把核心基准论文补进你的本地文献库；否则实验计划里虽然可以写这些 baseline，但它们并不属于你当前机器上的“文件库已有论文”。

## What I actually found locally

### Zotero

通过检索 `/Users/zhuyingqin/Zotero/zotero.sqlite` 中的题录，和你当前方向相关的本地条目非常少。能搜到的主要只有：

- `Physics-informed time-frequency fusion network with attention for noise-robust bearing fault diagnosis`

这篇是 physics-informed 方法，但**不是 PDE-solving PINN baseline**，不适合作为你这篇 paper 的核心实验对比。

### paper 目录

`/Users/zhuyingqin/paper` 当前主要是你自己的论文和审稿文件：

- [Zhang.pdf](/Users/zhuyingqin/paper/Zhang.pdf)
- [3.3.pdf](/Users/zhuyingqin/paper/3.3.pdf)
- [Tnnls.pdf](/Users/zhuyingqin/paper/Tnnls.pdf)

这些也不是可以直接作为你这条“misspecified PDE + PINN + fuzzy prior”路线的标准 baseline 论文库。

## Therefore: the right benchmark set for this project

如果要把实验基准严格建立在“文件库论文”上，建议先把下面这些论文导入 Zotero 或 `paper/` 目录，再把实验计划锁定为本地库驱动：

1. **PINNs 2019**
   - Raissi et al., *Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear PDEs*
   - 作用：`vanilla PINN` 主基线

2. **B-PINNs 2021**
   - Yang et al., *B-PINNs: Bayesian Physics-Informed Neural Networks for Forward and Inverse PDE Problems with Noisy Data*
   - 作用：`uncertainty-aware baseline`

3. **Misspecification Correction PINN 2024**
   - *Correcting model misspecification in physics-informed neural networks (PINNs)*
   - 作用：`closest non-fuzzy correction baseline`

4. **Deep Fuzzy PINNs 2025**
   - Wu et al., *Deep fuzzy physics-informed neural networks for forward and inverse PDE problems*
   - 作用：`closest fuzzy baseline`

5. **lbPINNs 2022**
   - *Self-adaptive loss balanced Physics-informed neural networks*
   - 作用：训练策略对比，不是主 scientific baseline

6. **Dynamic Weight PINNs 2022**
   - *Dynamic Weight Strategy of Physics-Informed Neural Networks for the 2D Navier-Stokes Equations*
   - 作用：loss weighting 对比

7. **wbPINN 2025**
   - *Weight balanced physics-informed neural networks for multi-objective learning*
   - 作用：最新多目标加权 baseline

## How these map to your paper

如果你按我前面建议，把首篇工作收缩成 **fuzzy prior-guided correction** 或 **fuzzy coefficient-closure separation**，那么最合理的本地基准分组是：

- **Core baselines**
  - PINN 2019
  - misspecification correction PINN 2024
  - deep fuzzy PINNs 2025

- **Support baselines**
  - B-PINNs 2021
  - lbPINNs 2022
  - Dynamic Weight PINNs 2022
  - wbPINN 2025

## Recommended next step

下一步不要直接写最终实验章节，而是先做一件很具体的事：

> 把上面 7 篇论文补进你的本地文件库，然后再把 `EXPERIMENT_PLAN.md` 写成“只引用本地文献库已有论文”的版本。

这样后面你说“以文件库的论文作为实验基准”才是严格成立的。
