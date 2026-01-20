# Selection is a Search Algorithm: Some Thoughts on Evolutionary Competition

*By Stephen Oates*

*This is a response to Cameron Murray's post ["How evolution opens the black box of economics"](https://www.fresheconomicthinking.com/p/how-evolution-opens-the-black-box).*

---

Thanks for this piece—it draws on a legitimate and underappreciated tradition in economics (Alchian 1950, Becker 1962). The core claim that selection can produce optimising-looking behaviour without optimising agents is correct. But I think the argument requires conditions that are often unstated, and those conditions matter enormously for whether the conclusions hold.

## The Process A/B Dichotomy is Too Clean

You present two processes:

> **Process A**: Rational firms choose optimally and profitably  
> **Process B**: Irrational firms choose randomly, and markets select for profitability

This framing overstates what mainstream economics assumes. Few economists believe agents are literally fully rational with perfect foresight. The rational agent is typically a modelling device—a way to derive predictions without specifying the algorithm. Behavioural economics has been mainstream for decades. Process A as described ("no one goes bust, the future is well known") is closer to Arrow-Debreu complete markets—widely understood as a theoretical benchmark, not a description of reality.

The more interesting question isn't whether selection *can* produce efficient outcomes—it clearly can in the right conditions—but *when* it does and *how fast*.

## Selection is a Search Algorithm

Here's a computational framing that I think clarifies what's at stake.

Evolutionary selection is a search algorithm. Random variation + differential survival + inheritance. It provably works given enough time. But its efficiency depends entirely on the structure of the problem:

| Problem Structure | Selection Efficiency |
|-------------------|---------------------|
| Low-dimensional, fast feedback, stationary environment | Finds good solutions quickly |
| High-dimensional, slow feedback, non-stationary environment | Computationally intractable |

Rationality (models, heuristics, theory, learning) is compression. It says: "don't search the whole space—here's structure that lets you ignore most of it."

The relevant question for any market is whether it has enough trials, fast enough feedback, and a stable enough environment for selection to find good solutions before the environment changes again.

### The Machine Learning Parallel

This maps directly onto recent work in machine learning. The big discovery from the DeepSeek R1 paper was that you could fine-tune models using only outcome-based feedback (Reinforcement Learning with Verifiable Rewards). But in practice, pure RLVR is sample-inefficient. You're better off with supervised fine-tuning (hand-labelled examples) before switching to RLVR to polish the model.

Why? Because random search in a high-dimensional space without good priors is slow. The supervised examples provide compression—they tell the learning algorithm where to look.

Markets with fast feedback (high-frequency trading, commodity markets) can rely more heavily on selection. Markets with slow feedback and complex decisions need agents who bring good priors—that is, who are actually somewhat rational—or selection simply won't have enough iterations to find good solutions.

## Multilevel Selection: Wilson is Contested

You draw on David Sloan Wilson's multilevel selection framework to argue that firms are units of selection—cooperative internally, competitive externally. This is where I'd push back most strongly.

Wilson is a respected researcher, but his views represent a minority position in evolutionary biology. The mainstream view (Williams 1966, Dawkins 1976, Hamilton 1964) is that apparent group-level adaptations can almost always be explained by gene-level selection. Group selection is possible in principle but requires very stringent conditions that rarely hold in practice.

### Hamilton's Rule and Eusociality

