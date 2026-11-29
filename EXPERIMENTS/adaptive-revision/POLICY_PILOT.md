# Adaptive policy pilot, 2026-11-29
Run python adaptive_policy.py. Locally executed; original revision pilot also rerun and numerical results matched. Development seeds 0–49, disjoint evaluation seeds 1000–1049, four rates each. Same graph family, not independently curated test data. All 400 indexed cases matched full recomputation. Both methods have access to the exact change list; index construction and change detection excluded. Simulated cost: full=N; indexed=A+w*(A+E), where A is node evaluations and E edge visits; adaptive adds w per decision. Threshold selected on development cases only. Oracle is hindsight lower bound without selection overhead.

| w | threshold | full | index | adaptive | oracle |
|---|---|---|---|---|---|
| .1 | .2 | 40000 | 27773 | 26233.6 | 25946.8 |
| .5 | .05 | 40000 | 49093 | 31054 | 29765 |
| 1 | .01 | 40000 | 75743 | 33676 | 31910 |

Adaptive improves over the best of these two fixed methods in this simulated setting. No measured runtime, SQL baseline, scan-policy comparison, external replication, unknown dependencies or LLM evaluation. This is offline policy evaluation, not a deployed adaptive engine. Costs and workload mix are assumed, not estimated from reality. No novelty or AGI claim. AI-assisted research.
