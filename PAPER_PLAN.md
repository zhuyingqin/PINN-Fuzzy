# Paper Plan

**Title**: Fuzzy Prior-Guided PINNs for Misspecified PDEs  
**Venue**: ICLR  
**Type**: Method  
**Date**: 2026-03-26  
**Page budget**: 9 pages (main body to Conclusion end, excluding references & appendix)  
**Section count**: 7

## Inputs Used

- [IDEA_REPORT.md](/Users/zhuyingqin/New/IDEA_REPORT.md)
- [FINAL_PROPOSAL.md](/Users/zhuyingqin/New/refine-logs/FINAL_PROPOSAL.md)
- [LOCAL_BASELINE_LIBRARY.md](/Users/zhuyingqin/New/refine-logs/LOCAL_BASELINE_LIBRARY.md)
- [1-s2.0-S0021999118307125-main.pdf](/Users/zhuyingqin/New/1-s2.0-S0021999118307125-main.pdf)

## Claims-Evidence Matrix

| Claim | Evidence | Status | Section |
|-------|----------|--------|---------|
| Standard inverse PINNs confound coefficient drift and missing physics on synthetic misspecified inverse PDEs with smooth coefficient variation and additive local closure mismatch | Problem analysis in [FINAL_PROPOSAL.md](/Users/zhuyingqin/New/refine-logs/FINAL_PROPOSAL.md); anchor benchmark to be constructed with known `a(x,t)` and `c(x,t,...)` | Supported by framing, needs direct experiment | §1, §3, §5 |
| A fuzzy prior-guided dual-head PINN improves attribution of mismatch to coefficient drift versus closure correction | Main anchor benchmark comparing PINN, black-box correction PINN, and non-fuzzy dual-head PINN | Needs experiment | §1, §4, §5 |
| Better attribution yields better state recovery and parameter-field estimation | Same anchor benchmark plus one secondary transfer benchmark | Needs experiment | §5 |
| The gain comes from the prior mechanism, not just extra capacity | Necessity ablation: fuzzy dual-head versus non-fuzzy dual-head with matched architecture and parameter count | Needs experiment | §5, §6 |

## Suggested Working Title Variants

1. **Fuzzy Prior-Guided Physics-Informed Neural Networks for Misspecified PDEs**
2. **Disentangling Coefficient Drift and Missing Physics in PINNs with Fuzzy Priors**
3. **Fuzzy Rule-Guided Structural Correction of Misspecified Physics-Informed Neural Networks**

Preferred title: **Disentangling Coefficient Drift and Missing Physics in PINNs with Fuzzy Priors**

## Paper Type and Structure

This should be written as a **method paper with diagnostic flavor**, not as an uncertainty paper and not as a broad fuzzy-PINN framework paper. The first paper should be explicitly scoped to **synthetic inverse PDEs with smooth coefficient drift and additive local closure mismatch**.

### Page Allocation

- §1 Introduction: 1.5 pages
- §2 Related Work: 1.0 page
- §3 Problem Setup: 1.0 page
- §4 Method: 1.5 pages
- §5 Experiments: 2.5 pages
- §6 Analysis and Limitations: 1.0 page
- §7 Conclusion: 0.5 page

Total: **9.0 pages**

## Structure

### §0 Abstract

- **One-sentence problem**: Standard inverse PINNs assume the governing PDE is correct, so under misspecification they often absorb mechanism gaps into parameters or state error.
- **Approach**: We introduce a fuzzy prior-guided dual-head PINN that separates coefficient drift from unknown closure terms using rule-based local priors.
- **Key result**: The abstract should report one primary number for parameter-field recovery and one for state error under misspecified PDEs, both against PINN and black-box correction baselines.
- **Implication**: Fuzzy systems are not used for noise handling here; they act as interpretable prior interfaces for structural correction.
- **Estimated length**: 180-220 words
- **Self-contained check**: A reader should understand that the paper is about misspecified PDEs, not generic uncertainty or generic fuzzy modeling.

### §1 Introduction