Take the bee example. The reason the hive is coherent isn't that "hive-level traits" are being selected—it's that worker bees are more related to their sisters (the queen's other offspring) than they would be to their own offspring, due to the haplodiploid genetics of Hymenoptera. Helping the queen maximises the worker's *inclusive fitness*. This is Hamilton's rule: **rB > C**, where r is relatedness, B is the benefit to the recipient, and C is the cost to the actor.

The late W.D. Hamilton showed this in the 1960s, and it remains the dominant explanation for eusociality. You don't need group selection—kin selection does the work.

Similarly, the coherence of cells within our bodies isn't group selection on organisms—it's that all cells share identical DNA (r = 1), so there's no within-group selection pressure to defect. When that breaks down (somatic mutations), you get cancer—which is precisely individual-level selection reasserting itself within the organism.

### Conditions for Group Selection

For group selection to dominate individual selection, you need (following Price 1970, 1972):

1. **High between-group variance in fitness** (groups must differ substantially)
2. **Low within-group variance** (individuals within groups must be similar)
3. **Low migration between groups** (or between-group variance gets homogenised)
4. **Frequent group extinction and replacement** (or selection pressure is too slow)

Even Wilson's paradigm cases of human group selection—religious communes—required extreme measures to suppress within-group competition: shared property, celibacy rules, expulsion of defectors. Most organisations can't do this.

### A Simple Simulation

I've written a simulation that demonstrates this fragility. The model has:

- Multiple groups (firms)
- Individuals who can cooperate (good for the group) or defect (good for themselves)
- Within-group selection (defectors outcompete cooperators within groups)
- Between-group selection (more cooperative groups outcompete less cooperative ones)
- Migration between groups

The key finding: **group selection only maintains cooperation when within-group selection is unrealistically weak**. Once individual incentives have any real strength, cooperation collapses regardless of group extinction rate or migration rate.

![Multilevel Selection Results](multilevel_selection.png)

*Panel C is the key result: cooperation only survives with within-group selection strength below 0.1. At realistic levels (0.2+), cooperation collapses to zero. Panel D shows the narrow region of parameter space where cooperation persists—high extinction rate AND near-zero migration.*

The simulation code is available if you want to verify or extend it.

## Drift in Small Populations

There's an additional problem worth flagging: **genetic drift**.

In evolutionary biology, we know that selection only dominates when populations are large and selection coefficients are strong. In small populations, random chance can overwhelm selection pressure. This is studied under names like "neutral theory" (Kimura 1983) and "effective population size."

Many markets have small effective populations—maybe a dozen serious competitors in a given niche. At that scale, drift matters. A firm that got lucky on one bet may look "selected for fitness" but the signal-to-noise ratio is low.

![Drift Comparison](drift_comparison.png)

*In small populations (100 individuals), outcomes vary wildly across runs—drift dominates and you can't reliably infer fitness from survival. In large populations (4000 individuals), all runs converge to the same outcome—selection dominates.*

The variance in outcomes across replicate simulations is 274× higher in the small population. An observer looking at one small-population run would have no ability to distinguish "fit" from "lucky."

## Economists Working at the Biology-Economics Interface

Since you're interested in evolutionary approaches to economics, I'd recommend exploring the work of researchers who take biology seriously:

**Jason Collins** ([jasoncollins.blog](https://www.jasoncollins.blog/research)) works on the intersection of economics, evolutionary biology, and behavioural science. His research examines how evolved psychological traits influence economic decision-making, and he's written extensively on when evolutionary frameworks do and don't illuminate economic questions. His blog is excellent for accessible discussions of this literature.

**Oded Galor** (Brown University) developed Unified Growth Theory, which integrates biological and cultural evolution into models of long-run economic development. His book *The Journey of Humanity* (2022) traces how natural selection, the demographic transition, and human capital accumulation interact over millennia. He's shown that the timing of the Neolithic Revolution predicts contemporary development outcomes—deep history matters.

**Samuel Bowles** (Santa Fe Institute) and **Herbert Gintis** have spent decades on the evolution of cooperation, combining game theory with evolutionary dynamics. Their book *A Cooperative Species* (2011) synthesises evidence on human prosociality. They take group selection more seriously than the biological mainstream, so you'd find them sympathetic, but they're rigorous about the conditions required.

**Robert Boyd** and **Peter Richerson** (more anthropologists than economists, but hugely influential) developed cultural evolution theory. *Not By Genes Alone* (2005) and *The Origin and Evolution of Cultures* (2005) show how cultural transmission creates inheritance systems that interact with genetic evolution. Their framework is essential for understanding how firms and institutions evolve.

**Arthur Robson** (Simon Fraser) works on the evolutionary foundations of preferences and time discounting. Why do we discount the future? Why are we risk-averse over gains but risk-seeking over losses? Robson derives these from evolutionary first principles.

**Terence Burnham** (Chapman) wrote *Mean Genes* (with Jay Phelan) and works on how evolved psychology creates systematic biases in financial markets.

**Ingela Alger** (Toulouse) and **Jörgen Weibull** (Stockholm) have developed models of how evolution shapes preferences for altruism and morality, formalising when Hamilton's rule and related mechanisms generate prosocial behaviour.

This literature is much more careful than popular "evolutionary psychology" about specifying the conditions under which evolutionary arguments hold—which relates directly to the concerns I've raised above.

## Summary

1. **The Process A/B dichotomy** is too clean. Real agents are boundedly rational, real environments are stochastic. The question is under what conditions selection produces efficient outcomes.

2. **Selection is computationally expensive**. It works in high-frequency, low-dimensional, stationary environments. Markets with slow feedback or high complexity may not have enough iterations.

3. **Multilevel selection is fragile**. The conditions required for between-group selection to dominate (low migration, frequent extinction, weak individual incentives) rarely hold. Kin selection and reciprocity usually do more explanatory work.

4. **Drift matters in small populations**. Many markets lack the scale for selection to reliably distinguish fitness from luck.

5. **The evolutionary economics literature is worth exploring**. The researchers above bring biological rigour to these questions.

---

## References

Alchian, A. A. (1950). Uncertainty, evolution, and economic theory. *Journal of Political Economy*, 58(3), 211–221.

Becker, G. S. (1962). Irrational behavior and economic theory. *Journal of Political Economy*, 70(1), 1–13.

Bowles, S., & Gintis, H. (2011). *A Cooperative Species: Human Reciprocity and Its Evolution*. Princeton University Press.

Boyd, R., & Richerson, P. J. (2005). *The Origin and Evolution of Cultures*. Oxford University Press.

Dawkins, R. (1976). *The Selfish Gene*. Oxford University Press.

Galor, O. (2022). *The Journey of Humanity: The Origins of Wealth and Inequality*. Dutton.

Hamilton, W. D. (1964). The genetical evolution of social behaviour I and II. *Journal of Theoretical Biology*, 7(1), 1–52.

Kimura, M. (1983). *The Neutral Theory of Molecular Evolution*. Cambridge University Press.

Nowak, M. A. (2006). Five rules for the evolution of cooperation. *Science*, 314(5805), 1560–1563.

Price, G. R. (1970). Selection and covariance. *Nature*, 227, 520–521.

Price, G. R. (1972). Extension of covariance selection mathematics. *Annals of Human Genetics*, 35(4), 485–490.

Richerson, P. J., & Boyd, R. (2005). *Not By Genes Alone: How Culture Transformed Human Evolution*. University of Chicago Press.

Williams, G. C. (1966). *Adaptation and Natural Selection*. Princeton University Press.

---

*The simulation code is available in this repository: [multilevel_selection_sim.py](multilevel_selection_sim.py)*

*This post was written with the assistance of [Claude](https://claude.ai) and [Claude Code](https://claude.com/claude-code).*
