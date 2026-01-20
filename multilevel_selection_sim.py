"""
Multilevel Selection Simulation
================================
Demonstrates the fragility of group selection for maintaining cooperation.

This simulation shows that group selection only maintains cooperation under
stringent conditions: low migration, frequent group extinction, and weak
within-group selection. When these conditions are relaxed, within-group
selection overwhelms between-group selection and cooperation collapses.

Based on the Price equation framework: group selection dominates only when
between-group variance in fitness exceeds within-group variance.

Author: Stephen Oates
Tools: Claude and Claude Code were used in developing this simulation
References:
- Price, G.R. (1972). Extension of covariance selection mathematics.
- Hamilton, W.D. (1975). Innate social aptitudes of man.
- Wilson, D.S. (1975). A theory of group selection.
"""

import numpy as np
import matplotlib.pyplot as plt
from dataclasses import dataclass
from typing import List, Tuple
import warnings
warnings.filterwarnings('ignore')

@dataclass
class SimulationParams:
    """Parameters for multilevel selection simulation."""
    n_groups: int = 20                    # Number of groups
    group_size: int = 50                  # Individuals per group
    n_generations: int = 200              # Simulation length
    
    # Payoff structure (Prisoner's Dilemma)
    benefit: float = 3.0                  # Benefit of cooperation to group
    cost: float = 1.0                     # Cost to cooperator
    
    # Selection parameters
    within_group_selection: float = 1.0   # Strength of within-group selection
    group_extinction_rate: float = 0.1    # Probability of group extinction per generation
    migration_rate: float = 0.01          # Fraction of individuals migrating per generation
    
    # Initial conditions
    initial_coop_freq: float = 0.5        # Starting cooperation frequency


def run_simulation(params: SimulationParams, seed: int = None) -> Tuple[np.ndarray, np.ndarray]:
    """
    Run a single multilevel selection simulation.
    
    Returns:
        coop_history: Array of cooperation frequencies over time
        group_coop_history: Array of per-group cooperation frequencies (n_generations x n_groups)
    """
    if seed is not None:
        np.random.seed(seed)
    
    # Initialize groups: each group is an array of 0s (defectors) and 1s (cooperators)
    groups = [
        np.random.binomial(1, params.initial_coop_freq, params.group_size)
        for _ in range(params.n_groups)
    ]
    
    coop_history = []
    group_coop_history = []
    
    for gen in range(params.n_generations):
        # Record current state
        total_coop = sum(g.sum() for g in groups)
        total_pop = sum(len(g) for g in groups)
        coop_history.append(total_coop / total_pop if total_pop > 0 else 0)
        group_coop_history.append([g.mean() if len(g) > 0 else 0 for g in groups])
        
        # Step 1: Within-group selection (defectors outcompete cooperators)
        new_groups = []
        for group in groups:
            if len(group) == 0:
                new_groups.append(group)
                continue
                
            n_coop = group.sum()
            n_defect = len(group) - n_coop
            
            # Fitness: defectors always beat cooperators within group
            # But group productivity depends on cooperation
            coop_fitness = 1.0  # Baseline
            defect_fitness = 1.0 + params.within_group_selection * params.cost
            
            # Selection with replacement
            if n_coop + n_defect > 0:
                total_fitness = n_coop * coop_fitness + n_defect * defect_fitness
                p_coop = (n_coop * coop_fitness) / total_fitness
                new_group = np.random.binomial(1, p_coop, params.group_size)
                new_groups.append(new_group)
            else:
                new_groups.append(np.zeros(params.group_size, dtype=int))
        
        groups = new_groups
        
        # Step 2: Migration (mixes groups, eroding between-group variance)
        if params.migration_rate > 0:
            # Pool migrants
            migrants = []
            for i, group in enumerate(groups):
                n_migrants = np.random.binomial(len(group), params.migration_rate)
                if n_migrants > 0:
                    migrant_indices = np.random.choice(len(group), n_migrants, replace=False)
                    migrants.extend(group[migrant_indices])
                    groups[i] = np.delete(group, migrant_indices)
            
            # Redistribute migrants randomly
            if migrants:
                np.random.shuffle(migrants)
                for migrant in migrants:
                    target_group = np.random.randint(len(groups))
                    groups[target_group] = np.append(groups[target_group], migrant)
        
        # Step 3: Group selection (extinction and replacement)
        if params.group_extinction_rate > 0:
            # Calculate group fitness (productivity based on cooperation)
            group_fitness = []
            for group in groups:
                if len(group) > 0:
                    coop_freq = group.mean()
                    # Group productivity increases with cooperation
                    fitness = 1.0 + params.benefit * coop_freq
                    group_fitness.append(fitness)
                else:
                    group_fitness.append(0.0)
            
            group_fitness = np.array(group_fitness)
            
            # Determine which groups go extinct
            extinct_mask = np.random.random(len(groups)) < params.group_extinction_rate
            
            if extinct_mask.any() and group_fitness.sum() > 0:
                # Surviving groups reproduce to fill extinct niches
                surviving_indices = np.where(~extinct_mask)[0]
                surviving_fitness = group_fitness[~extinct_mask]
                
                if len(surviving_indices) > 0 and surviving_fitness.sum() > 0:
                    # Normalize fitness for selection
                    probs = surviving_fitness / surviving_fitness.sum()
                    
                    for i in np.where(extinct_mask)[0]:
                        # Select a surviving group to reproduce
                        parent_idx = np.random.choice(surviving_indices, p=probs)
                        # Copy with mutation (small noise)
                        groups[i] = groups[parent_idx].copy()
        
        # Normalize group sizes
        groups = [
            g[:params.group_size] if len(g) > params.group_size 
            else np.append(g, np.random.binomial(1, g.mean() if len(g) > 0 else 0.5, 
                                                  params.group_size - len(g)))
            if len(g) < params.group_size else g
            for g in groups
        ]
    
    return np.array(coop_history), np.array(group_coop_history)