- **Opening hook**: PINNs are powerful when the governing equation is trustworthy, but real inverse problems often face incomplete constitutive laws, missing source terms, and regime-dependent parameter drift.
- **Gap**: Existing inverse PINNs either over-trust the PDE or attach an unconstrained discrepancy network; neither offers a clean way to inject weak expert priors about where and how misspecification should manifest.
- **Key questions**:
  - When the PDE is misspecified, can we prevent residual error from being arbitrarily absorbed into coefficients?
  - Can fuzzy rule-based priors provide a structured interface for deciding whether mismatch should be attributed to coefficient drift or to missing physics?
- **Contributions**:
  1. Reformulate misspecified inverse PINN learning as an attribution problem between coefficient drift and closure mismatch.
  2. Propose a fuzzy prior-guided dual-head PINN that separates these two explanations under matched-capacity controls.
  3. Show on controlled synthetic inverse PDEs that improved attribution leads to better state and parameter recovery.
- **Hero figure**: One panel showing misspecified PDE residual being incorrectly absorbed by vanilla PINN versus being separated into `a(x,t)` and `c(x,t,u,∇u)` by the proposed method; a second panel showing quantitative gains on one benchmark.
- **Estimated length**: 1.5 pages
- **Key citations**:
  - Raissi et al., JCP 2019
  - Yang et al., JCP 2021
  - Correcting model misspecification in PINNs, JCP 2024
  - Wu et al., Neural Networks 2025

### §2 Related Work

- **Subtopics**:
  - Classical PINNs and inverse PINNs
  - PINNs for uncertainty and noisy data
  - PINNs under model misspecification / discrepancy learning
  - Fuzzy neural systems and fuzzy physics-informed models
- **Positioning**:
  - Relative to PINN 2019: we relax the hidden assumption that the governing equation is complete.
  - Relative to B-PINNs: we target structural attribution, not posterior uncertainty.
  - Relative to misspecification-correction PINNs: we replace black-box correction with prior-guided separation.
  - Relative to existing FPINNs: we use fuzzy logic as a prior interface, not as a data ambiguity smoother.
- **Minimum length**: 1 full page
- **Must NOT be just a list**: Each paragraph should end with a positioning sentence that narrows to the paper's exact novelty.

### §3 Problem Setup

- **Notation**:
  - `u(x,t)`: latent state
  - `a(x,t)` or `a(x,t,u)`: spatially varying coefficient field
  - `c(x,t,u,∇u)`: closure / discrepancy term
  - `F_base`: incomplete or misspecified PDE operator
- **Problem formulation**:
  - Observations are sparse and noisy samples of the state.
  - The base PDE is structurally incomplete.
  - Goal is to jointly recover `u`, coefficient drift, and missing-physics correction without entangling them.
- **Formal setup**:
  - Base residual: `F_base(u; a, θ0) = 0`
  - Proposed corrected residual: `F_base(u; a_phi, θ0) + c_psi = 0`
- **Core identifiability narrative**:
  - Without structural priors, `a_phi` and `c_psi` are interchangeable explanations.
  - The paper therefore imposes fuzzy locality, sparsity, and regime priors to reduce ambiguity.
- **Scope sentence to repeat**:
  - In this first paper, we study synthetic inverse PDEs where misspecification arises from smooth coefficient drift plus additive local closure mismatch.
- **Formal statements**:
  - No theorem is required for the first version.
  - Add one proposition-level statement if later experiments reveal a clean identifiability condition under simplified assumptions.
- **Estimated length**: 1.0 page

### §4 Method

- **Method description**:
  - State network predicts `u_theta`.
  - Fuzzy coefficient head predicts `a_phi`.
  - Fuzzy closure head predicts `c_psi`.
  - Gaussian membership functions define regime-dependent activation.
  - Fuzzy rules encode priors such as “high-gradient regions are more likely closure mismatch” and “coefficient field should vary smoothly within regime.”
- **System graph**:
  - Inputs: `(x,t)` and optional local state features.
  - Outputs: state, coefficient field, closure field.
  - Residual coupling: both heads contribute only through the corrected PDE residual.
- **Training recipe**:
  - Data loss
  - Boundary / initial loss
  - Corrected PDE residual loss
  - Coefficient smoothness loss
  - Closure sparsity / locality loss
  - Separation regularizer preventing mutual substitution
- **Inference path**:
  - Predict state field
  - Inspect coefficient and closure maps
  - Attribute mismatch spatially and by regime
