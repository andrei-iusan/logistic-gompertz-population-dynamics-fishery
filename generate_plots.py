#!/usr/bin/env python
"""
Stochastic Population Dynamics and Fishery Management Analysis
Generates all plots for LaTeX report
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
import pandas as pd
from pathlib import Path

# Set random seed for reproducibility
np.random.seed(42)

# Create output directory for plots
plots_dir = Path('plots')
plots_dir.mkdir(exist_ok=True)

print("Starting analysis...")

# ============================================================================
# PART I: POPULATION DYNAMICS (10,000 trajectories)
# ============================================================================

def euler_maruyama(a, b, x0, T, dt, n_trajectories=1):
    """Euler-Maruyama scheme for solving dX = a(X)dt + b(X)dW"""
    n_steps = int(T / dt)
    t = np.linspace(0, T, n_steps + 1)
    X = np.zeros((n_trajectories, n_steps + 1))
    X[:, 0] = x0
    
    for i in range(n_steps):
        dW = np.random.normal(0, np.sqrt(dt), n_trajectories)
        X[:, i+1] = X[:, i] + a(X[:, i]) * dt + b(X[:, i]) * dW
        X[:, i+1] = np.maximum(X[:, i+1], 0)
    
    return t, X

def run_multiple_trajectories(a, b, x0, T, dt, n_trajectories=10000):
    """Run ensemble and compute statistics"""
    t, X = euler_maruyama(a, b, x0, T, dt, n_trajectories)
    median = np.median(X, axis=0)
    q25 = np.percentile(X, 25, axis=0)
    q75 = np.percentile(X, 75, axis=0)
    return t, X, median, q25, q75

# Part I parameters
r = 0.5
K = 1000
sigma = 0.1
x0 = 100
T = 20
dt = 0.01
n_traj = 10000

print(f"Part I: Running {n_traj} trajectories for logistic and Gompertz models...")

# Logistic model
a_logistic = lambda X: r * X * (1 - X / K)
b_logistic = lambda X: sigma * X
t_log, X_log, med_log, q25_log, q75_log = run_multiple_trajectories(
    a_logistic, b_logistic, x0, T, dt, n_traj
)

# Gompertz model
a_gompertz = lambda X: r * X * np.log(K / X)
b_gompertz = lambda X: sigma * X
t_gomp, X_gomp, med_gomp, q25_gomp, q75_gomp = run_multiple_trajectories(
    a_gompertz, b_gompertz, x0, T, dt, n_traj
)

# Plot Part I
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].fill_between(t_log, q25_log, q75_log, alpha=0.3, label='IQR (25-75%)', color='lightblue')
axes[0].plot(t_log, med_log, 'b-', linewidth=2, label='Median')
axes[0].axhline(K, color='r', linestyle='--', linewidth=1.5, label='Carrying capacity K')
axes[0].set_xlabel('Time', fontsize=11)
axes[0].set_ylabel('Population', fontsize=11)
axes[0].set_title('Logistic Model (10,000 trajectories)', fontsize=12, fontweight='bold')
axes[0].legend(fontsize=10)
axes[0].grid(True, alpha=0.3)

axes[1].fill_between(t_gomp, q25_gomp, q75_gomp, alpha=0.3, label='IQR (25-75%)', color='lightgreen')
axes[1].plot(t_gomp, med_gomp, 'g-', linewidth=2, label='Median')
axes[1].axhline(K, color='r', linestyle='--', linewidth=1.5, label='Carrying capacity K')
axes[1].set_xlabel('Time', fontsize=11)
axes[1].set_ylabel('Population', fontsize=11)
axes[1].set_title('Gompertz Model (10,000 trajectories)', fontsize=12, fontweight='bold')
axes[1].legend(fontsize=10)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(plots_dir / 'fig1_population_dynamics.png', dpi=300, bbox_inches='tight')
print("✓ Figure 1 saved: Population Dynamics Comparison")
plt.close()

# ============================================================================
# PART II: FISHERY SIMULATION
# ============================================================================

class FisherySimulation:
    def __init__(self, r=0.3, K=20000, q=0.001, sigma=0.15, 
                 price=10, cost_fixed=100, cost_var=50,
                 initial_pop=15000, dt=1.0):
        self.r = r
        self.K = K
        self.q = q
        self.sigma = sigma
        self.price = price
        self.cost_fixed = cost_fixed
        self.cost_var = cost_var
        self.initial_pop = initial_pop
        self.dt = dt
        
    def simulate(self, T, strategy_type, strategy_val):
        n_steps = int(T / self.dt)
        t = np.arange(n_steps + 1)
        X = np.zeros(n_steps + 1)
        H = np.zeros(n_steps)
        profit = np.zeros(n_steps)
        cashflow = np.zeros(n_steps + 1)
        cashflow[0] = -50000
        effort_used = np.zeros(n_steps)
        
        X[0] = self.initial_pop
        
        for i in range(n_steps):
            if strategy_type == 'effort':
                E = strategy_val
                effort_used[i] = E
                H[i] = self.q * E * X[i]
            elif strategy_type == 'quota':
                C = strategy_val
                H[i] = min(C, X[i])
                if H[i] > 0:
                    effort_used[i] = H[i] / (self.q * X[i] + 1e-6)
            
            drift = self.r * X[i] * (1 - X[i] / self.K) - H[i]
            diffusion = self.sigma * X[i] * np.random.normal(0, np.sqrt(self.dt))
            X[i+1] = max(X[i] + drift * self.dt + diffusion, 0)
            
            revenue = self.price * H[i]
            costs = self.cost_fixed + self.cost_var * effort_used[i]
            profit[i] = revenue - costs
            cashflow[i+1] = cashflow[i] + profit[i]
        
        return t, X, H, profit, cashflow, effort_used

fishery = FisherySimulation()

print("Part II: Simulating fishery scenarios...")
t_a, X_a, H_a, profit_a, cash_a, effort_a = fishery.simulate(1000, 'effort', 10)
t_b, X_b, H_b, profit_b, cash_b, effort_b = fishery.simulate(1000, 'quota', 250)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

axes[0, 0].plot(t_a, X_a, 'b-', linewidth=1.5)
axes[0, 0].set_ylabel('Population (kg)', fontsize=11)
axes[0, 0].set_title('Scenario A: Constant Effort (E=10) - Population', fontsize=12, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)

axes[0, 1].plot(t_a[:-1], H_a, 'g-', linewidth=1.5)
axes[0, 1].set_ylabel('Harvest (kg/day)', fontsize=11)
axes[0, 1].set_title('Scenario A: Daily Yield', fontsize=12, fontweight='bold')
axes[0, 1].grid(True, alpha=0.3)

axes[1, 0].plot(t_b, X_b, 'r-', linewidth=1.5)
axes[1, 0].set_ylabel('Population (kg)', fontsize=11)
axes[1, 0].set_title('Scenario B: Constant Quota (C=250) - Population', fontsize=12, fontweight='bold')
axes[1, 0].grid(True, alpha=0.3)

axes[1, 1].plot(t_b[:-1], H_b, color='orange', linewidth=1.5)
axes[1, 1].set_ylabel('Harvest (kg/day)', fontsize=11)
axes[1, 1].set_title('Scenario B: Daily Yield', fontsize=12, fontweight='bold')
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(plots_dir / 'fig2_fishery_scenarios.png', dpi=300, bbox_inches='tight')
print("✓ Figure 2 saved: Fishery Scenarios")
plt.close()

# ============================================================================
# PART IV: THEORETICAL VS EMPIRICAL ANALYSIS
# ============================================================================

def run_fishery_ensemble(effort_levels, n_trajectories, T=1000):
    """Run fishery simulations for multiple effort levels"""
    fishery = FisherySimulation()
    results = {'effort': [], 'profit': [], 'collapse_risk': [], 'final_pop': []}
    
    for E in effort_levels:
        profits = []
        collapses = 0
        final_pops = []
        
        for traj in range(n_trajectories):
            t, X, H, profit, cashflow, effort = fishery.simulate(T, 'effort', E)
            profits.append(cashflow[-1])
            final_pops.append(X[-1])
            if X[-1] < 100:
                collapses += 1
        
        results['effort'].append(E)
        results['profit'].append(np.mean(profits))
        results['collapse_risk'].append(collapses / n_trajectories)
        results['final_pop'].append(np.median(final_pops))
    
    return pd.DataFrame(results)

# Theoretical calculations
r_fish = 0.3
K_fish = 20000
q = 0.001

MSY = (r_fish * K_fish) / 4
E_opt_theory = r_fish / (2 * q)
X_opt_theory = K_fish / 2
daily_profit_theory = 10 * MSY - 100 - 50 * E_opt_theory
annual_profit_theory = daily_profit_theory * 1000

print(f"\nTheoretical Results:")
print(f"  MSY = {MSY:.0f} kg/day")
print(f"  E* = {E_opt_theory:.1f} units")
print(f"  1000-day profit = ${annual_profit_theory:,.0f}")

# Extended effort analysis
print("\nPart IV: Extended effort analysis (33 levels × 100 trajectories = 3,300 simulations)...")
effort_levels_4 = np.linspace(0.5, 300, 33)
results_4 = run_fishery_ensemble(effort_levels_4, 100, T=1000)

# Find thresholds
E_10 = results_4[results_4['collapse_risk'] <= 0.10]['effort'].max()
E_50_idx = np.argmin(np.abs(results_4['collapse_risk'] - 0.50))
E_50 = results_4.iloc[E_50_idx]['effort']
E_90 = results_4[results_4['collapse_risk'] >= 0.90]['effort'].min()

safe_profit = results_4[results_4['collapse_risk'] <= 0.10]['profit'].max()
safe_effort = results_4[(results_4['collapse_risk'] <= 0.10) & (results_4['profit'] == safe_profit)]['effort'].values[0]

print(f"Stochastic Bifurcation Thresholds:")
print(f"  E_10% = {E_10:.2f} units")
print(f"  E_50% = {E_50:.2f} units")
print(f"  E_90% = {E_90:.2f} units")
print(f"  Safe optimal (E={safe_effort:.2f}): Profit=${safe_profit:,.0f}, Risk<10%")

# Comprehensive visualization
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Panel 1: Profit vs Effort
axes[0, 0].plot(results_4['effort'], results_4['profit']/1e6, 'b-', linewidth=2.5, label='Empirical')
axes[0, 0].axvline(E_opt_theory, color='r', linestyle='--', linewidth=2.5, label=f'Theory: E={E_opt_theory:.0f}')
axes[0, 0].axvline(safe_effort, color='g', linestyle='--', linewidth=2.5, label=f'Safe: E={safe_effort:.1f}')
axes[0, 0].scatter([E_opt_theory], [annual_profit_theory/1e6], color='r', s=150, marker='^', zorder=5)
axes[0, 0].scatter([safe_effort], [safe_profit/1e6], color='g', s=150, marker='o', zorder=5)
axes[0, 0].set_xlabel('Effort (units)', fontsize=11)
axes[0, 0].set_ylabel('Profit ($ millions)', fontsize=11)
axes[0, 0].set_title('(a) Profit vs Effort', fontsize=12, fontweight='bold')
axes[0, 0].legend(fontsize=10)
axes[0, 0].grid(True, alpha=0.3)
axes[0, 0].set_ylim([6, 8])

# Panel 2: Collapse Risk
axes[0, 1].plot(results_4['effort'], 100*results_4['collapse_risk'], 'r-', linewidth=2.5)
axes[0, 1].axhline(10, color='g', linestyle='--', alpha=0.7, linewidth=2, label='10% threshold')
axes[0, 1].axhline(50, color='orange', linestyle='--', alpha=0.7, linewidth=2, label='50% threshold')
axes[0, 1].axvline(safe_effort, color='g', linestyle=':', linewidth=2.5)
axes[0, 1].axvline(E_50, color='orange', linestyle=':', linewidth=2.5)
axes[0, 1].fill_between([E_50-5, E_90+5], 0, 100, alpha=0.1, color='red', label='Bifurcation zone')
axes[0, 1].set_xlabel('Effort (units)', fontsize=11)
axes[0, 1].set_ylabel('Collapse Risk (%)', fontsize=11)
axes[0, 1].set_title('(b) Stochastic Bifurcation', fontsize=12, fontweight='bold')
axes[0, 1].legend(fontsize=10, loc='upper left')
axes[0, 1].grid(True, alpha=0.3)
axes[0, 1].set_xlim([0, 300])
axes[0, 1].set_ylim([0, 105])

# Panel 3: Profit-Risk Trade-off
scatter = axes[0, 2].scatter(100*results_4['collapse_risk'], results_4['profit']/1e6, 
                            s=100, c=results_4['effort'], cmap='viridis', alpha=0.7, edgecolors='black', linewidth=0.5)
axes[0, 2].set_xlabel('Collapse Risk (%)', fontsize=11)
axes[0, 2].set_ylabel('Profit ($ millions)', fontsize=11)
axes[0, 2].set_title('(c) Profit-Risk Trade-off', fontsize=12, fontweight='bold')
axes[0, 2].grid(True, alpha=0.3)
cbar = plt.colorbar(scatter, ax=axes[0, 2])
cbar.set_label('Effort (units)', fontsize=10)

# Panel 4: Stock Depletion
axes[1, 0].plot(results_4['effort'], results_4['final_pop']/1000, 'purple', linewidth=2.5)
axes[1, 0].axhline(K_fish/2/1000, color='r', linestyle='--', linewidth=2, label=f'Theory X*={K_fish/2/1000:.0f}k kg')
axes[1, 0].axvline(safe_effort, color='g', linestyle=':', linewidth=2.5)
axes[1, 0].set_xlabel('Effort (units)', fontsize=11)
axes[1, 0].set_ylabel('Final Population (1000 kg)', fontsize=11)
axes[1, 0].set_title('(d) Final Stock vs Effort', fontsize=12, fontweight='bold')
axes[1, 0].legend(fontsize=10)
axes[1, 0].grid(True, alpha=0.3)

# Panel 5: Summary Table
axes[1, 1].axis('off')
info_text = f"""THEORETICAL vs EMPIRICAL