def run_parameter_sweep() -> dict:
    """
    Sweep over key parameters to show conditions where cooperation survives.
    """
    results = {}
    
    # Baseline parameters (very favourable to group selection - unrealistic!)
    baseline = SimulationParams(
        migration_rate=0.0,
        group_extinction_rate=0.25,
        within_group_selection=0.2
    )
    
    # Sweep migration rate (keeping other params favorable)
    migration_rates = [0.0, 0.01, 0.02, 0.05, 0.1]
    results['migration'] = {}
    for m in migration_rates:
        params = SimulationParams(
            migration_rate=m,
            group_extinction_rate=baseline.group_extinction_rate,
            within_group_selection=baseline.within_group_selection
        )
        histories = [run_simulation(params, seed=i)[0] for i in range(10)]
        results['migration'][m] = np.mean(histories, axis=0)
    
    # Sweep group extinction rate
    extinction_rates = [0.05, 0.1, 0.15, 0.2, 0.3]
    results['extinction'] = {}
    for e in extinction_rates:
        params = SimulationParams(
            migration_rate=baseline.migration_rate,
            group_extinction_rate=e,
            within_group_selection=baseline.within_group_selection
        )
        histories = [run_simulation(params, seed=i)[0] for i in range(10)]
        results['extinction'][e] = np.mean(histories, axis=0)
    
    # Sweep within-group selection strength
    selection_strengths = [0.05, 0.1, 0.2, 0.5, 1.0]
    results['selection'] = {}
    for s in selection_strengths:
        params = SimulationParams(
            migration_rate=baseline.migration_rate,
            group_extinction_rate=baseline.group_extinction_rate,
            within_group_selection=s
        )
        histories = [run_simulation(params, seed=i)[0] for i in range(10)]
        results['selection'][s] = np.mean(histories, axis=0)
    
    return results