- **Why the mechanism stays small**:
  - No reliability field
  - No adaptive fuzzy loss scheduler
  - No active sampling module
  - No type-2 fuzzy extension in the first paper
- **Estimated length**: 1.5 pages
- **Key figure inside method**: architecture / residual attribution diagram

### §5 Experiments

- **Experimental goal**: validate disentanglement, not just raw fit quality.
- **Anchor benchmark**:
  - Advection-diffusion with known smooth spatial coefficient field and known additive local source mismatch
  - This benchmark must be the source for Fig. 1, Table 1, and the dominant claim
- **Secondary benchmark**:
  - One additional PDE only, chosen between Burgers and reaction-diffusion, used as a narrow generalization check
- **Baselines**:
  - PINN 2019
  - Black-box misspecification correction PINN
  - Non-fuzzy dual-head PINN
- **Optional baseline**:
  - Deep FPINN only if faithful reimplementation is available; otherwise keep it out of the core results
- **Core metrics**:
  - Relative `L2` state error
  - Coefficient field error
  - Closure recovery error
  - Correction localization overlap / IoU
- **Mandatory experiment blocks**:
  1. Main comparison on the anchor misspecified PDE benchmark
  2. Disentanglement evaluation with known coefficient field and known closure support
  3. Necessity ablation: fuzzy dual-head versus non-fuzzy dual-head under matched architecture and capacity
- **Appendix-only experiments**:
  - wrong-prior stress test
  - full noise sweep
  - full sparsity sweep
  - extra PDE families beyond the secondary benchmark
- **Data source**: synthetic PDE solvers to be implemented; no existing results files yet
- **Estimated length**: 2.5 pages

### §6 Analysis and Limitations

- **Analysis topics**:
  - When does the coefficient head dominate and when does the closure head dominate?
  - Does fuzzy prior improve localization or simply regularize capacity under matched-capacity comparison?
  - How sensitive is the method to incorrect or weak rules? Move the full stress study to appendix if space is tight.
- **Needle-moving ablations**:
  - remove coefficient head
  - remove closure head
  - remove fuzzy prior
  - replace fuzzy prior with plain gating network
- **Limitations**:
  - Identifiability is not guaranteed in arbitrary misspecified PDEs
  - Current validation is synthetic and low-dimensional
  - Rule design still relies on user insight
- **Estimated length**: 1.0 page

### §7 Conclusion

- **Restatement**: This paper reframes fuzzy-PINN design from uncertainty smoothing to prior-guided structural correction under misspecified PDEs.
- **Limitations**: Emphasize synthetic scope and absence of a full theoretical identifiability guarantee.
- **Future work**:
  - extend to observation reliability and full hierarchical framework
  - scale to higher-dimensional real inverse problems
- **Estimated length**: 0.5 pages

## Figure Plan

| ID | Type | Description | Data Source | Priority |
|----|------|-------------|-------------|----------|
| Fig 1 | Hero + concept | Anchor benchmark: vanilla PINN absorbs residual error into parameters, black-box correction entangles semantics, ours separates coefficient drift and closure correction; include one quantitative inset | manual + anchor benchmark results | HIGH |
| Fig 2 | Architecture | State net, coefficient head, closure head, fuzzy membership/rule interface, and corrected residual path | manual | HIGH |
| Fig 3 | Heatmap / line comparison | Anchor benchmark: state prediction, true coefficient field, predicted coefficient field, true closure region, predicted closure region | anchor_results.json or equivalent | HIGH |
| Fig 4 | Bar / table hybrid | Main quantitative comparison on anchor benchmark plus one secondary benchmark | aggregated results | HIGH |
| Fig 5 | Ablation | Fuzzy dual-head versus non-fuzzy dual-head under matched capacity | ablation results | HIGH |
| Fig 6 | Stress test | Wrong-prior or sparse-data robustness curves | robustness results | MEDIUM |
| Table 1 | Main results table | Relative `L2`, coefficient error, closure error on anchor benchmark and one secondary benchmark | aggregated results | HIGH |
| Table 2 | Positioning table | PINN vs B-PINN vs misspecification correction vs FPINN vs ours by target problem and prior mechanism | manual | MEDIUM |

### Detailed Hero Figure Plan

