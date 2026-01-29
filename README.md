# Optimal Harvest in Stochastic Population Dynamics
## Theoretical Predictions vs. Empirical Risk Assessment in Fishery Management

---

## 📋 Project Overview

This project investigates the **critical gap between theory and practice** in sustainable fishery management. It demonstrates that theoretical optimal harvest policies from deterministic models can operate dangerously close to bifurcation points where collapse risk increases sharply due to environmental variability.

### Key Insight
Environmental noise creates a **stochastic bifurcation phenomenon**: an upper effort threshold beyond which population collapse risk transitions from ~10% to ~90%. The "textbook optimal" effort level operates precisely at this danger zone, while a safe alternative achieves 99.9% of theoretical profit with <10% collapse risk.

---

## 🎯 Project Goals & Objectives

### Primary Goal
Develop a quantitative framework for balancing profit maximization with population sustainability in stochastic environments.

### Main Objectives
1. **Identify the bifurcation point** where stochastic effects dominate deterministic predictions
2. **Quantify the risk-profit tradeoff** across different management strategies
3. **Propose adaptive management protocols** that provide insurance against collapse
4. **Demonstrate methodology** applicable to diverse fishery systems

---

## 🔍 How to Explore the Project

### 1. **Full Detailed Report** 
📄 [`Report_fishery_stochastic_dynamics/REPORT_Stochastic_Fishery_Dynamics.tex`](Report_fishery_stochastic_dynamics/REPORT_Stochastic_Fishery_Dynamics.tex)

**Contains:**
- Complete mathematical theory (stochastic differential equations)
- Detailed experiment protocols (5 comprehensive simulation studies)
- Full results with statistical analysis
- Literature review and biological justification
- Parameter sensitivity analysis

**Best for:** Understanding the complete methodology and mathematical foundations

---

### 2. **30-Minute Presentation**
📊 [`presentation_beamer.pdf`](presentation_beamer.pdf)

**Contains:**
- Executive summary of theory and findings
- 4 embedded visualizations from simulation outputs
- Key results with profit-risk tradeoff analysis
- Management recommendations
- Policy implications for regulators, operators, and scientists

**Best for:** Getting the key insights quickly; presenting findings to stakeholders

---

### 3. **Interactive Jupyter Notebook**
📓 [`simulation.ipynb`](simulation.ipynb)

**Contains:**
- Fully reproducible simulation code
- Interactive exploration of different effort levels
- Monte Carlo ensemble simulations (10,000 trajectories)
- Real-time visualization of stochastic dynamics
- Parameterizable model for experimenting with different scenarios

**Best for:** Understanding the code, running simulations yourself, exploring "what-if" scenarios

---

## 📁 Project Structure

```
population-dynamics/
├── README.md                           ← You are here
├── simulation.ipynb                    ← Interactive simulations (Jupyter)
├── presentation_beamer.pdf             ← 30-minute presentation (28 pages)
│
├── Report_fishery_stochastic_dynamics/
│   └── REPORT_Stochastic_Fishery_Dynamics.tex    ← Full technical report (LaTeX)
│
├── plots/                              ← Visualization outputs
│   ├── fig1_population_dynamics.png    ← 10,000 trajectories comparison
│   ├── fig2_fishery_scenarios.png      ← Strategy comparison (constant effort vs quota)
│   └── fig3_comprehensive_analysis.png ← Bifurcation & optimal harvest analysis
│
└── presentation/
    └── presentation_beamer.tex         ← LaTeX source (Beamer)
```

---

## 🚀 Quick Start: Three Pathways

### Path 1: "Just Give Me the Summary" (15 minutes)
1. Read this README
2. Open [`presentation_beamer.pdf`](presentation_beamer.pdf)
3. Focus on slides 13-18 (Results) for key findings

### Path 2: "I Want Interactive Exploration" (1-2 hours)
1. Open [`simulation.ipynb`](simulation.ipynb) in Jupyter
2. Run the cells to see simulations in action
3. Modify parameters to test different fishery scenarios
4. Generate your own visualizations

### Path 3: "I Need Complete Understanding" (4-6 hours)
1. Start with the presentation (30 min) for context
2. Read sections 1-2 of [`REPORT_Stochastic_Fishery_Dynamics.tex`](Report_fishery_stochastic_dynamics/REPORT_Stochastic_Fishery_Dynamics.tex) (1 hour)
3. Work through [`simulation.ipynb`](simulation.ipynb) with report open (2-3 hours)
4. Study full report including mathematical proofs and sensitivity analysis (1-2 hours)

---

## 🔑 Key Concepts

| Concept | Meaning | Why It Matters |
|---------|---------|----------------|
| **Stochastic Bifurcation** | Sudden phase transition in collapse risk due to noise | Explains why "optimal" policies fail in practice |
| **Safe Optimal Effort** | Effort level that balances profit and sustainability | Provides actionable policy recommendation |
| **Risk-Profit Tradeoff** | Relationship between harvest intensity and collapse risk | Quantifies cost of insurance against collapse |
| **Adaptive Management** | Dynamic strategy adjusting effort based on stock monitoring | Eliminates extinction risk entirely |

---

## 📚 Theoretical Foundation

Based on: **Braumann (2019), Sections 12.3 & 12.4**
- Stochastic Logistic Model: $dX_t = (r X_t - E X_t) dt + \sigma X_t dW_t$
- Gompertz Model comparison
- Environmental noise parameterization
- Monte Carlo simulation methodology

---

## 💡 Practical Applications

This framework applies to:
- **Fishery management** (primary application)
- **Wildlife population management**
- **Forest harvesting policies**
- **Water resource management**
- **Any renewable resource** subject to environmental variability

---


*Last updated: January 2026*