def create_visualizations(results: dict, save_path: str = None):
    """Create publication-quality figures showing multilevel selection dynamics."""
    
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Color scheme
    colors = plt.cm.viridis(np.linspace(0.1, 0.9, 5))
    
    # Panel A: Migration rate
    ax = axes[0, 0]
    for i, (m, history) in enumerate(results['migration'].items()):
        label = f'm = {m:.0%}' if m > 0 else 'm = 0%'
        ax.plot(history, color=colors[i], label=label, linewidth=2)
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Cooperation Frequency', fontsize=11)
    ax.set_title('A. Effect of Migration Rate', fontsize=12, fontweight='bold')
    ax.legend(loc='upper right', fontsize=9)
    ax.set_ylim(0, 1)
    ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
    
    # Panel B: Group extinction rate
    ax = axes[0, 1]
    for i, (e, history) in enumerate(results['extinction'].items()):
        label = f'extinction = {e:.0%}'
        ax.plot(history, color=colors[i], label=label, linewidth=2)
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Cooperation Frequency', fontsize=11)
    ax.set_title('B. Effect of Group Extinction Rate', fontsize=12, fontweight='bold')
    ax.legend(loc='upper right', fontsize=9)
    ax.set_ylim(0, 1)
    ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
    
    # Panel C: Within-group selection strength
    ax = axes[1, 0]
    for i, (s, history) in enumerate(results['selection'].items()):
        ax.plot(history, color=colors[i], label=f's = {s}', linewidth=2)
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Cooperation Frequency', fontsize=11)
    ax.set_title('C. Effect of Within-Group Selection Strength', fontsize=12, fontweight='bold')
    ax.legend(loc='upper right', fontsize=9)
    ax.set_ylim(0, 1)
    ax.axhline(y=0.5, color='gray', linestyle='--', alpha=0.5)
    
    # Panel D: Phase diagram (heatmap)
    ax = axes[1, 1]
    migration_vals = [0.0, 0.01, 0.02, 0.03, 0.05, 0.08]
    extinction_vals = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
    
    final_coop = np.zeros((len(extinction_vals), len(migration_vals)))
    
    for i, e in enumerate(extinction_vals):
        for j, m in enumerate(migration_vals):
            params = SimulationParams(
                migration_rate=m,
                group_extinction_rate=e,
                within_group_selection=0.2,  # Fixed weak selection
                n_generations=150
            )
            histories = [run_simulation(params, seed=k)[0] for k in range(5)]
            final_coop[i, j] = np.mean([h[-1] for h in histories])
    
    im = ax.imshow(final_coop, origin='lower', aspect='auto', 
                   extent=[migration_vals[0], migration_vals[-1], 
                          extinction_vals[0], extinction_vals[-1]],
                   cmap='RdYlGn', vmin=0, vmax=1)
    ax.set_xlabel('Migration Rate', fontsize=11)
    ax.set_ylabel('Group Extinction Rate', fontsize=11)
    ax.set_title('D. Cooperation Survival (Final Frequency)', fontsize=12, fontweight='bold')
    
    # Add contour line at 0.5
    contour = ax.contour(migration_vals, extinction_vals, final_coop, 
                         levels=[0.5], colors='black', linewidths=2)
    ax.clabel(contour, fmt='%.1f', fontsize=9)
    
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Cooperation Frequency', fontsize=10)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Figure saved to {save_path}")
    
    return fig


def run_drift_demonstration(n_runs: int = 50) -> Tuple[np.ndarray, np.ndarray]:
    """
    Demonstrate genetic drift in small vs large populations.
    
    Shows that in small populations (like property market submarkets),
    drift can overwhelm selection.
    """
    small_pop_params = SimulationParams(
        n_groups=5,
        group_size=20,
        n_generations=100,
        group_extinction_rate=0.0,  # No group selection
        migration_rate=0.0,
        within_group_selection=0.1  # Very weak selection to show drift
    )
    
    large_pop_params = SimulationParams(
        n_groups=20,
        group_size=200,
        n_generations=100,
        group_extinction_rate=0.0,
        migration_rate=0.0,
        within_group_selection=0.1
    )
    
    small_histories = np.array([run_simulation(small_pop_params, seed=i)[0] for i in range(n_runs)])
    large_histories = np.array([run_simulation(large_pop_params, seed=i)[0] for i in range(n_runs)])
    
    return small_histories, large_histories


