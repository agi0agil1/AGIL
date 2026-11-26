# Semantic-core pilot — protocol draft v0.1

**Status: proposed; not preregistered or executed.**

> Проверяем, улучшает ли общий язык AGIL качество решения задач при одинаковых ресурсах, включая сравнение с обычным структурированным чек-листом.

## Design

```mermaid
flowchart TD
 T[Same task and evidence] --> A[Ordinary reasoning]
 T --> B[Holistic reasoning]
 T --> C[Generic checklist]
 T --> D[AGIL semantic core]
 A --> E[Anonymous answers]
 B --> E
 C --> E
 D --> E
 E --> F[Fixed scoring rubric]
 F --> G[Paired comparison and uncertainty]
```

| Arm | Intervention |
|---|---|
| A | Direct reasoning with neutral instructions |
| B | Broad dependency analysis, then narrow solution |
| C | B plus generic structured checklist |
| D | B plus AGIL operators from the frozen semantic core |

Match model version, observable task input, tool permissions, maximum total inference tokens and calls, output format and instruction length (especially C vs D). Record actual usage and deviations. No conversation history, memory or cross-arm answer access. Randomize run order. Use independent sessions. If these conditions cannot be verified, label the run exploratory.

## Tasks and scoring

Development set: 12 tasks for debugging prompts and scoring. Held-out pilot: 60 tasks, 20 each in formal reasoning, causal inference and code/debugging. Each task has a reference solution or executable checker, explicit assumptions and a frozen scoring rubric. Separate task construction from answer generation; avoid exposing held-out answers to solvers. Record provenance and possible contamination. Repeated runs are nested within task, not independent task samples.

Primary endpoint: task-level correctness on a fixed binary rubric, averaged over tasks. Secondary: unsupported claims, valid additional inferences (not a claim of scientific novelty), abstention, coverage and actual cost. Count abstentions as unsuccessful for primary correctness; report them separately. Use deterministic checkers where possible; otherwise blind evaluators to arm labels and randomize answer order. Record disagreement and possible unblinding.

## Decision rule

Primary contrast D minus C; A and B comparisons are secondary. Candidate minimum practically meaningful improvement: 5 percentage points. Estimate paired difference and 95% task-cluster bootstrap interval stratified by domain. Freeze sample size, prompts, task IDs, checker versions, randomization and analysis before held-out runs. Pilot sample size is provisional and may yield wide intervals; do not extend it based on observed significance.

| Outcome | Rule |
|---|---|
| Supports meaningful advantage | Lower interval bound exceeds +0.05 |
| Rules out specified advantage | Upper interval bound below +0.05 |
| Inconclusive | Otherwise |

An upper bound below the margin does not prove equivalence or harm. A positive result is scoped to the tested tasks and model. Report all arms and domains, missing runs and budget violations. No post-hoc rubric changes on held-out tasks.

## Execution gates

1. Build development tasks and executable checkers.
2. Write exact four prompts and audit resource matching.
3. Run development-only smoke tests.
4. Freeze held-out protocol and independent scoring.
5. Execute matched runs and publish raw anonymized outputs, scoring and analysis.

No paid API use assumed. If the available interface cannot provide isolated matched runs or reliable usage accounting, stop before confirmatory execution and report the blocker. CAV remains a separate candidate study.
