# IMPLEMENTATION PLAN: Incorporate Review Suggestions
## Comprehensive Task Breakdown for Report Revision

**Project Goal:** Incorporate all suggestions from REPORT_review.txt and REPORT_review_2.txt into the simulation, analysis, and scientific report. Create annotation file tracking all changes.

**Output Files:**
- Updated `simulation.ipynb` with all new experiments and analyses
- New plots (fig4, fig5, sensitivity analysis figures)
- Updated `REPORT_Stochastic_Fishery_Dynamics.tex` with revised content
- New file: `IMPLEMENTATION_NOTES.md` documenting all changes

---

## PHASE 1: PLANNING & ANALYSIS (Task 1-2)
### Task 1: Audit Both Review Files
**Objective:** Extract all review suggestions and categorize by type
**Inputs:** REPORT_review.txt, REPORT_review_2.txt
**Outputs:** `REVIEW_AUDIT.txt` with categorized suggestions
**Priority:** CRITICAL (foundational for all subsequent tasks)
**Context Needed:**
- Both review files contain overlapping and complementary critiques
- Some suggestions are direct (remove text), others are methodological (redo experiments)
- Track which review(s) suggested each change

**Subtasks:**
1. Extract all suggestions from REPORT_review.txt by section
2. Extract all suggestions from REPORT_review_2.txt by section  
3. Categorize into: (a) Literature/Citations, (b) Experimental Design, (c) Methodology, (d) Results/Interpretation, (e) Writing/Presentation
4. Identify dependencies (e.g., Experiment 3 redesign must happen before Experiment 4 rerun)
5. Identify conflicts (e.g., some suggestions contradict—document)

---

### Task 2: Identify Required Code & Computational Work
**Objective:** List all new simulations, plots, analyses needed
**Outputs:** `SIMULATION_REQUIREMENTS.txt` with detailed specs
**Priority:** CRITICAL
**Context Needed:**
- Experiment 3: Either REMOVE or EXTEND to full E ∈ {50-300} with n=200
- Experiment 4: Increase precision at E=280-295 zone, add explicit E=150 sampling
- Experiment 5: Run multiple adaptive strategies to find optimal thresholds
- New: Sensitivity analysis (vary r, σ, K parameters)
- New: Observation noise experiments
- New: Gompertz bifurcation comparison
- New: Explicit collapse_risk vs E curve with error bars
- New: Pareto frontier visualization
- New: Comparison of model predictions to see which is "better"

**Subtasks:**
1. Specify Experiment 1 replacement (stochastic vs deterministic)
2. Specify Experiment 2 extension (1000 → 5000 days)
3. Specify Experiment 3 redesign or removal
4. Specify Experiment 4 enhancements (sampling strategy, E=150 precision)
5. Specify Experiment 5 optimization (parameter sweep for adaptive thresholds)
6. Specify new sensitivity analysis experiments (3-5 parameter variations)
7. Specify new diagnostic plots needed

---

## PHASE 2: SIMULATION ENHANCEMENT (Tasks 3-9)
### Task 3: Update simulation.ipynb - Setup & Helper Functions
**Objective:** Modernize notebook structure, add helper functions for new analyses
**Inputs:** Current simulation.ipynb, SIMULATION_REQUIREMENTS.txt
**Outputs:** Modified simulation.ipynb with new functions
**Priority:** HIGH (enables all subsequent experiments)
**Context Needed:**
- Keep existing code, add new sections
- Add docstrings and comments explaining changes
- Version control: mark all additions with "# [UPDATED]" comment
- Sample sizes: increase to n=200 for bifurcation analysis, n=100-200 for adaptive

**Changes:**
1. Add function: `plot_collapse_risk_curve()` - plot risk vs effort with error bars
2. Add function: `compute_confidence_intervals()` - compute 95% CI on collapse risk
3. Add function: `fit_sigmoidal_collapse_risk()` - fit logistic curve to risk data
4. Add function: `sensitivity_analysis()` - vary parameters systematically
5. Add parameter: `allow_observation_noise` - flag to enable stock assessment error
6. Add parameter: `adaptive_thresholds` - dictionary for optimal threshold search
7. Add tracking: `results_metadata` dict storing all parameter values for reproducibility

