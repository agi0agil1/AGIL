# Adaptive knowledge revision — development pilot
2026-11-29. AI-assisted research. Status: TESTED on synthetic deterministic cases only.

Run `python revision.py` (standard library; assertions enabled) and compare with results.json.

50 graph seeds reused across four change rates; 200 nodes per graph, fixed known acyclic topology, modular arithmetic, changed local offsets supplied exactly to the indexed method. Full recomputation is the reference. Both incremental methods matched all 40,000 reference node values each in local execution. No independent replication.

The indexed method uses reverse adjacency and a topologically ordered heap. It propagates only when a value changes. It matches scan evaluation counts but replaces full scans with edge visits and queue operations. Scan checks count candidate comparisons, including potential short-circuited checks; not measured CPU operations.

| Change rate | Full evaluations | Scan/index evaluations | Indexed edge visits |
|---|---:|---:|---:|
| 1% | 10000 | 1094 | 1142 |
| 5% | 10000 | 3898 | 4345 |
| 20% | 10000 | 7834 | 10759 |
| 50% | 10000 | 9310 | 14344 |

For evaluation cost E, edge visit cost V, combined queue insertion/removal cost Q, and additional overhead H, indexed revision is cheaper in an additive model when (full-index)*E > edge_visits*V + queue_pushes*Q + H. H includes index construction/amortization, change detection and other overhead differences. No runtime or memory measurements yet. The scan method does not require the exact changed-node list, so this is not a matched-information superiority test. A strong incremental SQL/document baseline is missing. No LLM, unknown dependencies, topology changes, independent holdout or scientific novelty established. Incremental graph evaluation is a known algorithmic approach. No AGI claim.

Next: matched change-list inputs, strong incremental baseline, measured end-to-end costs and a held-out adaptive policy evaluation. This pilot does not implement an adaptive selector.