- **Left panel**: schematic residual attribution comparison
  - Method A: vanilla PINN, single arrow from misspecified residual to parameter distortion
  - Method B: black-box correction PINN, single residual head with no semantic split
  - Method C: proposed method, two explicit paths: coefficient drift `a(x,t)` and missing physics `c(x,t,u,∇u)`
- **Right panel**: one representative benchmark
  - top row: true vs predicted coefficient field
  - middle row: true vs predicted closure support
  - bottom row: state solution slice and error
- **Visual message**: the paper is about attribution under misspecification, not only lower state error
- **Anchor benchmark choice**: advection-diffusion with smooth coefficient drift and additive local source mismatch
- **Draft caption**: “When the governing PDE is misspecified, vanilla inverse PINNs and black-box discrepancy models can fit observations while confounding coefficient drift with missing physics. Our fuzzy prior-guided dual-head PINN separates these sources of mismatch, improving both state recovery and mechanism attribution.”

## Citation Plan

- **§1 Introduction**
  - Raissi et al., 2019, JCP
  - Yang et al., 2021, JCP
  - Correcting model misspecification in PINNs, 2024, JCP
  - Wu et al., 2025, Neural Networks

- **§2 Related Work**
  - Raissi et al., 2019, JCP
  - Yang et al., 2021, JCP
  - Xiang et al., 2022, Neurocomputing
  - Li and Feng, 2022, Entropy
  - wbPINN, 2025, Applied Soft Computing
  - Fuzzy PDE-constrained PINN, 2025, Automation in Construction [VERIFY title formatting]
  - Cross-attention fuzzy PINN, 2026, Neurocomputing [VERIFY final bibliographic fields]

- **§3 Problem Setup**
  - Raissi et al., 2019, JCP
  - Correcting model misspecification in PINNs, 2024, JCP

- **§4 Method**
  - Classic fuzzy rule / Gaussian membership references to be added from verified fuzzy systems literature [VERIFY]
  - Misspecification correction PINN, 2024, JCP

- **§5 Experiments**
  - PINN 2019 as vanilla baseline
  - Misspecification correction PINN 2024 as closest baseline
  - Non-fuzzy dual-head control as the necessity baseline
  - Deep fuzzy PINN 2025 as optional context baseline only if reimplementation is reliable

## Writing Notes

- Do not write the paper as “first fuzzy model for uncertainty in physical data.” That framing is weaker and easier to reject.
- Use “misspecified PDEs,” “structural correction,” “coefficient-closure disentanglement,” and “prior-guided attribution” as the repeated keywords.
- Narrow the concrete scope in the paper body to “synthetic inverse PDEs with smooth coefficient drift and additive local closure mismatch.”
- The first paragraph of the introduction should mention that PINNs are powerful precisely because they encode prior physics, then pivot to the harder case where that prior is imperfect.
- The method section should not introduce extra modules beyond the dual-head design unless experiments later prove they are necessary.

## Evidence Gaps to Fill Before Drafting Full Paper

- Main quantitative results do not exist yet.
- No verified implementation of the 2024 misspecification-correction baseline is in the workspace yet.
- No local bibliography file has been prepared for all cited baselines.
- Need the anchor benchmark generator that simultaneously contains smooth coefficient drift and additive local closure mismatch with ground truth for both.

## Reviewer Feedback

- **Scores**:
  - Logical flow: 8/10
  - Claim-evidence alignment: 6/10
  - Missing experiments risk: 8/10
  - Positioning strength: 8/10
  - Page-budget feasibility: 7/10
- **Applied fixes**:
  - reduced §5 to three mandatory experiment blocks
  - fixed one anchor benchmark for the dominant claim
  - froze the required baselines to `PINN`, `black-box correction PINN`, and `non-fuzzy dual-head PINN`
  - tightened contributions to one dominant claim plus one supporting claim
  - narrowed scope to synthetic inverse PDEs with smooth coefficient drift and additive local closure mismatch

## Next Steps

- [ ] Build `EXPERIMENT_PLAN.md` directly from §5
- [ ] Import core baseline papers into the local file library and verify bibliography entries
- [ ] Implement the anchor advection-diffusion benchmark first, then add one secondary benchmark only
- [ ] Run baseline PINN and non-fuzzy dual-head controls first
- [ ] `/paper-figure` to generate Figure 1 concept art and result plots
- [ ] `/paper-write` to draft LaTeX once experiments exist