---

### Task 4: Redesign Experiment 1 (Population Dynamics)
**Objective:** Replace pure multi-trajectory analysis with stochastic vs deterministic comparison
**Inputs:** Current Experiment 1 code, review suggestions
**Outputs:** Modified Experiment 1 in simulation.ipynb, new fig1_revised.png
**Priority:** HIGH
**Context Needed:**
- OLD: 10,000 trajectories of logistic & Gompertz, show IQR bands
- NEW: Compare deterministic solution vs stochastic ensemble at multiple effort levels
- Focus: demonstrate noise effects on population stability
- Show: how bifurcation emerges from noise, not just convergence bands

**Changes:**
1. Remove: Pure multi-trajectory ensemble (move to appendix if kept)
2. Add: Deterministic solver function (Runge-Kutta 4th order)
3. Add: Side-by-side plots of deterministic vs stochastic at E=50, E=150, E=250
4. Add: Quantify "noise absorption" vs "noise amplification" regimes
5. Output: fig1_revised_stochastic_deterministic.png (3 panels)

---

### Task 5: Extend Experiment 2 (Fishery Scenarios)
**Objective:** Increase time horizon to 5000 days, clarify effort trajectory
**Inputs:** Current Experiment 2 code, review critique of Figure 2
**Outputs:** Modified Experiment 2, new fig2_extended.png, clarified findings
**Priority:** HIGH
**Context Needed:**
- Issue: Original Figure 2 shows "increasing effort required" contradicting "stable effort" narrative
- Solution: Extend to 5000 days, use Figure 3.e population dynamics as visual evidence
- Fix: Use ACTUAL numbers from simulation to report effort trajectory

