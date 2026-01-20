# Selection is a Search Algorithm

A response to Cameron Murray's post ["How evolution opens the black box of economics"](https://www.fresheconomicthinking.com/p/how-evolution-opens-the-black-box), exploring the conditions under which evolutionary selection can produce efficient outcomes in markets.

## Contents

- **[response_blog_comment.md](response_blog_comment.md)** - The main blog post
- **[multilevel_selection_sim.py](multilevel_selection_sim.py)** - Python simulation demonstrating the fragility of group selection

## Key Arguments

1. **Selection is computationally expensive** - It works in high-frequency, low-dimensional, stationary environments. Markets with slow feedback or high complexity may not have enough iterations.

2. **Multilevel selection is fragile** - The conditions required for between-group selection to dominate (low migration, frequent extinction, weak individual incentives) rarely hold in practice.

3. **Drift matters in small populations** - Many markets lack the scale for selection to reliably distinguish fitness from luck.

## Figures

The simulation generates two figures:

![Multilevel Selection Results](multilevel_selection.png)
*Panel C shows the key finding: cooperation only survives with within-group selection strength below 0.1.*

![Drift Comparison](drift_comparison.png)
*In small populations, drift dominates and outcomes vary wildly across runs.*

## Running the Simulation

```bash
pip install numpy matplotlib
python multilevel_selection_sim.py
```

## Author

Stephen Oates

This work was created with the assistance of [Claude](https://claude.ai) and [Claude Code](https://claude.com/claude-code).

## License

MIT License - see [LICENSE](LICENSE)
