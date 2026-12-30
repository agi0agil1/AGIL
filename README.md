# AGIL

**Human–AI research system for semantic depth, holistic reasoning and verifiable discovery.**

> **Главное:** AGIL исследует, помогает ли общий структурный язык и целостный анализ решать узкие задачи лучше при одинаковых ресурсах. Преимущество пока не установлено.

## Research at a glance

```mermaid
flowchart TD
 A[Intent / Намерение] --> B[Map problem / Анализ целого]
 B --> C[Isolate a narrow question]
 C --> D[Semantic reconstruction]
 D --> E[Competing hypotheses]
 E --> F[Counterexamples and matched tests]
 F --> G{Evidence sufficient?}
 G -->|No, revise| C
 G -->|Budget exhausted| H[Inconclusive]
 G -->|Yes| I[Scoped result and limitations]
```

## Explore at your depth

| Route | What you will find |
|---|---|
| [Foundation](CORE/FOUNDATION.md) | Principles, research cycle, governance |
| [Semantic core](LANGUAGE/SEMANTIC_CORE.md) | Operational vocabulary and first comparative hypothesis |
| [Semantic pilot protocol](RESEARCH/SEMANTIC_PILOT.md) | Matched comparison, scoring and decision rules |
| [CAV — illustrated research proposal](RESEARCH/CAV.md) | Shared error sources, adaptive verification, mathematical rule and candidate experiment |
| [Непоглощающая граница агента](RESEARCH/NON_ABSORPTIVE_BOUNDARIES.md) | Самостоятельность выбора, 4096 таблиц, код и планы проверок |

## Evidence status

| Component | Status |
|---|---|
| Foundation | Proposed method |
| Semantic vocabulary | Working definitions |
| Comparative advantage | Untested hypothesis |
| CAV | Candidate design; not validated |
| Non-absorptive boundaries | Finite model enumerated. Agent architecture untested. |

Genesis, 26 November 2026. One human collaborator and ChatGPT; no additional agents. The project has a proposed method and vocabulary, not a validated autonomous research engine. No claim of AGI, consciousness or superiority.

## Next milestone
Draft protocol published. Next: construct development tasks and executable checkers, then freeze prompts and evaluation before held-out testing. Publish methods, limitations and negative results.

Research materials are developed with AI assistance. Public research transparency does not imply disclosure of private conversations or confidential data.

## Documentation standard

Begin with a short plain-language summary. Use Mermaid diagrams for dependencies and processes, tables for comparisons, and explicit mathematical definitions where needed. Separate hypotheses, derivations, tests and independently reproduced results. Link code and data when available; never depict proposed outcomes as measured results. Preserve limitations and negative results. Keep English technical terms alongside Russian explanations where helpful.