**Changes:**
1. Extend simulation horizon: 1000 → 5000 days
2. Add subplot showing effort required vs time (explain why it changes/doesn't)
3. Resolve contradiction: "Does effort increase or stay constant?"
4. Report: Mean ± SD effort over time periods
5. Output: fig2_extended_5000days.png with corrected narrative

---

### Task 6: Redesign Experiment 3 (Exploitation Sensitivity)
**Objective:** Extend to full effort range E ∈ {50, 100, 150, 200, 250, 280, 285, 290, 295, 300}, n=200 per level
**Inputs:** Current Experiment 3 code (limited range), review critique
**Outputs:** Modified Experiment 3 with complete bifurcation characterization
**Priority:** CRITICAL (core contribution)
**Context Needed:**
- OLD: E ∈ {2-25} with n=50 (vacuous—only safe region)
- NEW: E ∈ {50-300} with n=200 minimum (captures full bifurcation)
- Emphasis: Fine resolution at E=280-295 (bifurcation zone)
- Output: Explicit collapse_risk vs E curve with 95% CI bands

**Changes:**
1. Expand effort levels to 20+ values spanning {50, 100, 150, ..., 300}
2. Increase sample size: n=50 → n=200
3. Adaptive spacing: coarser at extremes, fine near bifurcation
4. Add error bar computation: 95% CI on collapse_risk at each E
5. Fit sigmoidal model: P(E) = 1/(1 + exp(-(E-E_50)/w))
6. Report: E_10%, E_50%, E_90% with confidence intervals
7. Output: fig3_bifurcation_with_confidence.png (explicit risk curve)

---

### Task 7: Enhance Experiment 4 (Theory vs Empirical)
**Objective:** Add explicit E=150 sampling, fix Figure 3.b, verify findings
**Inputs:** Current Experiment 4 code, review critique
**Outputs:** Modified Experiment 4, improved Figure 3
**Priority:** CRITICAL
**Context Needed:**
- Issue: E=150 (theoretical optimum) was interpolated, not simulated
- Solution: Run n=200 trajectories at E=145, 150, 155 to precisely characterize
- Verify: Findings 4.1-4.3 match visual data in Figure 3.b
- Clarify: How was E_safe=105.56 computed? (linear interpolation? fitting?)

**Changes:**
1. Add focused sampling: E ∈ {145, 150, 155} with n=200 each
2. Verify collapse_risk at E=150 matches text claim ("5-15%")
3. Check Figure 3.b shows gradual increase in E=105-270 range (currently shows jump)
4. Fix: Make figure match text or correct text to match figure
5. Specify: E_safe computation method (interpolate when risk crosses 10%?)
6. Output: Corrected Figure 3 with verification annotations

---

### Task 8: Optimize Experiment 5 (Adaptive Management)
**Objective:** Systematic parameter search for optimal adaptive thresholds, increase n to 200
**Inputs:** Current Experiment 5 code (fixed thresholds, n=20), review suggestions
**Outputs:** Modified Experiment 5 with optimization, n=200 simulations
**Priority:** HIGH
**Context Needed:**
- OLD: Fixed thresholds (crash at X<5000, recover at X>8000) with n=20
- Review suggests: "experiment with different thresholds to maximize long-run profit"
- Solution: Grid search over (crash_threshold, recovery_threshold, E_high, E_low)
- Constraint: Use equilibrium analysis as guide for thresholds

**Changes:**
1. Add function: `optimize_adaptive_thresholds()` - grid search over parameter space
2. Parameter space: crash ∈ {3000, 5000, 7000}, recover ∈ {7000, 10000, 12000}, 
                    E_high ∈ {100, 150, 200}, E_low ∈ {50, 75, 100}
3. Run each configuration: n=200 simulations, 1000-day horizon
4. Objective: Maximize mean profit subject to collapse_risk < 5%
5. Output: Optimal parameters + comparison table
6. Also run: n=200 for best adaptive strategy vs fixed E=105.56 baseline

---

### Task 9: Add New Experiments (Sensitivity, Observation Noise, Gompertz)
**Objective:** Implement sensitivity analysis and robustness checks
**Inputs:** Existing simulation code, review requirements
**Outputs:** New experiment sections in simulation.ipynb, new plots (fig5, fig6, fig7)
**Priority:** MEDIUM-HIGH
**Context Needed:**
- Sensitivity: How do bifurcation thresholds change with r, σ, K?
- Observation noise: What if stock assessment has ±30% error?
- Gompertz comparison: Does bifurcation occur at different E_bifurcation for Gompertz?
- Multi-parameter heatmaps showing robustness of recommendations

**Changes - Experiment 6 (Sensitivity):**
1. Vary r: {0.2, 0.3, 0.4, 0.5} while keeping K, σ fixed
2. Vary σ: {0.10, 0.15, 0.20, 0.25} while keeping r, K fixed
3. Vary K: {15000, 20000, 25000} while keeping r, σ fixed
4. For each configuration: Rerun Experiment 3 with subset of E values
5. Output: 3 heatmaps showing E_50% (bifurcation center) as function of (r,σ), (r,K), (σ,K)
6. Finding: Quantify how sensitive policy recommendations are to parameter uncertainty

**Changes - Experiment 7 (Observation Noise):**
1. Add observation noise: X_observed = X * (1 + ε), ε ~ N(0, σ_obs)
2. Test σ_obs ∈ {0%, 10%, 30%, 50%} (percent of stock)
3. Compute harvest based on observed stock: H = qE * X_observed
4. Rerun core experiments: Does noise in stock assessment change optimal effort?
5. Output: Findings on robustness to assessment error

**Changes - Experiment 8 (Gompertz Bifurcation):**
1. Rerun Experiment 3 with Gompertz model instead of logistic
2. Compare: E_50% (logistic) vs E_50% (Gompertz)
3. Determine: Which model is "better" for fish populations? (based on convergence, volatility)
4. Output: Side-by-side bifurcation curves (logistic vs Gompertz)
5. Finding: Clarify which model to emphasize in Results section

---

## PHASE 3: RESULTS ANALYSIS & VISUALIZATION (Tasks 10-11)

### Task 10: Generate Summary Statistics & Comparison Tables
**Objective:** Compute confidence intervals, comparison tables, parametric fits
**Inputs:** Updated simulation.ipynb outputs
**Outputs:** CSV files with results, tables for LaTeX inclusion
**Priority:** MEDIUM
**Context Needed:**
- Each key finding should have 95% confidence interval
- Comparison tables: Theory vs Empirical (update Table 1)
- Adaptive management: Optimal thresholds table (new)
- Sensitivity analysis: Parameter variation effects (new)

**Changes:**
1. Compute 95% CI on: E_10%, E_50%, E_90%, E_safe, optimal profit
2. Create `results_summary.csv` with all metrics ± CI
3. Create LaTeX table snippets for direct inclusion in report
4. Verify all numerical claims in report are backed by simulation results
5. Output: `RESULTS_VERIFICATION.txt` showing text claims vs actual data

---

### Task 11: Create New Diagnostic Plots
**Objective:** Generate all required new visualizations
**Inputs:** Simulation results
**Outputs:** New figures (fig4-fig8), all at publication quality (300 DPI)
**Priority:** HIGH
**Context Needed:**
- Collapse risk curve with explicit error bars and fitted sigmoidal
- 2D heatmap of profit vs effort colored by collapse risk (Pareto frontier)
- Sensitivity heatmaps (E_bifurcation vs parameter variations)
- Gompertz vs logistic bifurcation comparison
- Observation noise robustness check

**New Figures:**
1. fig4_collapse_risk_curve.png: Risk(E) with error bars, fitted curve, threshold markers
2. fig5_pareto_frontier.png: 2D contour plot of profit vs effort with risk zones
3. fig6_sensitivity_heatmaps.png: 3×1 grid showing bifurcation center across (r,σ), (r,K), (σ,K)
4. fig7_gompertz_comparison.png: Overlay of logistic vs Gompertz bifurcation curves
5. fig8_observation_noise.png: How stock assessment error affects optimal effort

---

## PHASE 4: REPORT REVISION (Tasks 12-16)

### Task 12: Update Abstract & Keywords
**Objective:** Revise to reflect new findings, add confidence intervals, clarify methodology
**Inputs:** Current abstract, updated results
**Outputs:** Revised abstract section
**Priority:** HIGH
**Context Needed:**
- Include: parameter uncertainty statement
- Include: confidence intervals on key thresholds
- Clarify: "E = 105.56 units" → "E ≈ 105.56 ± X units (95% CI)"
- Note if results change significantly

**Changes:**
1. Add CI notation to key findings
2. Add statement: "Results specific to parameter set r=0.3, K=20000, σ=0.15; robustness verified via sensitivity analysis"
3. Update if new experiments change conclusions
4. Keep numerical examples, add ± ranges

---

### Task 13: Revise Methods & Model Sections
**Objective:** Add literature citations, parameterize variables, move deterministic equilibrium
**Inputs:** Current sections 2.1, 2.2, critique points
**Outputs:** Updated Methods sections
**Priority:** HIGH
**Context Needed:**
- Section 2.1.2 (Gompertz): Add literature citations or remove model
- Section 2.2.4 (Economic): Parameterize I₀, add sensitivity justification
- Section 2.3: Move deterministic equilibrium from 2.2.3 to Results 4.1
- Use formulas for findings, numbers only as examples

**Changes:**
1. Add 5-10 literature references for Gompertz/logistic in fisheries
2. Replace fixed -50000 with parameter I₀ (initial investment)
3. Add sensitivity analysis section justifying parameter choices
4. Move equilibrium derivation to Results section (connect to data)
5. Rewrite to emphasize mathematical form over specific values

---

### Task 14: Update Results Section
**Objective:** Incorporate new experiments, fix discrepancies, add confidence intervals
**Inputs:** Updated Experiments 1-8, new plots, verification results
**Outputs:** Revised Results sections
**Priority:** CRITICAL
**Context Needed:**
- Experiment 1 → stochastic vs deterministic (much shorter)
- Experiment 2 → extended 5000 days, resolved effort trajectory issue
- Experiment 3 → either remove or present full bifurcation (currently included as "Exploitation Sensitivity")
- Experiment 4 → add E=150 precision sampling, verify text vs figure
- Experiment 5 → report optimal adaptive thresholds
- NEW: Add Experiments 6-8 (sensitivity, noise, Gompertz comparison)
- ALL: Add 95% CI on thresholds and key findings

**Changes:**
1. Rewrite Experiment 1 results (much shorter)
2. Rewrite Experiment 2 results (longer horizon, clarify dynamics)
3. Expand Experiment 3 results (full bifurcation analysis)
4. Fix Experiment 4 figure/text discrepancy
5. Rewrite Experiment 5 with optimized thresholds
6. Add new subsections for Experiments 6-8
7. ALL findings: Report mean ± 95% CI (not point estimates)

---

### Task 15: Revise Theoretical Contributions Section
**Objective:** Use formulas with variables, replace specific numbers with parameter studies
**Inputs:** Current section 4.5, sensitivity analysis results
**Outputs:** Revised theoretical section
**Priority:** MEDIUM
**Context Needed:**
- Formula for collapse risk: Replace specific numbers with parameters
- 90% catch problem: Use realistic extraction rates from simulations
- Explain why bifurcation is "invisible in deterministic theory"
- Connect to broader literature on critical transitions

**Changes:**
1. Rewrite collapse risk formula with parameters instead of fixed thresholds
2. Update 90% catch example to use simulated extraction rates at bifurcation
3. Add brief literature connection to noise-induced bifurcations, tipping points
4. Move specific numerical examples to separate "Example Calculations" subsection

---

### Task 16: Revise Conclusions & Practical Implications
**Objective:** Add caveats, confidence intervals, implementation challenges
**Inputs:** Updated results, sensitivity analysis findings
**Outputs:** Revised Conclusions and Practical Implications sections
**Priority:** MEDIUM
**Context Needed:**
- Add statement: "Recommendations are specific to our assumed parameters; 
  bifurcation threshold varies with r, σ, K (see sensitivity analysis)"
- Add implementation section: How to estimate r, K, σ in practice?
- Add stakeholder communication considerations
- Add policy robustness under parameter uncertainty

**Changes:**
1. Revise Key Findings: Add CI notation
2. Add new subsection: "Parameter Uncertainty & Policy Robustness"
3. Add new subsection: "Implementation Challenges"
4. Discuss compliance, monitoring costs
5. Remove phrase: "We thank the computational environment (Python/NumPy/Jupyter)..."
6. Keep trigger system table, add robustness caveat

---

## PHASE 5: DOCUMENTATION & VERIFICATION (Tasks 17-18)

### Task 17: Create IMPLEMENTATION_NOTES.md Annotation File
**Objective:** Document all changes made, linking review suggestions to code/report updates
**Inputs:** All previous tasks, original review files
**Outputs:** IMPLEMENTATION_NOTES.md file
**Priority:** HIGH (final deliverable)
**Context Needed:**
- Track every suggestion from both reviews
- For each: (a) Review source, (b) Code change, (c) New plot, (d) Report section update
- Provide reproducibility: notebook cell locations, figure filenames
- Include: Links to GitHub repo

**Structure:**
```
## Review Suggestion Tracking

### REPORT_review.txt Suggestions:

#### Suggestion 1.1: Abstract needs updating
- Status: [COMPLETED / IN PROGRESS / DEFERRED]
- Code changes: Section X.X in simulation.ipynb, cells Y-Z
- New plots: fig4_example.png
- Report changes: Lines 25-35 in REPORT_Stochastic_Fishery_Dynamics.tex
- Notes: [Explanation of implementation]
- GitHub link: [Commit reference if applicable]

[Repeat for all suggestions...]
```

**Changes:**
1. Create markdown file with structured table
2. List all 30+ review suggestions (from both files)
3. For each: status, code location, outputs, explanation
4. Include section summaries
5. Add verification checklist: "All suggestions addressed? Y/N"

---

### Task 18: Final Verification & Quality Check
**Objective:** Verify all changes implemented correctly, no regressions, consistency check
**Inputs:** Updated simulation.ipynb, revised report, IMPLEMENTATION_NOTES.md
**Outputs:** VERIFICATION_CHECKLIST.txt, final PDF report
**Priority:** CRITICAL
**Context Needed:**
- Regression testing: Do old results still reproduce?
- Consistency: Do all numerical claims in report match simulation?
- Figure quality: All at 300 DPI? Labeled correctly?
- Code: Reproducible? Random seeds documented?
- Citations: All literature references included?

**Checklist Items:**
1. ✓ All 30+ review suggestions addressed (document in IMPLEMENTATION_NOTES.md)
2. ✓ All new experiments run and produce expected outputs
3. ✓ All figures at 300 DPI, properly labeled, cited in text
4. ✓ All numerical results have 95% CI or uncertainty bounds
5. ✓ All code changes documented with comments
6. ✓ Reproducibility: Random seed specified, parameters listed
7. ✓ Report text matches simulation data (RESULTS_VERIFICATION.txt confirms)
8. ✓ No regressions: Old results (Fig 1-3) still valid/updated correctly
9. ✓ Bibliography: All citations present and formatted correctly
10. ✓ Acknowledgments: Removed Python/NumPy thank-you, added appropriate credits

---

## EXECUTION ORDER & DEPENDENCIES

**Sequential (must do in order):**
- Task 1 → Task 2 (plan depends on audit)
- Task 2 → Tasks 3-9 (implementation specs needed first)
- Tasks 3-9 → Tasks 10-11 (simulations must complete before analysis)
- Tasks 10-11 → Tasks 12-16 (results needed before report revision)
- Tasks 12-16 → Task 17 (all changes must be complete to document)
- Task 17 → Task 18 (documentation needed before final verification)

**Parallel (can do simultaneously after prerequisite):**
- Tasks 3-9: All simulation updates can happen in parallel after Task 2
- Tasks 12-16: Report sections can be revised independently after results ready

---

## DELIVERABLES SUMMARY

**Final Outputs:**
1. ✓ Updated `simulation.ipynb` (Experiments 1-8, ~500-1000 lines new code)
2. ✓ New figures: fig4, fig5, fig6, fig7, fig8 (5 new plots)
3. ✓ Updated `REPORT_Stochastic_Fishery_Dynamics.tex` (~750-850 lines, revised structure)
4. ✓ `IMPLEMENTATION_NOTES.md` (annotation file tracking all changes)
5. ✓ `REVIEW_AUDIT.txt` (categorized suggestions)
6. ✓ `SIMULATION_REQUIREMENTS.txt` (detailed experiment specs)
7. ✓ `RESULTS_VERIFICATION.txt` (confirms text matches data)
8. ✓ Updated PDF report
9. ✓ Git commit with all changes

**Files Modified:**
- simulation.ipynb (major expansion)
- REPORT_Stochastic_Fishery_Dynamics.tex (revisions + new content)

**Files Created:**
- IMPLEMENTATION_NOTES.md
- REVIEW_AUDIT.txt
- SIMULATION_REQUIREMENTS.txt
- RESULTS_VERIFICATION.txt
- figs/fig4-fig8 (5 new plots)

**Repository:**
- All changes committed to: https://github.com/andrei-iusan/logistic-gompertz-population-dynamics-fishery.git
- Include link in report's acknowledgments section

---

## ESTIMATED EFFORT

**Tasks 1-2 (Planning):** ~1-2 hours
**Tasks 3-9 (Simulations):** ~6-8 hours (simulations + code writing)
**Tasks 10-11 (Analysis/Plots):** ~2-3 hours
**Tasks 12-16 (Report Revision):** ~4-6 hours
**Tasks 17-18 (Documentation/Verification):** ~2-3 hours

**Total Estimated:** ~15-23 hours of development

---

## SUCCESS CRITERIA

1. All 30+ review suggestions have documented implementation
2. Confidence intervals on all key findings
3. Sensitivity analysis demonstrates robustness of policy recommendations
4. No regressions in core findings (bifurcation still identified)
5. All figures match text claims (verification checklist passes)
6. Reproducibility: New researchers can regenerate results from notebook
7. Report quality: Professional, publication-ready for mid-tier journal
8. Git history: Clear commit messages documenting each major change