def create_drift_figure(small_histories: np.ndarray, large_histories: np.ndarray, 
                        save_path: str = None):
    """Create figure showing drift effects in small vs large populations."""
    
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Small population
    ax = axes[0]
    for i in range(min(20, len(small_histories))):
        ax.plot(small_histories[i], alpha=0.3, color='steelblue', linewidth=1)
    ax.plot(small_histories.mean(axis=0), color='darkblue', linewidth=3, label='Mean')
    ax.fill_between(range(len(small_histories[0])),
                    np.percentile(small_histories, 10, axis=0),
                    np.percentile(small_histories, 90, axis=0),
                    alpha=0.2, color='steelblue', label='10-90th percentile')
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Cooperation Frequency', fontsize=11)
    ax.set_title('A. Small Population (N=100)\nDrift Dominates', fontsize=12, fontweight='bold')
    ax.set_ylim(0, 1)
    ax.legend(loc='upper right')
    
    # Large population
    ax = axes[1]
    for i in range(min(20, len(large_histories))):
        ax.plot(large_histories[i], alpha=0.3, color='coral', linewidth=1)
    ax.plot(large_histories.mean(axis=0), color='darkred', linewidth=3, label='Mean')
    ax.fill_between(range(len(large_histories[0])),
                    np.percentile(large_histories, 10, axis=0),
                    np.percentile(large_histories, 90, axis=0),
                    alpha=0.2, color='coral', label='10-90th percentile')
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Cooperation Frequency', fontsize=11)
    ax.set_title('B. Large Population (N=4000)\nSelection Dominates', fontsize=12, fontweight='bold')
    ax.set_ylim(0, 1)
    ax.legend(loc='upper right')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Figure saved to {save_path}")
    
    return fig


if __name__ == "__main__":
    print("Running multilevel selection simulation...")
    print("=" * 60)
    
    # Run parameter sweep
    print("\n1. Running parameter sweep (this may take a minute)...")
    results = run_parameter_sweep()
    
    # Create main figure
    print("\n2. Creating multilevel selection figure...")
    fig1 = create_visualizations(results, save_path='multilevel_selection.png')
    
    # Run drift demonstration
    print("\n3. Running drift demonstration...")
    small_hist, large_hist = run_drift_demonstration()
    
    # Create drift figure
    print("\n4. Creating drift comparison figure...")
    fig2 = create_drift_figure(small_hist, large_hist, save_path='drift_comparison.png')
    
    print("\n" + "=" * 60)
    print("RESULTS SUMMARY")
    print("=" * 60)
    
    print("\nKey findings from the simulation:")
    print("\n1. MIGRATION EFFECT:")
    for m, history in results['migration'].items():
        print(f"   Migration rate {m:.0%}: Final cooperation = {history[-1]:.1%}")
    
    print("\n2. GROUP EXTINCTION EFFECT:")
    for e, history in results['extinction'].items():
        print(f"   Extinction rate {e:.0%}: Final cooperation = {history[-1]:.1%}")
    
    print("\n3. SELECTION STRENGTH EFFECT:")
    for s, history in results['selection'].items():
        print(f"   Selection strength {s}: Final cooperation = {history[-1]:.1%}")
    
    print("\n4. DRIFT EFFECT:")
    print(f"   Small population variance (final): {small_hist[:, -1].std():.3f}")
    print(f"   Large population variance (final): {large_hist[:, -1].std():.3f}")
    print(f"   Ratio: {small_hist[:, -1].std() / large_hist[:, -1].std():.1f}x more variable")
    
    print("\n" + "=" * 60)
    print("INTERPRETATION FOR PROPERTY MARKETS")
    print("=" * 60)
    print("""
For group selection to maintain cooperation (or efficient behaviour), you need:
- LOW migration between groups (but employees move between firms freely)
- HIGH group extinction rate (but property owners can hold indefinitely)
- WEAK within-group selection (but individual incentives are strong)

Property markets fail all three conditions:
1. High 'migration': capital, information, and personnel flow freely
2. Low 'extinction': owners can hold for decades without going bust
3. Strong within-group selection: individual profit motives dominate

The drift simulation shows an additional problem: in small submarkets
(e.g., a specific development corridor), random chance can overwhelm
any selection pressure. A developer who got lucky on one project looks
'selected for fitness' but may just be noise.
""")
    
    plt.show()