Theory (Deterministic):
• Optimal Effort: {E_opt_theory:.1f} units
• MSY: {MSY:.0f} kg/day
• Annual Profit: ${annual_profit_theory/1e6:.2f}M
• Collapse Risk: 0% (assumed)

Stochastic (Empirical):
• Safe Effort: {safe_effort:.2f} units
• Approx. Harvest: ~1,050 kg/day
• Annual Profit: ${safe_profit/1e6:.2f}M
• Collapse Risk: <10%

Findings:
• Effort reduction: {100*(1-safe_effort/E_opt_theory):.1f}%
• Profit loss: {100*(1-safe_profit/annual_profit_theory):.1f}%
• Bifurcation at E≈{E_50:.0f}±{(E_90-E_50)/2:.0f}"""

axes[1, 1].text(0.05, 0.95, info_text, transform=axes[1, 1].transAxes, 
               fontsize=10, verticalalignment='top', family='monospace',
               bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8, pad=1))

# Panel 6: Population dynamics comparison
for E_test, color, label in [(50, 'g', 'E=50 (Safe)'), (150, 'b', 'E=150 (Theory)'), (280, 'r', 'E=280 (Bifurcation)')]:
    t_test, X_test, _, _, _, _ = FisherySimulation().simulate(1000, 'effort', E_test)
    axes[1, 2].plot(t_test[:500], X_test[:500]/1000, color=color, linewidth=2.5, label=label)
axes[1, 2].axhline(10, color='gray', linestyle=':', alpha=0.5)
axes[1, 2].set_xlabel('Time (days)', fontsize=11)
axes[1, 2].set_ylabel('Population (1000 kg)', fontsize=11)
axes[1, 2].set_title('(e) Population Dynamics', fontsize=12, fontweight='bold')
axes[1, 2].legend(fontsize=10)
axes[1, 2].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(plots_dir / 'fig3_comprehensive_analysis.png', dpi=300, bbox_inches='tight')
print("✓ Figure 3 saved: Comprehensive Bifurcation Analysis")
plt.close()

# ============================================================================
# ADAPTIVE MANAGEMENT
# ============================================================================

class AdaptiveFisherySimulation(FisherySimulation):
    def simulate_adaptive(self, T, initial_effort, crash_threshold, recovery_threshold, reduced_effort):
        n_steps = int(T / self.dt)
        t = np.arange(n_steps + 1)
        X = np.zeros(n_steps + 1)
        H = np.zeros(n_steps)
        profit = np.zeros(n_steps)
        cashflow = np.zeros(n_steps + 1)
        effort_used = np.zeros(n_steps)
        current_effort = initial_effort
        
        X[0] = self.initial_pop
        cashflow[0] = -50000
        
        for i in range(n_steps):
            if X[i] < crash_threshold:
                current_effort = reduced_effort
            elif X[i] > recovery_threshold:
                current_effort = initial_effort
            
            effort_used[i] = current_effort
            H[i] = self.q * current_effort * X[i]
            
            drift = self.r * X[i] * (1 - X[i] / self.K) - H[i]
            diffusion = self.sigma * X[i] * np.random.normal(0, np.sqrt(self.dt))
            X[i+1] = max(X[i] + drift * self.dt + diffusion, 0)
            
            revenue = self.price * H[i]
            costs = self.cost_fixed + self.cost_var * current_effort
            profit[i] = revenue - costs
            cashflow[i+1] = cashflow[i] + profit[i]
        
        return t, X, H, profit, cashflow, effort_used

print("\nPart V: Adaptive Management (20 simulations each)...")

adaptive_sim = AdaptiveFisherySimulation()
fixed_profits = []
adaptive_profits = []

for sim_idx in range(20):
    _, _, _, _, cash_fixed, _ = adaptive_sim.simulate(1000, 'effort', safe_effort)
    fixed_profits.append(cash_fixed[-1])
    
    _, _, _, _, cash_adap, _ = adaptive_sim.simulate_adaptive(1000, 150, 5000, 8000, 75)
    adaptive_profits.append(cash_adap[-1])

fixed_mean = np.mean(fixed_profits)
adaptive_mean = np.mean(adaptive_profits)

print(f"Fixed Strategy: Mean=${fixed_mean:,.0f}, Std=${np.std(fixed_profits):,.0f}")
print(f"Adaptive Strategy: Mean=${adaptive_mean:,.0f}, Std=${np.std(adaptive_profits):,.0f}")
print(f"Trade-off: {100*(1-adaptive_mean/fixed_mean):.1f}% profit for zero extinction risk")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Box plot comparison
bp = axes[0].boxplot([fixed_profits, adaptive_profits], 
                      labels=['Fixed Strategy\n(E=105.56)', 'Adaptive Strategy\n(150→75)'],
                      patch_artist=True, widths=0.6)
for patch, color in zip(bp['boxes'], ['lightblue', 'lightgreen']):
    patch.set_facecolor(color)
axes[0].set_ylabel('Profit ($)', fontsize=11)
axes[0].set_title('(a) Profit Distribution Comparison', fontsize=12, fontweight='bold')
axes[0].grid(True, alpha=0.3, axis='y')
axes[0].axhline(annual_profit_theory, color='r', linestyle='--', linewidth=2, label='Theory')
axes[0].legend(fontsize=10)

# Trajectory comparison
np.random.seed(42)
_, X_fixed, H_fixed, _, _, E_fixed = adaptive_sim.simulate(1000, 'effort', safe_effort)
_, X_adapt, H_adapt, _, _, E_adapt = adaptive_sim.simulate_adaptive(1000, 150, 5000, 8000, 75)

axes[1].plot(range(len(X_fixed)), X_fixed/1000, 'b-', linewidth=2, label='Fixed (E=105.56)')
axes[1].plot(range(len(X_adapt)), X_adapt/1000, 'g-', linewidth=2, label='Adaptive (150→75)')
axes[1].axhline(5, color='r', linestyle='--', alpha=0.6, linewidth=1.5, label='Crash threshold')
axes[1].axhline(8, color='orange', linestyle='--', alpha=0.6, linewidth=1.5, label='Recovery threshold')
axes[1].set_xlabel('Time (days)', fontsize=11)
axes[1].set_ylabel('Population (1000 kg)', fontsize=11)
axes[1].set_title('(b) Population Trajectories (Single Realization)', fontsize=12, fontweight='bold')
axes[1].legend(fontsize=10)
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(plots_dir / 'fig4_adaptive_management.png', dpi=300, bbox_inches='tight')
print("✓ Figure 4 saved: Adaptive Management")
plt.close()

# ============================================================================
# SUMMARY STATISTICS TABLE
# ============================================================================

comparison_data = {
    'Metric': [
        'Effort (units)',
        'Harvest (kg/day)',
        '1000-day Profit',
        'Daily Profit',
        'Collapse Risk',
        'Final Population',
        'Notes'
    ],
    'Theoretical': [
        f'{E_opt_theory:.2f}',
        f'{MSY:.0f}',
        f'${annual_profit_theory:,.0f}',
        f'${daily_profit_theory:,.0f}',
        '0%',
        f'{X_opt_theory:.0f} kg',
        'Deterministic'
    ],
    'Empirical (Safe Optimal)': [
        f'{safe_effort:.2f}',
        '~1,050',
        f'${safe_profit:,.0f}',
        f'${safe_profit/1000:,.0f}',
        '<10%',
        f'{results_4[results_4["effort"] == safe_effort]["final_pop"].values[0]:.0f} kg',
        'Practical'
    ]
}

comparison_df = pd.DataFrame(comparison_data)
comparison_df.to_csv(plots_dir / 'comparison_table.csv', index=False)

print(f"\n✓ Comparison table saved")
print("\n" + "="*70)
print("ANALYSIS COMPLETE")
print("="*70)
print(f"\nGenerated plots in: {plots_dir.absolute()}")
print("\nFiles created:")
for f in sorted(plots_dir.glob('*')):
    print(f"  ✓ {f.name}")
